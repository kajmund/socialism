# Tabular Review — Laya (C4) verification pass

Opt-in, backend-only. Implements the *Jev verification* phase in
[tabular-review-later-phases.md](../specs/tabular-review-later-phases.md) with a
local Laya checkpoint (C4) instead of hosted Jev.

## What it does

1. The SSR fill runs as before (`fill_review`). The top-5 candidates are
   stored in `tabular_review_candidates`.
2. `POST /tabular-reviews/{id}/laya-verification` scores every stored candidate
   of every cell against the claim `Avtalet anger <column title>.`. This is the
   input format C4 was trained on: a model input, not an LLM prompt, so it stays
   in code (`claim_for`).
3. Each cell gets one `laya_verification` event in `tabular_review_cell_events`:
   `{verdict, claim, suggested_text_unit_id, candidates: [{text_unit_id,
   p_supports, p_contradicts, p_insufficient}], model_id, threshold}`.
   `model_id` includes the SHA-256 of `model.safetensors`.

Verdicts:

| Verdict | Meaning |
| ------- | ------- |
| `confirms` | The SSR-selected clause has the highest P(SUPPORTS), and that value is at or above the threshold |
| `suggests_other` | Another candidate has the highest P(SUPPORTS), at or above the threshold |
| `no_support` | No candidate reaches the threshold |
| `no_candidates` | The cell has no stored candidates |

The pass never changes cell status, similarity, the selected clause, review
state or locks. Laya probabilities are never written as similarity.
`abstain_margin` (cosine) is untouched. A person still approves or rejects the
cell.

## Database connections

The pass has three phases (see `AGENTS.md`):

1. A short read transaction materializes the cells. It is rolled back.
2. Scoring runs in `asyncio.to_thread` with no connection checked out.
3. A new short transaction records the events.

A cell is skipped and counted as `stale_cells` if any of these happened while
scoring ran:
- its selected TextUnit changed;
- its candidate list changed;
- the cell was deleted.

The model loads once per process (`get_laya_scorer`, lock-guarded, called via
`to_thread`).

Regression test: `test_connection_is_released_while_scorer_runs`. It uses a
one-connection pool, and the scorer blocks in its worker thread.

## Configuration

Settings live in the nested `tabular_review_laya` (`app/laya_settings.py`):

| Variable | Default | Meaning |
| -------- | ------- | ------- |
| `TABULAR_REVIEW_LAYA__CHECKPOINT` | empty | Empty turns the pass off; the endpoint returns 409 |
| `TABULAR_REVIEW_LAYA__DEVICE` | `cpu` | `cpu`, `cuda` or `mps` |
| `TABULAR_REVIEW_LAYA__THRESHOLD` | `0.10` | Minimum P(SUPPORTS) for a verdict |
| `TABULAR_REVIEW_LAYA__BATCH_SIZE` | `32` | Batch size for scoring |

Startup fails if a checkpoint is set but `model.safetensors` is missing or the
`laya` extra is not installed. There is no fallback model or path.

Install with `uv sync --extra laya`. The extra pins `laya==0.4.28`. It cannot be
combined with `--extra oasis`: camel-oasis pins `transformers<5`, and laya needs
`>=5.17`. This conflict is declared in `[tool.uv] conflicts`. Base dependency
versions are unchanged.

## Reuse-vs-new matrix

| Need | Existing counterpart | Decision | Reason |
| ---- | -------------------- | -------- | ------ |
| Candidate clauses per cell | `tabular_review_candidates` (top-5, SSR rank) | Reuse | Already stored by `fill_review`; no re-ranking |
| Storing the result | `tabular_review_cell_events` + `store.record_event` | Reuse | Existing per-cell audit log; no migration |
| Loading a review | `store.get_review` | Reuse | Loads cells and candidates eagerly |
| Session handling | `fill_review` (load → release → slow work → new session) | Reuse | AGENTS.md DB rule |
| Settings | Nested model like `gliner_settings` | Extend | `config.py` stays the single source |
| Relation scorer | Hosted Jev (`app/jev/system.py`, TypeSafe `jev-latest`) | New: `laya_scoring.py` | C4 is a checkpoint fine-tuned and measured for Swedish Tabular Review. Hosted Jev serves the general model, not this checkpoint, and has not been measured on this task |
| Laya runtime | Optional-extra pattern (`oasis`) | New extra `laya` | Heavy (torch); opt-in |

## Measurements (offline, not mocked)

All numbers come from the realistic ContractForge v2 test: 38 contracts, 637
cells, top-5 candidates per cell. They are measured outside Socialism's test
suite. The unit tests use a fake scorer and say nothing about model quality.

| Model | TR Swedish | TR translated | False SUPPORTS on trap test |
| ----- | ---------- | ------------- | --------------------------- |
| **C4** (this pass) | **92.6 %** | 90.4 % | **1** |
| C5 | 95.1 % | 92.9 % | 11 |
| C6 | 93.6 % | 94.8 % | 9 |

- This pass scores the Swedish text directly. 92.6 % is the figure that applies
  here; 90.4 % (translated) is for reference only.
- C5 and C6 are better on Tabular Review but produce more false SUPPORTS, so
  they are not used.
- Weights: `sha256:14be0a57…`.
- Parity in this repo's environment (`--extra laya`: laya 0.4.28, torch 2.13,
  transformers 5.27, vegaml 0.20.8): the integrated `laya_scoring.py` gives the
  same cell accuracy, 0.926.
- Throughput: about 12 checks/s on a Mac GPU (MPS) in the repo environment
  (15/s in the training environment), and about 94 checks/s on an L4 GPU. The
  model is shared per process; concurrent requests score one at a time. CPU-only hosts are much slower. A review of 10 documents × 10 columns
  is 500 checks.

## Caveats

- **The threshold is provisional.** 0.10 was tuned on bge-m3 candidates from
  ContractForge dev contracts. Socialism ranks with `text-embedding-3-large`
  over real TextUnits, so its candidate sets differ. Re-tune on the
  human-verified key (ticket 43) before trusting the verdicts.
- **The claim uses the column title.** Titles that are not contract terms (for
  example "Avtal") will score poorly.
- **Live measurement belongs in the existing harness.** That is
  `scripts/benchmark_tabular_review_real.py`, kept separate from the mocked
  tests.

## Follow-up

- UI: show the verdict next to the cell. This needs i18n keys and an operator
  guide in `knowledge/manual/`.
- Run the pass as a job instead of a synchronous request for large reviews.
