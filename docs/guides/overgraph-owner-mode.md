# OverGraph Owner mode (developer runbook)

Operational map for backends that talk to Knowledge / Tenant / Memory Owners
instead of opening catalogs in-process. Companion to
[catalog-owner-routing.md](../architecture/catalog-owner-routing.md) and
[overgraph-owner-read-facade.md](../architecture/overgraph-owner-read-facade.md).

**Last verified against `main`:** `3ce0de06` (2026-12-24). Open Owner-mode
fixes that are **not** on `main` yet: [#472](https://github.com/kajmund/socialism/pull/472),
[#473](https://github.com/kajmund/socialism/pull/473),
[#465](https://github.com/kajmund/socialism/pull/465),
[#462](https://github.com/kajmund/socialism/pull/462),
[#440](https://github.com/kajmund/socialism/pull/440).

## Intent

| Owns | Location |
| --- | --- |
| Catalog router + sockets | `app/services/overgraph/owner_registry.py` |
| Shared Knowledge Owner client | `owner_runtime.get_owner_runtime()` |
| Tenant / memory route helpers | `tenant_owner_client(customer_id)`, `memory_owner_client()` |
| Fail-closed local knowledge | `catalogs.require_knowledge()` → `OwnerReadRequiredError` → HTTP 503 `knowledge_requires_owner_read` |
| Admin graph browse | `app/api/overgraph.py` (`/overgraph`) |
| Document-property inventory | `GET /document-properties/lookup` |

Owner mode means **exactly one authoritative Owner per active catalog**. The
API process must not open or write an Owner-owned catalog locally. Missing
routes fail explicitly (503 / startup failure), never with a silent empty
graph.

## Configuration

| Variable | Effect |
| --- | --- |
| Knowledge Owner socket (existing owner runtime) | Shared knowledge catalog; `runtime.knowledge` is `None` in the API process |
| `OVERGRAPH_MEMORY_OWNER_SOCKET` | Memory catalog via Owner; backend does not open local memory when set |
| `OVERGRAPH_TENANT_OWNER_SOCKETS` | `customer_id=/path.sock` comma list; each configured route is health-checked at startup |

Health: `GET /health/overgraph-owner` reports per-catalog readiness.
`write_paths_ready` stays false until every production path has a runtime
acceptance test with direct catalog access forbidden.

## What already works on `main`

- Legal claims/evidence, document QA ingest/find/reuse, clause API, and many
  research graph reads go through Owner helpers (see architecture docs).
- Knowledge hybrid **candidate** search is Owner-backed.
- Expert memory uses `OwnerExpertMemory` when the memory socket is set
  (mem0 stages locally, publishes one Owner batch).

## Known gaps on `main` (verify before debugging product bugs)

### 1. Document-property inventory crashes in Owner mode

`GET /document-properties/lookup` passes `runtime.knowledge` into
`lookup_document_properties`. In Owner mode that catalog is closed
(`None`), so admin inventory fails.

| Status | Detail |
| --- | --- |
| On `main` | Local-catalog path only (`document_properties.py` → `lookup_document_properties`) |
| Fix | [#473](https://github.com/kajmund/socialism/pull/473) — when knowledge is closed, use `lookup_document_properties_via_owner` (`OwnerClient.query_nodes` + `neighbors` for `DocumentProperty` / `VerificationObservation`) |
| Errors after fix | `overgraph_unavailable` (no runtime) or `overgraph_owner_unavailable` (no Owner client) |

### 2. Kund purge leaves tenant Owner graphs

`_delete_customer_rows` on `main` clears SQL + shared-owner scope nodes. It
does **not** call `tenant_owner_client` / `purge_document`. Deployments with
`OVERGRAPH_TENANT_OWNER_SOCKETS` can keep document/Q&A graphs after purge;
Find/Q&A may still serve purged content.

| Status | Detail |
| --- | --- |
| On `main` | Shared-owner / SQL purge only |
| Fix | [#472](https://github.com/kajmund/socialism/pull/472) — `_purge_tenant_owner_documents` before SQL/graph purge |

### 3. Admin `/overgraph` memory browse 500 with Memory Owner

With Knowledge Owner connected, `overgraph_catalogs` still calls
`catalog_summary(runtime.memory)`. When `OVERGRAPH_MEMORY_OWNER_SOCKET` is
set, `runtime.memory` is `None` → `AttributeError` on catalog list / memory
browse.

| Status | Detail |
| --- | --- |
| On `main` | Knowledge admin path is Owner-aware; memory still assumes a local catalog |
| Fix | [#472](https://github.com/kajmund/socialism/pull/472) — route memory list/query/node through `memory_owner_client()` |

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
| 503 `knowledge_requires_owner_read` on research reuse / Find | Unmigrated Tantivy seed (`require_current_index`); see #465 |
| `GET /document-properties/lookup` 500 / TypeError in Owner mode | Local catalog closed; need #473 |
| Admin `/overgraph` 500 after enabling memory Owner | `runtime.memory is None`; need #472 |
| Purged kund documents still appear in Find/Q&A | Tenant Owner not purged; need #472 |
| Tenant op fails at first use, knowledge-only health OK | Missing `OVERGRAPH_TENANT_OWNER_SOCKETS` entry for that customer |

## Acceptance / tests to re-run after Owner changes

```bash
cd backend
# Multiprocess Owner + two backends (when sockets are available locally)
uv run python scripts/verify_owner_multiprocess_fastapi.py

# Targeted suites from open Owner fixes (on those branches):
uv run pytest tests/test_document_properties_api.py \
  tests/test_kund_tenant_owner_purge.py \
  tests/test_overgraph_memory_owner_api.py
```

## See also

- Catalog routing decision: [catalog-owner-routing.md](../architecture/catalog-owner-routing.md)
- Read facade inventory: [overgraph-owner-read-facade.md](../architecture/overgraph-owner-read-facade.md)
- Retrieval / Tantivy: [overgraph-owner-retrieval.md](../architecture/overgraph-owner-retrieval.md)
- Backend env + pitfalls: [backend-setup.md](backend-setup.md)
