# Catalog ownership and routing

Status: architecture decision recorded; legal claims migration is the first
implementation slice. No Tantivy placement or ticket 45/46 work.

## Decision

Every active Overgraph catalog is owned by exactly one logical Owner. Process
placement is separate: initially one OS process per active catalog, later
possibly several isolated catalog owners in one process. Ownership identity,
catalog lock and lifecycle always belong to the logical catalog.

```
Catalog Router
  -> Knowledge Owner        (shared knowledge catalog)
  -> Tenant Knowledge Owner (one catalog per customer)
  -> Memory Owner           (existing mem0 memory catalog)
  -> separate stores        (SWE run store, Jev cache; not knowledge Owners)
```

`tenants/<customer>/knowledge` is the isolation boundary; no extra tenant logic
is added inside the graph. A Catalog Router selects catalog + Owner before any
graph access. Direct writers are forbidden in owner mode.

## Catalog kinds

| Kind | Storage | Owner |
| --- | --- | --- |
| knowledge | `overgraph/knowledge` | Knowledge Owner |
| tenant_knowledge | `overgraph/tenants/<customer>/knowledge` | Tenant Knowledge Owner for that customer |
| memory | `overgraph/memory` | Memory Owner |
| workflow / jev cache | separate stores | not migrated to knowledge; own model if shared |

## Implementation order

1. **Legal claims/evidence** on the existing Knowledge Owner.
   - One vertical claim operation: claim node + evidence links + support edges
     in one Owner batch; reads (claim identity, evidence, support validity,
     supersession) through the Owner read protocol.
   - Preserve identities, relations, validity windows and provenance.
   - Two-client acceptance: A writes, B reads immediately; revoke/delete is
     visible without local caches.
2. **Owner routing/lifecycle generalization**: catalog registry, one logical
   owner per active catalog, per-catalog socket/lock, startup/shutdown.
3. **Document QA per tenant catalog**: move `TenantCatalogs` behind a Tenant
   Knowledge Owner; no direct knowledge writes.
4. **Memory Owner**: keep mem0 and the existing memory catalog; replace local
   catalog access with the Owner transaction/read model.
5. **SWE run store / Jev cache**: decide per store from actual sharing and
   concurrency; do not migrate merely because Overgraph is used.

## Readiness

`write_paths_ready` is tracked per catalog kind/function, not as a global
claim. `GET /health/overgraph-owner` reports `catalogs`: tenant knowledge and
memory request paths are ready when their Owner routes are configured and
their two-backend acceptance scenarios exist. Knowledge request paths are
ready when the Knowledge Owner is configured: request-facing reads and writes
now require the Owner or fail explicitly, and only offline tooling keeps
direct catalog access. The global `write_paths_ready` is derived from the
three per-catalog flags: it is `true` only when the Knowledge Owner, tenant
Owners and the memory Owner are all configured. The multiprocess acceptance
harness starts all three Owners, exercises the request paths and requires
zero direct local catalog opens. Static allowlist absence is never
sufficient.

## Tenant catalog acceptance

`backend/scripts/verify_owner_multiprocess_fastapi.py` includes a
`tenant_catalog` scenario: real Knowledge Owner + real Tenant Knowledge Owner +
two real uvicorn backends. Backend A uploads a document; the graph worker writes
document/version/TextUnits/type index through the tenant Owner; the harness
reads them back via a separate Owner client; the tenant Owner restarts with no
backend restart; both backend guard logs show **zero** local tenant-catalog
opens. A `memory_catalog` scenario does the same for expert memory: B reads a
memory written through the Memory Owner, the Owner restarts without a backend
restart, and both guards show zero local memory opens. This is runtime acceptance, not a static allowlist claim.

## Acceptance per catalog type

- Owner + two real backend processes.
- Local knowledge/memory writes forbidden in backend processes.
- Writer A creates/updates/deletes/revokes; B observes immediately.
- Restart and stale-read paths behave explicitly.
- Only then set the relevant readiness flag.

## Routing foundation

`app/services/overgraph/owner_registry.py` provides the catalog router: routes
are keyed by `(catalog kind, customer_id)` and each route must have a healthy
Owner endpoint. The registry does not start processes; deployment owns one
Owner process per active catalog. Tests verify knowledge/tenant/memory routing
and that identical keys in two tenant catalogs stay isolated.

The memory route is configured with `OVERGRAPH_MEMORY_OWNER_SOCKET`; an empty
value keeps the legacy local memory catalog until the mem0 cutover.

Tenant routes are configured with `OVERGRAPH_TENANT_OWNER_SOCKETS` as
`customer_id=socket` entries (comma separated, for example
`1=/run/tenant-1.sock,2=/run/tenant-2.sock`). The backend connects and
health-checks every configured route at startup; malformed or unreachable
routes fail startup. An unconfigured tenant has no route, so tenant access
fails explicitly instead of opening a local catalog. Tenant owner health is
reported by `GET /health/overgraph-owner`.

## Current state

Legal claims/evidence production paths are migrated to the existing Knowledge
Owner (`owner_legal.py`): atomic claim+evidence+support batch, owner reads for
identity/status/evidence/answers/supersession, two owner clients verified.
Document QA has an Owner-backed Q&A repository (`document_qa/owner_qa.py`,
`owner_qa_lifecycle.py`, `owner_qa_retrieve.py`): atomic owner batch for
document/version/question/answer/posts/citations, owner reads for reuse,
review, archive and purge. Document ingest and the type index also have
Owner-native writes: `owner_ingest.py` publishes document/version/TextUnits,
embeddings and edges in one batch, and `owner_document_index.py` writes
effective type/category membership and reads a type index with paginated Owner
queries. `owner_find.py` runs the document-find strategies through Owner reads
(category, hybrid, category-then-hybrid, within/filter), with a parity test
against the direct implementation for the same tenant data. Ten owner tests
cover two clients, duplicate publish, invalid citation rejection, reuse,
review, archive/purge, tenant isolation, atomic ingest, index
reclassification, find strategies and direct parity.

Document QA request paths always use a tenant Owner: catalog writeback
(ingest + type index), Q&A writeback, workspace answer reuse and
`find_documents` call `tenant_owner_client`, which fails explicitly when a
route is missing. The graph worker runs in owner mode and projects legal claims
to facts through the Knowledge Owner (`owner_legal_writeback.py`), so legal and
document work share one loop. A knowledge-only owner-mode deployment can start
without tenant routes; the first tenant operation fails explicitly. The direct
`TenantCatalogs` opener remains only for offline scripts and benchmarks; no
backend request path imports it. TextUnit reads for document navigation, live
speech terms, workspace source passages and tabular-review embeddings use a
shared Owner reader with cursor pagination (legacy local read only when no
Owner runtime is configured). The clause API is Owner-backed in owner mode:
classifications, review queue, decisions/sessions, anchor listings,
anchor-set builds/listings, matching and stale-marking all use the Knowledge
Owner. Tabular-review run inputs and saved-research-answer reads also use
Owner helpers with bounded reads. The memory catalog
now has an Owner-backed repository (`owner_memory.py`) for
upsert/get/update/delete/search/list/link and a configurable Owner route.
With `OVERGRAPH_MEMORY_OWNER_SOCKET` set, expert memory uses
`OwnerExpertMemory`: mem0 extraction runs against an in-memory staging vector
store and the resulting diff is published in one Owner batch. Without the
route, the legacy mem0/direct memory adapter remains. The backend does not open
the memory catalog at all when the route is configured. Runtime guard blocks direct knowledge writes in
owner mode. `write_paths_ready` remains false.

### Operational gaps still open (developer runbook)

Verified on `main` @ `3ce0de06` (2026-12-27). Full symptoms, purge order,
Owner lookup algorithm, and memory admin API contracts:
[overgraph-owner-mode.md](../guides/overgraph-owner-mode.md).

| Gap | `main` behavior | Open fix |
| --- | --- | --- |
| Document-property inventory | `GET /document-properties/lookup` uses local `runtime.knowledge` | [#473](https://github.com/kajmund/socialism/pull/473) |
| Kund document purge | SQL + shared Owner only; tenant Owner graphs can remain | [#472](https://github.com/kajmund/socialism/pull/472) |
| Admin `/overgraph` memory | Assumes local `runtime.memory` even when Memory Owner is configured | [#472](https://github.com/kajmund/socialism/pull/472) |
| Research Tantivy seeding | `require_current_index` → 503 in Owner mode | [#465](https://github.com/kajmund/socialism/pull/465) |
