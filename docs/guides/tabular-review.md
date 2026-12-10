# Tabular Review (developer runbook)

Opt-in SSR contract table: one agreement per row, one clause category per
column. Cells show the best **verbatim** TextUnit plus cosine similarity — no
LLM fill, no Jev/SWE/research path, and no automatic SSR anchor promotion.

Operator how-to (Swedish UI):
[`knowledge/manual/tabular-review.md`](../../knowledge/manual/tabular-review.md).
Product/spec detail:
[`docs/specs/tabular-review-ssr-v1.md`](../specs/tabular-review-ssr-v1.md).

## Intent

| Owns | Location |
| --- | --- |
| HTTP API + module gate | `backend/app/api/tabular_reviews.py`, `services/tabular_review/access.py` |
| Persist / fill / rank / cache | `backend/app/services/tabular_review/` + `database/tabular_review.py` |
| Clause AnchorSet reads (OverGraph Owner) | `services/clause_ssr/owner_select.py` via Owner runtime |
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
Approve/reject writes `TabularReviewVerificationLabel` with
`activated_as_ssr_anchor=false` always.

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
| `text unit embeddings missing` on run | Vectors not loaded for selected units | Ensure Owner/catalog embeddings exist for the document versions |
| Expecting LLM extraction or auto anchors | Out of v1 scope | See later phases; labels never promote anchors |
| Looking for Jev/SWE hooks in this path | Intentionally isolated | Do not wire research/SWE into tabular fill |

## Owner-mode note

Clause SSR / Tabular Owner-read migration is still incomplete on `main`
(see [overgraph-owner-read-facade.md](../architecture/overgraph-owner-read-facade.md)).
Write paths for anchors already go through Owner; some Tabular snapshot/search
reads remain Phase C. Prefer fail-closed Owner behavior over local catalog
fallbacks.

## Later verification (not on `main` yet)

[`tabular-review-later-phases.md`](../specs/tabular-review-later-phases.md)
allows a **verification** pass over already-filled cells (does not replace SSR
fill, never writes model confidence as similarity, never auto-promotes anchors).

Open proposal: [#469](https://github.com/kajmund/socialism/pull/469) implements
that phase with a local **Laya C4** checkpoint (`POST …/laya-verification`,
optional extra `laya`, nested `TABULAR_REVIEW_LAYA__*` settings). Until that PR
merges, treat C4 as **out of tree** — do not expect the endpoint, settings, or
architecture doc on `main`. When it lands, prefer the PR's
`docs/architecture/tabular-review-laya-verification.md` over inventing a second
runbook here.

## Related

- Spec: [tabular-review-ssr-v1.md](../specs/tabular-review-ssr-v1.md)
- Later phases: [tabular-review-later-phases.md](../specs/tabular-review-later-phases.md)
- Reuse audit: [tabular-review-reuse-audit.md](../architecture/tabular-review-reuse-audit.md)
- Module registry: [module-registry.md](module-registry.md)
- Operator manual: [tabular-review.md](../../knowledge/manual/tabular-review.md)
