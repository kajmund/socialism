# Tabular Review (developer runbook)

Opt-in SSR contract table: one agreement per row, one clause category per
column. Cells show the best **verbatim** TextUnit plus cosine similarity — no
LLM fill, no Jev/SWE/research path, and no automatic SSR anchor promotion.

**Last verified against `main`:** `3ce0de06` (2026-12-31) — threshold 0.35;
approve never promotes SSR anchors; Laya C4 (#469) still out of tree.
Local/dev without `OVERGRAPH_OWNER_SOCKET` still 503s on create/run until
[#477](https://github.com/kajmund/socialism/pull/477) merges.

Operator how-to (Swedish UI):
[`knowledge/manual/tabular-review.md`](../../knowledge/manual/tabular-review.md).
Product/spec detail:
[`docs/specs/tabular-review-ssr-v1.md`](../specs/tabular-review-ssr-v1.md).

## Intent

| Owns | Location |
| --- | --- |
| HTTP API + module gate | `backend/app/api/tabular_reviews.py`, `services/tabular_review/access.py` |
| Persist / fill / rank / cache | `backend/app/services/tabular_review/` + `database/tabular_review.py` |
| Clause AnchorSet reads (Owner path) | `services/clause_ssr/owner_select.py` via Owner runtime |
| Clause AnchorSet reads (embedded path) | `services/clause_ssr/select.py` (`get_anchor_set` / `list_anchor_sets`) — used when Owner client is `None` after #477 |
| SPA list + review UI | `frontend/src/pages/TabularReviewsPage.tsx`, `TabularReviewPage.tsx`, `components/tabular-review/` |
| Module nav (SPA `/tabular-review`) | `frontend/src/modules/tabularReview/manifest.ts` (`id: tabular_review`) |

Admin is **not** auto-granted the module. Enable `tabular_review` on the kund
(`available_modules`). Missing module → HTTP 403 `tabular_review_disabled`.

## Prerequisites for a non-empty document picker

`GET /tabular-reviews/documents` lists current
`CanonicalDocumentRecord` + non-superseded `DocumentVersionRecord` rows for the
kund. Upload/index the agreements into the customer knowledge catalog first
(operator prep guide may land via open docs PRs). Empty list usually means no
current document versions for that customer — not a ranking bug.

Columns require an **active** OverGraph clause AnchorSet whose `category`
matches the column `label`, and that the kund may reference
(`can_reference`). Wrong status/category/scope → 400/404 on column create.

## API surface

Prefix `/tabular-reviews` (auth required + module gate).

| Method | Path | Role |
| --- | --- | --- |
| GET | `/documents` | Current kund documents for row selection |
| GET | `/clause-anchors` | Active clause AnchorSets the kund can use as columns |
| GET/POST | `` | List / create reviews |
| GET/PATCH/DELETE | `/{id}` | Load / update / delete |
| POST/DELETE | `/{id}/columns[/{column_id}]` | Add / remove columns |
| POST | `/{id}/run` | Fill/rerun cells (`fill_review`) |
| GET/POST | `/{id}/cells/{cell_id}/…` | Detail, approve, reject, flag, lock, note, history |
| GET | `/{id}/labels` | Human verification labels |

Default score threshold: **0.35** (`DEFAULT_SCORE_THRESHOLD`). Ranking is
deterministic: `(-similarity, text_unit_id)`. Below threshold → cell status
`no_hit` (“Ingen träff”) — not “clause missing” and not negative evidence.
`unknown` only when the column allows abstain and top scores are too close.
A column with `polarity=negative` that *does* hit stores status
`negative_hit` (still a positive SSR match against a negative-polarity
column — not “absence of a clause”). Approve/reject writes
`TabularReviewVerificationLabel` with `activated_as_ssr_anchor=false`
always.

`fill_review` releases the SQL connection while loading Owner anchors/units and
scoring (same DB-before-external rule as the rest of the backend). Locked cells
are skipped on rerun; unlocked approved cells that change result reset toward
pending.

## Local checks

```bash
cd backend
uv run pytest tests/test_tabular_review_api.py tests/test_tabular_review_ranking.py tests/test_tabular_review_run.py
# Scripted timing/recall only — not a live embedding quality claim:
uv run python scripts/benchmark_tabular_review.py
```

## Common pitfalls

| Symptom | Cause | Fix |
| --- | --- | --- |
| 403 `tabular_review_disabled` | Module not on kund | Add `tabular_review` under Verktyg → Kunder |
| Empty document list | No current `DocumentVersionRecord` for kund | Ingest/index agreements for that customer |
| 400 `anchor_set_not_active` / `label_not_in_anchor_set` | Column points at inactive set or wrong category | Use an active Klausul AnchorSet; label must equal set category |
| Create / list anchors / run returns 503 with no Owner socket | On `main`, API always calls `get_owner_runtime().require_client()` | Open fix [#477](https://github.com/kajmund/socialism/pull/477); or run a Knowledge Owner locally |
| `text unit embeddings missing` on run | Vectors not loaded for selected units | Ensure Owner/catalog embeddings exist for the document versions |
| Expecting LLM extraction or auto anchors | Out of v1 scope | See later phases; labels never promote anchors |
| Looking for Jev/SWE hooks in this path | Intentionally isolated | Do not wire research/SWE into tabular fill |

## Owner vs embedded catalog

`fill_review` already accepts `catalog: Catalog | None` and loads anchors/units
from Owner **or** the embedded catalog (`_load_anchors_and_units`). On `main`
the HTTP layer still passes `catalog=None` and gates every graph touch on
`require_client()`, so default local config (`OVERGRAPH_OWNER_SOCKET` unset)
returns **503** even though clause data lives in the in-process knowledge
catalog.

[#477](https://github.com/kajmund/socialism/pull/477) branches on
`get_owner_runtime().client`: Owner path unchanged; embedded path uses
`list_anchor_sets` / `get_anchor_set` / `load_text_units` and passes
`catalog=_catalog()` into `fill_review`. That is the same pattern as clause
SSR list routes — **not** a failover when an Owner socket is configured.

Broader Owner ops map:
[overgraph-owner-mode.md](overgraph-owner-mode.md). Migration inventory:
[overgraph-owner-read-facade.md](../architecture/overgraph-owner-read-facade.md).

## Later verification (not on `main` yet)

[`tabular-review-later-phases.md`](../specs/tabular-review-later-phases.md)
allows a **verification** pass over already-filled cells (does not replace SSR
fill, never writes model confidence as similarity, never auto-promotes anchors).

Open proposal: [#469](https://github.com/kajmund/socialism/pull/469) implements
that phase with a local **Laya C4** checkpoint. Until that PR merges, treat C4
as **out of tree** — do not expect the endpoint, settings, or architecture doc
on `main`. When it lands, prefer the PR's
`docs/architecture/tabular-review-laya-verification.md` over a second runbook.

Verified preview of #469 (branch `feat/laya-c4-tr-verification` only):

| Piece | Detail |
| --- | --- |
| Endpoint | `POST /tabular-reviews/{id}/laya-verification` |
| Input | Already-stored top-5 SSR candidates; claim text from `claim_for(title)` → `Avtalet anger <column title>.` |
| HTTP 200 body | `{cells, stale_cells, verdicts, model_id, threshold}` (`VerificationResult.summary()` + scorer metadata) |
| Cell events | One `laya_verification` event per scored cell (`tabular_review_cell_events`) |
| Verdicts | `confirms` / `suggests_other` / `no_support` / `no_candidates` |
| Side effects | None on cell status, similarity, selection, locks, or review state |
| Settings | Nested `tabular_review_laya` via `TABULAR_REVIEW_LAYA__CHECKPOINT` (empty → **409** `tabular_review_laya_not_configured`), `__DEVICE`, `__THRESHOLD` (default `0.10`), `__BATCH_SIZE` |
| Startup | Non-empty checkpoint must contain `model.safetensors` **and** `laya` must be importable, or process boot fails (no fallback) |
| Install | `uv sync --extra laya` (`laya==0.4.28`); **conflicts with** `--extra oasis` |
| DB rule | Short read → score in `asyncio.to_thread` with no connection → short write; cells whose selection/candidates changed mid-score become `stale_cells` |

Constraints to remember after merge: threshold is provisional (tuned on
ContractForge bge-m3 candidates, not Socialism's `text-embedding-3-large`
TextUnits); column titles that are not contract terms score poorly; the
endpoint is synchronous and slow on CPU; no SPA UI yet.

## Related

- Spec: [tabular-review-ssr-v1.md](../specs/tabular-review-ssr-v1.md)
- Later phases: [tabular-review-later-phases.md](../specs/tabular-review-later-phases.md)
- Reuse audit: [tabular-review-reuse-audit.md](../architecture/tabular-review-reuse-audit.md)
- Module registry: [module-registry.md](module-registry.md)
- Operator manual: [tabular-review.md](../../knowledge/manual/tabular-review.md)
