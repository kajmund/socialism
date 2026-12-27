# Owner-only authoritative reads: facade, vertical integration and remaining paths

Status: first vertical slice and Phase A1 answer reuse implemented and verified
(PR #432). Companion to
[overgraph-owner-multiprocess-hardening.md](overgraph-owner-multiprocess-hardening.md)
and [overgraph-owner-answer-reuse.md](overgraph-owner-answer-reuse.md); retrieval
details in [overgraph-owner-retrieval.md](overgraph-owner-retrieval.md).

## Goal and model

The owner is the only process that opens the knowledge catalog for reads or
writes. Backends compute over data returned by the owner instead of holding a
their own (stale) catalog snapshot. A customer may have several catalogs; the
owner is selected before graph access. No tenant filtering is added inside the
graph domain.

In owner mode the backend:

- does **not** open the shared knowledge catalog locally; `require_knowledge()`
  raises `OwnerReadRequiredError`, mapped to HTTP 503
  `knowledge_requires_owner_read`;
- opens the **memory** catalog locally only when
  `OVERGRAPH_MEMORY_OWNER_SOCKET` is unset; with the socket set, memory stays
  Owner-owned and `runtime.memory` is `None` (see
  [overgraph-owner-mode.md](../guides/overgraph-owner-mode.md));
- does not start the retrieval-index or graph-writeback loops that still need
  a local knowledge catalog (their read migration is Phase B/C);
- reads knowledge through the owner facade / admin read API;
- keeps `write_paths_ready` false.

Backends in non-owner mode (tests, offline tools without an owner socket) keep
the previous local runtime.

Developer operational gaps (inventory lookup, tenant purge, memory admin API):
[overgraph-owner-mode.md](../guides/overgraph-owner-mode.md).

## Read protocol (existing owner socket, bounded operations)

Every operation carries the catalog id, is typed by `type`, and returns a clear
error instead of a silent empty result on transport/protocol failure.

| Operation | Contract |
| --- | --- |
| `read` | known label/key pairs; optional vectors |
| `list_nodes` | label + equality props, row cap 1000 |
| `query_nodes` | label + equality props, row cap 1000, optional vectors, stable node-id cursor (`next_cursor`), deterministic id order |
| `count_nodes` | label count only |
| `node` | node by engine id, props + optional vector + bounded outgoing/incoming edges |
| `neighbors` | direction + edge-label filter, max 200 edge entries |

Responses include `read_revision`, an in-memory monotonic counter incremented
after every applied mutation. It is not a durable generation and resets on owner
restart; it lets a client that paginates detect that the catalog changed between
pages and retry. The server records read ops, objects, bytes and latency in
owner metrics; health exposes them.

The admin API (`/overgraph/...`) uses the owner in owner mode for
**knowledge**: `POST /overgraph/knowledge/query` (bounded, typed body),
`GET nodes`, `GET node/{id}`. On `main`, memory admin routes still assume a
local `runtime.memory` catalog — that 500s when the Memory Owner socket is
configured ([#472](https://github.com/kajmund/socialism/pull/472) routes
memory list/query/node through `memory_owner_client()`). `?q=` text scanning
is not supported in owner mode and returns 400 rather than a silent fallback.

## First vertical integration (verified)

`backend/scripts/verify_owner_multiprocess_fastapi.py` starts real owner + two
real uvicorn backends. Backend A ingests a document; backend B then reads
TextUnits **with embeddings** through its own HTTP API
(`/overgraph/knowledge/query`), and:

| Check | Result |
| --- | --- |
| B never opens the knowledge catalog locally | guard log 0 entries (`OWNER_TEST_NO_LOCAL_KNOWLEDGE=1`) |
| A writes, B reads TextUnits + vectors for A's document version | pass |
| Document id / version / TextUnit props / embeddings | pass |
| Update (new clause decision) and revoke (undo) visible from B | pass |
| Owner restart, no backend restart; B still reads current data | pass |
| Wrong catalog id / owner loss | clear 502/503, no fallback |
| No direct `Catalog` writes in either backend | 0 attempts |
| End-to-end ingest (upload threads + job + vectors) | 0.45–0.56 s wall |

`backend/tests/test_overgraph_owner_read_facade.py` covers bounded queries,
pagination, vectors, node/edge detail and the owner-mode startup path (only the
memory catalog is opened). The old stale-snapshot implementation had no owner
read path, so both this test and the two-backend harness fail on it.

## Read-path inventory and status

| Path | Classification | Status |
| --- | --- | --- |
| `/overgraph` admin graph reads | bounded owner query | **migrated** |
| ingest/embedding/reuse post-write TextUnit readbacks | read-after-write | **migrated** (owner `list_nodes` helper) |
| document deletion TextUnit/evidence resolution | read-after-write | **migrated** |
| research fact writer endpoint/provenance reads | read-after-write | **migrated** (owner key reads) |
| research answer reuse (`answer_facts`, `current_fact`, `entity_attributes`) | authoritative | **migrated** (Phase A1) |
| research graph reuse / candidate retrieval / hybrid search (`lookup_candidates`) | bounded owner vector search | **migrated** |
| Tantivy RRF result search (`hybrid_fact_hits`) / `find_completed_research` seeding / document_find | bounded retrieval + derived index | **not migrated** on `main` (503 via `require_current_index`); [#465](https://github.com/kajmund/socialism/pull/465) opens on-disk Tantivy without the local catalog |
| Tantivy index build/reconcile | snapshot/index build | **not migrated**; owner mode skips catalog reconciliation (startup may still open an existing on-disk index after #465) |
| clause SSR queue/match/classifications/anchor reads | authoritative | **not migrated**; write paths already owner |
| Tabular Review snapshots/search | bounded retrieval | **not migrated** |
| document navigation / document properties | authoritative | **partial**: writes/pipeline exist; `GET /document-properties/lookup` still uses local `runtime.knowledge` on `main` (crashes when closed); [#473](https://github.com/kajmund/socialism/pull/473) adds Owner `query_nodes`/`neighbors` lookup |
| document QA catalog apply/outbox | read-after-write | **migrated** for request paths via tenant Owner (see catalog-owner-routing); kund purge of tenant Owner graphs still missing on `main` ([#472](https://github.com/kajmund/socialism/pull/472)) |
| legal claims/evidence reads | authoritative | **migrated** via `owner_legal` on production paths |
| memory / mem0 | authoritative | **migrated** for expert memory when `OVERGRAPH_MEMORY_OWNER_SOCKET` is set (`OwnerExpertMemory`); admin `/overgraph` memory browse still local-catalog on `main` ([#472](https://github.com/kajmund/socialism/pull/472)) |
| tenant catalog routing (`document_qa/tenants.py`) | separate catalogs | **migrated** for request paths via `tenant_owner_client`; direct `TenantCatalogs` remains for offline scripts only |

Owner mode fails closed for the unmigrated paths; it never returns stale local
data.

## Tantivy decision (Phase B)

Two options remain for **index build/reconcile** and need measurement before
choosing:

1. paginated bounded owner reads to rebuild/reconcile the derived index;
2. a bounded owner change/revision feed for incremental updates.

No general change-stream is added before that measurement. On `main`, owner mode
still does not reconcile via the local catalog (`require_current_index` fails
closed). [#465](https://github.com/kajmund/socialism/pull/465) is a narrower
slice: serve an existing on-disk Tantivy index for hybrid result seeding without
opening the knowledge catalog — it does not finish Phase B reconcile.

## Performance (owner process + real Unix socket, 3 000 TextUnits)

`backend/scripts/benchmark_owner_reads.py`

| Read | Owner p50/p95 | Local catalog p50/p95 | Avg response |
| --- | ---: | ---: | ---: |
| 1 node | 0.24 / 0.47 ms | 0.01 / 0.15 ms | 0.3 KB |
| 100 nodes | 0.94 / 1.08 ms | 0.40 / 0.67 ms | 24 KB |
| 1 000 nodes | 7.86 / 9.01 ms | 4.32 / 4.86 ms | 246 KB |
| node by id (50) | ~0.3 ms | — | — |
| count | ~0.7 ms | — | — |

Concurrent bounded queries: 1 client 832 q/s, 8 clients 1 340 q/s, 32 clients
1 324 q/s, 100 clients 1 288 q/s. Under load from 8 reader loops, mutation p50
went from ~0.5 ms to ~4.6 ms (sync off in this benchmark); the facade is bounded
and does not serialize the graph, but reads and writes share the owner event
loop. Large result sets remain the client's explicit choice.

## Remaining work / blockers

1. Migrate the remaining retrieval reads: Tantivy RRF result search
   (`hybrid_fact_hits`/`find_completed_research`) and document_find. The core
   graph reuse/hybrid candidate path is migrated with exact ranking parity (see
   the retrieval note). Open slice: [#465](https://github.com/kajmund/socialism/pull/465).
2. Decide and implement Tantivy consistency (bounded paging vs bounded change
   feed) after measuring both.
3. Finish Owner-mode operational gaps still open on `main`: document-property
   inventory ([#473](https://github.com/kajmund/socialism/pull/473)), kund
   tenant purge + memory admin `/overgraph`
   ([#472](https://github.com/kajmund/socialism/pull/472)). Clause/Tabular
   reads remain Phase C.
4. Add a committed SQL-connection probe with the separate Phase D boundary work.
5. The static opener guard is a first step; once all paths are migrated, remove
   the `document_qa/tenants.py` etc. exceptions.
6. `write_paths_ready` stays false; tickets 45/46 stay blocked.

Developer runbook for gaps 3: [overgraph-owner-mode.md](../guides/overgraph-owner-mode.md).
(Verified against `main` @ `3ce0de06`, 2026-12-27.)
