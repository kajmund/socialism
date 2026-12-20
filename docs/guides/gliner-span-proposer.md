# GLiNER2 span proposer (developer runbook)

Optional, **off-by-default** research step that proposes typed spans for
incomplete needs after a wave assessment returns `insufficient`. GLiNER2
never marks a need RESOLVED by itself: proposals land as derived evidence;
normal assessment decides their use. JEV still owns meaning decisions.

**Last verified against `main`:** `3ce0de06` (2026-12-20) — dual gate still
env + `configuration_snapshot.gliner_span_proposer`; no `gliner2` uv extra.

Product/experiment background:
[`docs/architecture/gliner2-investigation-integration.md`](../architecture/gliner2-investigation-integration.md).
Frozen blind-test chain notes live under `docs/architecture/gliner2-*`.

## Intent

| Owns | Location |
| --- | --- |
| Gate + orchestration | `app/services/research/gliner/service.py` (`maybe_run_gliner_step`) |
| Child-process model I/O | `gliner/proposer.py` + `gliner/worker.py` |
| JEV arm D / contracts | `gliner/proposal.py`, `gliner/contract.py` |
| Persist derived findings | `gliner/persistence.py` |
| Wave hook (production) | `loop_control.finish_research_wave` → called from SWE `research.finish_wave` via `swe_bridge` |
| Nested settings | `app/gliner_settings.py` on `settings.gliner_span_proposer` |

## When it runs

Both gates must be true, otherwise the step is a no-op
(`service.is_opted_in` + `settings.gliner_span_proposer.enabled`):

1. **Global switch:** `settings.gliner_span_proposer.enabled` (env
   `GLINER_SPAN_PROPOSER__ENABLED=true`). Default `false`.
2. **Per-attempt opt-in:** `ExecutionAttempt.configuration_snapshot["gliner_span_proposer"] is True`
   (`OPT_IN_KEY` in `gliner/service.py`).

Set the snapshot when creating the attempt:

```http
POST /execution/runs/{run_id}/attempts
{ "attempt_type": "…", "configuration_snapshot": { "gliner_span_proposer": true } }
```

Clone (`POST /execution/attempts/{id}/clone`) can replace
`configuration_snapshot` the same way. Env alone is not enough.

Additionally the wave assessment must be `insufficient`, and a need must
declare `span_types` while still lacking a proposal for the current evidence
fingerprint. Sufficient assessments never call the proposer.

## Settings (defaults)

Nested pydantic settings; env uses double-underscore nesting:

| Field | Default | Notes |
| --- | --- | --- |
| `enabled` | `false` | Global kill switch |
| `model` | `fastino/gliner2.5-multi-v1` | Loaded once per worker process |
| `threshold` | `0.3` | Model extract threshold |
| `max_excerpt_chars` | `4000` | Truncate unit text before inference |
| `max_units_per_need` | `8` | Cap units scanned per need |
| `max_spans_per_unit` | `12` | Cap proposals considered per unit |
| `max_jev_calls_per_need` | `24` | Hard Jev budget; truncation is reported |
| `max_jev_calls_per_step` | `96` | Step-wide Jev budget |
| `inference_timeout_seconds` | `60` | Kill the child process on timeout |

Example `.env` (still needs the attempt snapshot opt-in):

```env
GLINER_SPAN_PROPOSER__ENABLED=true
GLINER_SPAN_PROPOSER__THRESHOLD=0.3
```

## Runtime shape

1. `finish_research_wave` assesses the EvidenceSet.
2. On `insufficient`, `maybe_run_gliner_step` materializes qualified units,
   releases DB work before inference (same DB-before-external rule).
3. A dedicated child process (`python -m app.services.research.gliner.worker`)
   loads `gliner2.AutoExtractor` once and answers JSON-lines requests.
4. JEV contrast (`span-need-contrast-v1` / date arm) classifies proposals.
5. Findings persist as derived items (`DERIVATION=gliner_span_proposal`,
   provider `gliner_span_proposer`); assessment is refreshed for the wave
   decision.

`gliner2` is a **heavy optional** dependency (torch + transformers). There is
**no** `[project.optional-dependencies]` extra for it in
`backend/pyproject.toml` today (unlike `oasis` / proposed `laya`) — install
the packages into the research runtime yourself. It is not a required
backend install. If the global switch is on and the package is missing, the
step fails loud (`GlinerStepError`) — no silent fallback to “extractor only”.

## Local checks

```bash
cd backend
# Unit / integration coverage (mocks the worker; does not download the model):
uv run pytest tests/test_gliner_service.py tests/test_gliner_span_proposer.py \
  tests/test_gliner_batching.py tests/test_gliner_worker.py
```

Live model work needs `gliner2` (+ torch/transformers) available to the
worker process and both gates enabled.

## Common pitfalls

| Symptom | Cause | Fix |
| --- | --- | --- |
| Step never runs | Global switch off and/or snapshot opt-in missing | Set `GLINER_SPAN_PROPOSER__ENABLED` **and** create/clone the attempt with `configuration_snapshot.gliner_span_proposer=true` |
| Loud failure mentioning `gliner2` not installed | Switch on without optional runtime | Install torch + transformers + gliner2 manually (no uv extra); or leave the switch off |
| Expecting needs to resolve from NER confidence alone | Out of contract | GLiNER proposes; JEV + research assessment decide |
| Holding a SQL session across inference | Violates AGENTS.md DB rule | Step already releases connections; do not reintroduce held sessions |
| Treating architecture blind-test docs as the runbook | Those are experiment records | Use this guide for wiring; `docs/architecture/gliner2-*` for measurements |

## Related

- Integration decision: [gliner2-investigation-integration.md](../architecture/gliner2-investigation-integration.md)
- Durable research / reclaim: [research-durable-execution.md](research-durable-execution.md)
- SWE consumer path: [swe-consumer.md](swe-consumer.md)
- Backend env table: [backend-setup.md](backend-setup.md)
