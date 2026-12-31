# OverGraph Owner mode (developer runbook)

Operational map for backends that talk to Knowledge / Tenant / Memory Owners
instead of opening catalogs in-process. Companion to
[catalog-owner-routing.md](../architecture/catalog-owner-routing.md) and
[overgraph-owner-read-facade.md](../architecture/overgraph-owner-read-facade.md).

**Last verified against `main`:** `3ce0de06` (2026-12-31). Open Owner-mode
fixes that are **not** on `main` yet: [#472](https://github.com/kajmund/socialism/pull/472),
[#473](https://github.com/kajmund/socialism/pull/473),
[#465](https://github.com/kajmund/socialism/pull/465),
[#462](https://github.com/kajmund/socialism/pull/462),
[#440](https://github.com/kajmund/socialism/pull/440).
Open **embedded-catalog** local-dev fixes (socket unset):
[#474](https://github.com/kajmund/socialism/pull/474),
[#476](https://github.com/kajmund/socialism/pull/476),
[#477](https://github.com/kajmund/socialism/pull/477).

## Intent

| Owns | Location |
| --- | --- |
| Catalog router + sockets | `app/services/overgraph/owner_registry.py` |
| Shared Knowledge Owner client | `owner_runtime.get_owner_runtime()` |
| Tenant / memory route helpers | `tenant_owner_client(customer_id)`, `memory_owner_client()` |
| Fail-closed local knowledge | `catalogs.require_knowledge()` → `OwnerReadRequiredError` → HTTP 503 `knowledge_requires_owner_read` |
| Admin graph browse | `app/api/overgraph.py` (`/overgraph`) |
| Document-property inventory | `GET /document-properties/lookup` |
| Kund document purge | `kund_dokument._delete_customer_rows` |
| Clause SSR HTTP | `app/api/clause_ssr.py` |
| Tabular Review HTTP | `app/api/tabular_reviews.py` |
| Document navigation / workspace unit reads | `document_navigation.py`, `owner_text_units.resolve_unit` |

Owner mode means **exactly one authoritative Owner per active catalog**. When
a Knowledge Owner socket **is** configured, the API process must not open or
write that catalog locally, and missing routes fail explicitly (503 /
startup failure) — never with a silent empty graph. When the socket is
**unset**, default local/dev still uses the in-process embedded knowledge
catalog for product surfaces that already have sync helpers (see below).

## Configuration

| Variable | Effect |
| --- | --- |
| `OVERGRAPH_OWNER_SOCKET` | Knowledge Owner Unix socket. Empty → `OwnerRuntime.client is None` (embedded local catalog stays open in the API process) |
| `OVERGRAPH_OWNER_CATALOG_ID` | Optional catalog id passed to `OwnerClient` |
| `OVERGRAPH_DIR` | On-disk embedded catalog root (default `data/overgraph`) |
| `OVERGRAPH_MEMORY_OWNER_SOCKET` | Memory catalog via Owner; backend does not open local memory when set |
| `OVERGRAPH_TENANT_OWNER_SOCKETS` | `customer_id=/path.sock` comma list; each configured route is health-checked at startup |

## Local embedded catalog vs Owner socket

`app/services/overgraph/owner_runtime.py` binds the Knowledge Owner on boot
from `settings.overgraph_owner_socket`. Empty string leaves
`get_owner_runtime().client is None` and status `disabled`. That is the
**default local setup**.

Correct branching (used by list endpoints on `main`, and by open PRs for
mutations / tabular / navigation):

```text
owner = get_owner_runtime().client
if owner is not None:
    # Owner protocol (async)
else:
    # in-process catalog helpers via asyncio.to_thread(...)
```

This is **not** a silent fallback while an Owner is configured. If the socket
is set but the Owner is down, writes/reads that go through
`require_client()` / Owner helpers fail with `OwnerUnavailable` → typically
HTTP 503 `overgraph_owner_unavailable`. Do not “heal” that by opening the
local catalog behind a configured Owner.

### What `main` does today (verified)

| Surface | Owner configured | Socket unset (embedded) |
| --- | --- | --- |
| Clause SSR list / upsert classification / list sets / match | Owner helpers | Sync catalog helpers (`_catalog()`) |
| Clause SSR queue / decision / undo / promote / build-set / mark-stale | `require_client()` first | **503** even though list paths already branch — bug |
| Tabular Review anchors / embeddings / `fill_review` | `require_client()` only | **503** create/run despite embedded clause data |
| Document navigation `_units` / workspace citation unit load | `require_client()` only | **503** on `read_source` / search / citations |

### Open fixes (not on `main` yet)

| PR | Branch tip intent | Key symbols |
| --- | --- | --- |
| [#474](https://github.com/kajmund/socialism/pull/474) | Clause SSR mutations branch like list routes | `record_decision_embedded`, `promote_anchor`, `get_or_create_session` + `asyncio.to_thread` when `client is None` |
| [#476](https://github.com/kajmund/socialism/pull/476) | Document navigation + workspace unit reads | `_units` → `_load_units_for_versions(require_knowledge(), …)`; `resolve_unit` in `owner_text_units.py` |
| [#477](https://github.com/kajmund/socialism/pull/477) | Tabular Review create/run without Owner | `get_anchor_set` / `list_anchor_sets` / catalog vectors; `fill_review(..., catalog=_catalog())` when no Owner |

Regression tests on those branches:
`test_embedded_catalog_without_owner_socket` (clause + tabular),
`test_document_navigation_embedded.py`.

Health: `GET /health/overgraph-owner` reports per-catalog readiness
(`request_write_paths_ready` for knowledge / tenant / memory). The global
`write_paths_ready` flag stays false until every production path has a runtime
acceptance test with direct catalog access forbidden.

## What already works on `main`

- Legal claims/evidence, document QA ingest/find/reuse, clause API, and many
  research graph reads go through Owner helpers (see architecture docs).
- Knowledge hybrid **candidate** search is Owner-backed.
- Expert memory uses `OwnerExpertMemory` when the memory socket is set
  (mem0 stages locally, publishes one Owner batch).
- Kund purge deletes SQL rows and shared-owner scope nodes via
  `get_owner_runtime().require_client()` + `apply_batch` deletes (batches of
  500 keys). It does **not** yet touch per-customer tenant Owners (gap #2).

## Known gaps on `main` (verify before debugging product bugs)

### 1. Document-property inventory crashes in Owner mode

`GET /document-properties/lookup` passes `runtime.knowledge` into
`lookup_document_properties`. In Owner mode that catalog is closed
(`None`), so admin inventory fails.

| Status | Detail |
| --- | --- |
| On `main` | Local-catalog path only (`document_properties.py` → `lookup_document_properties`) |
| Fix | [#473](https://github.com/kajmund/socialism/pull/473) — when knowledge is closed, use `lookup_document_properties_via_owner` |
| Owner algorithm (#473) | `query_nodes(DocumentProperty, scope_key+class_id[+value])` then `neighbors(incoming, SUPPORTS)` for supporting unit keys; candidates via `query_nodes(VerificationObservation, kind=candidate)` |
| Errors after fix | `overgraph_unavailable` (no runtime) or `overgraph_owner_unavailable` (no Owner client) |

### 2. Kund purge leaves tenant Owner graphs

`_delete_customer_rows` on `main` clears SQL + shared-owner scope nodes. It
does **not** call `tenant_owner_client` / `purge_document`. Deployments with
`OVERGRAPH_TENANT_OWNER_SOCKETS` can keep document/Q&A graphs after purge;
Find/Q&A may still serve purged content.

| Status | Detail |
| --- | --- |
| On `main` | Shared-owner / SQL purge only |
| Fix | [#472](https://github.com/kajmund/socialism/pull/472) — `_purge_tenant_owner_documents` **before** SQL/graph purge |
| Purge order (#472) | Load canonical document ids → `tenant_owner_client(customer_id)` → per-id `owner_qa_lifecycle.purge_document` → existing `_delete_graph_v2` / claims / shared-owner deletes |
| Soft-skip | If no tenant Owner route is configured, `OwnerUnavailable` is caught and the function returns (shared/SQL purge still runs) |

See also [knowledge-tenant-scope.md](knowledge-tenant-scope.md) for the
SQL/scope invariant; that guide does not cover Owner catalog lifecycle.

### 3. Admin `/overgraph` memory browse 500 with Memory Owner

With Knowledge Owner connected, `overgraph_catalogs` still calls
`catalog_summary(runtime.memory)`. When `OVERGRAPH_MEMORY_OWNER_SOCKET` is
set, `runtime.memory` is `None` → `AttributeError` on catalog list / memory
browse.

| Status | Detail |
| --- | --- |
| On `main` | Knowledge admin path is Owner-aware; memory still assumes a local catalog |
| Fix | [#472](https://github.com/kajmund/socialism/pull/472) — route memory list/query/node through `memory_owner_client()` |
| After fix | Catalog list returns `{access: "owner", catalog_id, node_labels: [], edge_labels: []}` for memory (same stub shape as knowledge) |
| Query constraints (#472) | Memory Owner query rejects `len(props) > 8` with `400 too_many_props`; `?q=` text scan returns `400 query_not_supported_owner_mode` |
| Errors | `503 overgraph_owner_unavailable` / `502 overgraph_owner_read_failed: …` / `404 overgraph_node_not_found` |

### 4. Research result seeding still opens local Tantivy

`find_completed_research` → `result_search._seeds` → `require_current_index()`
opens the local knowledge catalog. Owner mode maps that to 503
`knowledge_requires_owner_read`. Open fix: [#465](https://github.com/kajmund/socialism/pull/465).

### 5. Transitional relationship mirror / TextUnit ordering

- [#462](https://github.com/kajmund/socialism/pull/462) — unguarded
  `mirror_relationship` after Owner claim writes.
- [#440](https://github.com/kajmund/socialism/pull/440) — Owner TextUnit
  write before SQL commit can orphan graph nodes.

## Quick troubleshooting

| Symptom | Likely cause |
| --- | --- |
| Clause SSR list works but decide/undo/promote returns 503 with no Owner socket | Mutation routes still call `require_client()` on `main`; need #474 |
| Tabular Review create/run 503 with no Owner socket | API always used `require_client()`; need #477 |
| Workspace `read_source` / citation 503 with no Owner socket | `_units` / unit resolve always used `require_client()`; need #476 |
| 503 `knowledge_requires_owner_read` on research reuse / Find | Unmigrated Tantivy seed (`require_current_index`); see #465 |
| `GET /document-properties/lookup` 500 / TypeError in Owner mode | Local catalog closed; need #473 |
| Admin `/overgraph` 500 after enabling memory Owner | `runtime.memory is None`; need #472 |
| Purged kund documents still appear in Find/Q&A | Tenant Owner not purged; need #472 |
| Tenant op fails at first use, knowledge-only health OK | Missing `OVERGRAPH_TENANT_OWNER_SOCKETS` entry for that customer |
| Health `write_paths_ready` stays false | Expected until every production write path has an Owner acceptance test |
| Configured Owner down, API opens local catalog anyway | Bug — report it; never treat embedded helpers as failover for a configured socket |

## Acceptance / tests to re-run after Owner changes

```bash
cd backend
# Multiprocess Owner + two backends (when sockets are available locally)
uv run python scripts/verify_owner_multiprocess_fastapi.py

# Targeted suites from open Owner fixes (on those branches):
uv run pytest tests/test_document_properties_api.py \
  tests/test_document_properties_graph_persistence.py \
  tests/test_kund_tenant_owner_purge.py \
  tests/test_overgraph_memory_owner_api.py

# Embedded-catalog local-dev regressions (on #474/#476/#477 branches):
uv run pytest tests/test_clause_ssr_api.py::test_embedded_catalog_without_owner_socket \
  tests/test_tabular_review_api.py::test_embedded_catalog_without_owner_socket \
  tests/test_document_navigation_embedded.py
```

## See also

- Catalog routing decision: [catalog-owner-routing.md](../architecture/catalog-owner-routing.md)
- Read facade inventory: [overgraph-owner-read-facade.md](../architecture/overgraph-owner-read-facade.md)
- Retrieval / Tantivy: [overgraph-owner-retrieval.md](../architecture/overgraph-owner-retrieval.md)
- Tenant SQL scope invariant: [knowledge-tenant-scope.md](knowledge-tenant-scope.md)
- Tabular Review runbook: [tabular-review.md](tabular-review.md)
- Document ingest / navigation readiness: [document-knowledge-ingest.md](document-knowledge-ingest.md)
- Backend env + pitfalls: [backend-setup.md](backend-setup.md)
