# Socialism architecture

## Purpose

Socialism is an internal tool for testing political messaging against AI agent populations grounded in local civic context. Swedish UI by default.

This document describes the current system: locally run FastAPI + React processes, Supabase Postgres for durable shared state, SQLite for isolated development and tests, optional OASIS multi-agent simulation, and hybrid HTML reports. The application is not deployed and no hosting provider has been selected.

**Reuse before new (mandatory for coding agents):** [reuse-before-new.md](architecture/reuse-before-new.md) — inventory existing code, tests, interfaces, and workflows, then write a reuse-vs-new matrix before adding a class, module, runner, or domain model. Default to extending existing primitives. Example: [evidence-sufficiency-reuse-audit.md](architecture/evidence-sufficiency-reuse-audit.md).

**Execution policy:** [workflow-first-execution.md](architecture/workflow-first-execution.md) — deterministic first, Jev second, reusable typed subworkflows third, bounded narrative agent last. Production evidence sufficiency is unchanged (PR #420). The complete-EvidenceSet assessor is opt-in.

## High-level view

```mermaid
flowchart LR
    user[Operator] --> browser[Browser<br/>React SPA]
    word[Word desktop<br/>add-in] --> backend

    subgraph local[Developer machine]
        frontend[Frontend process<br/>Vite]
        backend[Backend process<br/>FastAPI]
    end

    supabase[(Supabase project<br/>Postgres · Auth · Storage · vectors)]
    sqlite[(SQLite<br/>local/test + OASIS artifacts)]
    chatllm[Chat LLM<br/>Cerebras / DeepSeek]
    oasis[Optional OASIS<br/>camel-oasis]

    frontend -->|serves SPA| browser
    browser -->|JSON API| backend
    backend --> supabase
    backend -->|persona gen, chat,<br/>messages, Word review| chatllm
    backend -.->|SIMULATION_ENGINE=oasis| oasis
    oasis -.->|artifacts| sqlite
```

## Stack

| Layer | Choice |
| ----- | ------ |
| Frontend | Vite · React · TypeScript · Tailwind · shadcn · React Router |
| Backend | Python 3.12+ · FastAPI · SQLAlchemy · Alembic · pydantic-settings |
| Database | Supabase Postgres via `psycopg` for durable shared state; SQLite via `aiosqlite` for isolated local work and tests |
| Knowledge graph | OverGraph embedded catalogs (knowledge 3072, memory 1536); see [overgraph-knowledge-engine.md](specs/overgraph-knowledge-engine.md). Approved tenant-file model (not wired): one tenant, one file, one lifecycle lock, one active Catalog — [document-qa-overgraph.md](specs/document-qa-overgraph.md) |
| API logs | Rotating file `backend/data/logs/app.log` (uvicorn stdout unchanged) |
| LLM | Cerebras `gpt-oss-120b` default (`CEREBRAS_API_KEY`); DeepSeek via `LLM_PROVIDER=deepseek` |
| Embeddings (SSR) | OpenAI `text-embedding-3-large` (`OPENAI_API_KEY` required) |
| Simulation | `SIMULATION_ENGINE=none` (default) or `oasis` (optional extra) |
| Workflow engine (research) | Pinned [`kajmund/swe`](https://github.com/kajmund/swe) (`swe-engine` + `swe_native`); Socialism keeps host adapters only — [swe-consumer.md](guides/swe-consumer.md) |
| Auth | Supabase magic link; optional localhost-only `/dev-in` shortcut |
| Runtime | Local frontend and backend processes; no hosting target selected |

`DATABASE_URL` selects the database. Supabase uses `postgresql+psycopg://`; SQLite remains a supported local/test dialect.

## System boundaries

- **Browser:** thin SPA. Renders admin UI; calls FastAPI over JSON. Never holds service-role credentials or runs simulation logic.
- **Backend:** authoritative for CRUD, LLM calls, background jobs, OASIS orchestration, and report generation.
- **Supabase:** one project owns durable product state, Auth, private files, reports and research vectors. Server-only storage and vector operations share the backend service-role credential.
- **SQLite:** local/test product state and OASIS simulation artifacts.
- **Chat LLM:** persona generation, anecdotes, library chat, run-scoped interviews, message variants/URL summarize, Word review, panel/help chat. Default Cerebras `gpt-oss-120b` + medium reasoning; DeepSeek is the same `app.llm` path for A/B.
- **OASIS (optional):** multi-agent Twitter/Reddit-style simulation via `camel-oasis`. Heavy optional install (`uv sync --extra oasis`).
- **SWE (pinned external):** deterministic SWD 1.0 workflow kernel in [`kajmund/swe`](https://github.com/kajmund/swe). Socialism imports `swe` / `swe_native` and owns research/host adapters (`swe_bridge`, `swe_host`, OverGraph run store). No in-repo engine copy and no dual research runner — [swe-consumer.md](guides/swe-consumer.md).

## Domain model

| Entity | Role |
| ------ | ---- |
| **Persona** | Biography, tone, local context, optional anecdote (`anekdot`) |
| **Population** | Named set of persona members (+ recipe/fingerprint for generation) |
| **Message** | Budskapsbibliotek entry; can be linked into tick injections |
| **CatalogList** | Editable grunddata lists (orter, occupations, …) with district LLM context |
| **Run** | Simulation körning: timeline (`main_ticks`), optional branch, OASIS options, status, results. Table `runs`. |
| **ExecutionRun** | Generic work/investigation container (product name: Run). Table `execution_runs`. Not a legal case and not a simulation körning. |
| **ExecutionAttempt** | One concrete execution of an ExecutionRun (product: Attempt), with immutable snapshots once started. Table `execution_attempts`. |
| **EvidenceSet** | Building, frozen, or failed knowledge snapshot reused by Attempts in the same ExecutionRun. |
| **CanonicalDocument** | Stable source identity (upload, lagen.nu via adapter, later APIs). Deduplicated on `(customer_id, source_type, canonical_uri)`. Planned catalog type, user labels, and corrections belong here; see [document-catalog-integration.md](specs/document-catalog-integration.md). |
| **DocumentVersion** | Immutable temporal occurrence of a CanonicalDocument. Reuse only the current version when the hash matches; a recurring historical hash creates a new row. Planned extracted properties and source excerpts belong on the version where the text was found. |
| **DocumentSection** | Hierarchical structural region inside a DocumentVersion. |
| **TextUnit** | Canonical passage belonging to one DocumentVersion. Embeddings, Q&A, and later claims/research ground here. |
| **PersonaMessage** | Chat turns — library chat (`run_id` null) or run-scoped interview |
| **Job** | Background work: `population_generate`, `run_simulate`, `report_generate` |
| **Report** | Hybrid HTML report over one or more run attempts |

Simulation `Run` and execution `ExecutionRun` are different models. Do not reuse `runs` for panel / Word / DD / procurement work.

### Execution domain (Run → Attempt → EvidenceSet)

Platform-level lifecycle in `backend/app/services/execution/`. An **ExecutionRun** is a long-lived investigation (mandatory `customer_id`, plus `module`, `title`, `context`). An **ExecutionAttempt** is one execution: `configuration_snapshot`, `input_snapshot`, `research_objective_snapshot`, and `research_plan_snapshot` are historical JSON, not pointers to live config. An **EvidenceSet** snapshots `ResearchEvidence` into `evidence_set_items` (excerpt, locator, provenance, original evidence id, ordinal, content hash) and becomes immutable when frozen. `clone_attempt` (and `POST /execution/attempts/{id}/clone`) creates a new `ready` Attempt with `parent_attempt_id`, the same frozen `evidence_set_id`, copied input/research snapshots, and no result. Optional `configuration_snapshot` is a full replacement — no merge. Source Attempt and EvidenceSet are never mutated. Clone is not idempotent.

Statuses on Attempt: `created`, `researching`, `ready`, `running`, `completed`, `failed`. `execute_attempt_research` (`app/services/research/execution.py`) first resolves an immutable Attempt-level `research_objective_snapshot` and an injectable `ResearchPlanner` into a validated initial `research_plan_snapshot` (explicit `ResearchPlan` remains a test/internal path). The planner is only offered evidence natures the attempt's capability registry can execute (`ResearchRouter.available_source_types` when a router is passed; otherwise the same standard capability descriptors that `build_standard_research_router` registers, introspected without a session-bound router); a generated empty plan is invalid. Planner/model/invalid-plan failure leaves the Attempt `created`. It then claims `created → researching`, writes `research_runtime_needs` for the initial wave, and seeds one `ResearchNeedExecution` per need (`pending → running → completed/failed`). Retrieval is bounded by `research_need_concurrency` (claim and persist stay outside that limit). Source candidates overlap up to `research_source_concurrency` (default 1) per need; candidates that share one `AsyncSession` stay serial. lagen.nu document fetches overlap up to `research_document_concurrency` (default 1); ingest stays serial, interpret overlaps under the same document limit, and graph write-back flushes after interpret. Limiter objects live in `app.services.research.concurrency` and rebind when the running event loop changes. After each wave barrier an immutable `research_evidence_quality` row is persisted per item (declared authority / recency / source nature / corroboration, optional injectable relevance). Then a `ResearchAssessment` pass judges the **accumulated** EvidenceSet against the original snapshot. That is **local sufficiency**: whether the questions already on the runtime inventory are supported. Quality is inspectable; v1 does not discard evidence or flip sufficiency from an aggregate score. See [research-evidence-quality.md](guides/research-evidence-quality.md). `insufficient` asks an injectable `FollowUpResearchPlanner` for novel `ResearchNeed`s, persists them (lineage + wave) **before** the next retrieval wave, and reassesses. When the local loop is terminal (`no pending needs` + latest assessment `sufficient`), an injectable `ResearchCompletenessReviewer` judges the **original persisted research objective**. That is **global completeness**: a locally well-supported plan can still have omitted a material question. The reviewer is offered the same executable source types as the planner (`ResearchRouter.available_source_types()` when a router is passed; otherwise the same session-independent standard capability descriptors). A material omitted question may still be identified; only executable source types become runnable `ResearchNeed`s. Catalog types the capability registry cannot run are an explicit `capability_unavailable` gap, not a novel follow-up. `complete` is the freeze barrier. `incomplete` persists candidate questions as `origin=global_completeness` runtime needs (source pass + rationale) through the same validate/dedupe/budget/retrieval machinery, then reassesses and gates again. The EvidenceSet stays `building` across waves. The loop stops on local+global complete (`stop_reason=sufficient` plus a persisted complete pass), `max_iterations`, `max_needs`, `no_novel_followups`, `max_completeness_passes`, or `capability_unavailable` and only then freezes + `ready`. Budget exhaustion while globally incomplete is a completed research outcome that still exposes the latest incomplete pass and the stop reason. Assessor/planner/completeness-reviewer/model/parsing/worker failure is fail-closed: EvidenceSet and Attempt are marked `failed` without freezing. See [research-completeness.md](guides/research-completeness.md). Tenant scope always comes from the Run. Source-level errors complete that need and do not fail the Attempt. `ResearchRouter` resolves each `ResearchNeed` through a KnowledgeProvider capability registry: declared constraints (v1: `source_types` as evidence natures, plus optional domain/modality/capability filters) select a bounded provider set programmatically. MCP/API/vector-store/dataset are access metadata, not top-level source types. Unknown or unmatched capabilities are explicit `error` / `not_found` — never a silent fallback. See [knowledge-provider-registry.md](guides/knowledge-provider-registry.md). Before provider retrieval, `execute_attempt_research` may resolve a runtime need to a persistent `KnowledgeQuestion` and do a bounded one-hop `ANSWERED_BY` lookup. Candidates are normalized into `ResearchEvidence` and re-enter the existing EvidenceSet + quality + local sufficiency path; they cannot mark a need sufficient by themselves. Question/evidence storage is adapter-only behind `QuestionEvidenceGraph`. See [research-question-evidence.md](guides/research-question-evidence.md).

`execute_generic_panel_attempt` (`app/services/panel/attempt_execution.py`) is the first method bridge: a `ready` Attempt with a same-run frozen EvidenceSet is claimed `ready → running`, the frozen items are rendered as `[E#]` prompt evidence, existing `generic_panel` runs in `frozen_evidence` mode (no new ResearchPlan, no live expert tools), and a historical `execution_attempt_results` row snapshots the `PanelResult`. Fatal panel failure marks the Attempt `failed` and leaves the EvidenceSet frozen.

The first HTTP vertical is `/execution`: create Run/Attempt, `POST .../research` (202 accept + DB lease; worker calls `execute_attempt_research` + standard `ResearchRouter`), `POST .../execute` (method dispatcher, v1 `generic_panel` only), `POST .../clone` (reuse frozen EvidenceSet, optional config replacement), then read Attempt / Evidence / immutable Result. Persisted `ResearchProgressEvent` rows (`GET .../progress-events?after_sequence=`) are an audit/projection of those domain transitions — not a second source of truth. Live fan-out reuses the in-process WebSocket hub (`/ws/research`, attempt-scoped, same kund path as Attempt). Delivery is scheduled after commit (at-least-once, best-effort) so a hung socket cannot roll back research; catch-up works without a socket. The background worker emits the same stream from its own sessions. See [research-progress-events.md](guides/research-progress-events.md) and [research-durable-execution.md](guides/research-durable-execution.md). Scope comes from `ExecutionRun.customer_id`. The SPA has a read-only inspector at `/execution/runs/:runId`. No Word integration.

### Run timeline shape

- **Tick:** `day`, `silent`, `injections`, `rounds`, `measurements`, planned `interviews`
- **Silent tick:** no new injections; still runs population reaction rounds under OASIS
- **Branch:** after shared stem (`afterIndex`), variants `a` / `b` with `mode`:
  - `ab` — two message formulations (labels “Version A/B”)
  - `stimulus_control` — labels “Med stimulus” / “Kontroll (ingen injektion)”; backend does **not** strip B injections — the admin UI builds silent control ticks via `makeStimulusControlBranch`
- **Oasis options:** `platform` (`twitter` \| `reddit`), `allow_population_create_post`
- **Quality:** each OASIS variant may include `quality_warnings` from lexical convergence analysis (phrase echo / cross-agent reuse)

See [runs-interviews-and-quality.md](guides/runs-interviews-and-quality.md) for API shapes, interview scopes, and constraints.

## Public API (routers)

Mounted by `_register_routers` in [`backend/app/main.py`](../backend/app/main.py). Product-module routers
(`dd`, `politik`, `expertgranskning`, `rattsunderlag`) are mounted from
[`MODULE_REGISTRY`](../backend/app/modules/registry.py); `_register_routers` is the authoritative list —
update this table when it changes.

| Area | Router module | Prefix / routes | Purpose |
| ---- | ------------- | --------------- | ------- |
| Health | `health` | `GET /health`, `GET /health/research-vector` | Liveness + research vector runtime status |
| Auth | `local_login` | `POST /auth/local-login` | Backend-issued development token (explicitly enabled) |
| Account | `me`, `profiles`, `users` | `GET/PATCH /me`, `/profiles/{user_id}/avatar`, `/users` | Current account, avatar, invites, user admin |
| Kunder | `kunder` | `/kunder` | Customer CRUD + projekt |
| Configurations | `configurations` | `/configurations` | Prompt maps + `ssr_temperature` + per-config catalog; one active globally |
| Modules | `modules` | `GET /modules` | Public product-module metadata |
| Catalog | `catalog` | `/catalog` | Editable grunddata lists |
| Personas | `personas` | `/personas` | CRUD, generate, duplicate, library chat (+ delete/resend) |
| Populations | `populations` | `/populations` | CRUD, generate, members, duplicate |
| Runs | `runs` | `/runs` | CRUD, start, duplicate, attempt delete, post-hoc interviews |
| Messages | `messages` | `/messages`, `/messages/images` | Budskapsbibliotek + URL summarize + variant generation + message images |
| Anchor sets | `anchor_sets` | `/anchor-sets` | SSR anchor-set CRUD |
| Label vocabularies | `label_vocabularies` | `/label-vocabularies` | Global SSR tone/style label vocabulary |
| Playground | `playground` | `/playground` | Admin calibration: anchors, SSR rate/compare, prompt side-by-side, agent tools (no persistence) |
| DD | `dd` | `/dd` | Due Diligence module endpoints |
| Expertgranskning | `expertgranskning` | `/expertgranskning` | Word/expert review orchestration (also `WS /ws/expertgranskning`) |
| Rättsunderlag | `rattsunderlag` | `/rattsunderlag` | Legal research module endpoints |
| Execution | `execution` | `/execution` | Generic Run → Attempt → research → method execute → Evidence/Result (not simulation `/runs`) |
| Panel | `panel`, `panel_catalog` | `/panel` | Panel sessions + panel catalog (sub-questions, expert profiles) |
| Jobs | `jobs` | `/jobs` | Create/list/get background jobs |
| Reports | `reports` | `/reports` | Queue report, list, get, `GET /reports/{id}/html` |
| SME | `sme` | `/sme` | SME panel inbox, messages, expert turns |
| Live speech | `live_speech` | `WS /ws/live-speech` | Streaming live-speech turns |
| Voice workspaces | `voice_workspaces`, `document_ingest_batches`, `voice_workspace_inbox`, `workspace_exports` | `/voice-workspaces` | Voice workspace canvases, ingest batches, expert inbox, artifact exports |
| Workspaces / chats | `workspaces`, `workspace_chats`, `workspace_conversations` | `/workspaces`, `/workspace-chats`, `/workspace-chat` | Workspace shell, document chats, conversation sessions/threads/tools |
| Embeddings cache | `embeddings` | `/embeddings/cache` | List/clear disk-backed SSR anchor embeddings |
| TTS cache | `tts_cache` | `/tts/cache` | List/clear TTS cache |
| OverGraph | `overgraph` | `/overgraph` | Inspect OverGraph catalogs/nodes |
| Expert memory | `expert_memory` | `/expert-memory` | Expert memory list/edit/delete |
| LLM settings | `llm_settings` | `/llm` | LLM configurations, prompt-field overrides, model probe |
| Feedback | `feedback` | `/feedback` | Operator feedback items |
| Help | `help` | `/help` | Help chat (`POST /help/chat`) + message history |
| Spindoctor | `spindoctor` | `/spindoctor` | Spindoctor chat + widget config |
| Underlag | `underlag` | `/underlag` | Underlag folders/objects + file download |
| WebSocket | `ws`, `sme_ws`, `sme_group_voice_ws`, `live_speech` | `WS /ws/jobs`, `/ws/reports`, `/ws/runs`, `/ws/research`, `/ws/panels`, `/ws/expertgranskning`, `/ws/chat`, `/ws/sme`, `/ws/sme-group-voice`, `/ws/live-speech` | Live job/report/run/research/panel/Word-review/chat push (persisted rows stay authoritative) |

Word add-in (`word-addin/`) is a client of `/expertgranskning` + `WS /ws/expertgranskning`; it mounts no backend routes.

Interactive OpenAPI: `http://localhost:8000/docs`.

## Run lifecycle

1. **Configure** at `/runs/new` (guided wizard: Grund → Tidslinje → Granska) or `?mode=quick`.
2. **Persist** via `POST /runs` / `PUT /runs/{id}` (timeline JSON + optional branch + oasis options).
3. **Start** via `POST /runs/{id}/start`:
   - Rejects if already `running`
   - Freezes message-library bodies into injections when `message_id` is set
   - Sets status `running`, enqueues `run_simulate` job, returns **202** + `job_id`
4. **Worker** (`app/services/jobs.py`):
   - `run_simulate` jobs wait on `MAX_CONCURRENT_SIMULATION_JOBS` (default 2) before leaving `pending`
   - `SIMULATION_ENGINE=none` → empty attempt, status `done`
   - `SIMULATION_ENGINE=oasis` → `simulate_run` runs A/B variants concurrently (full population + injectors, all ticks)
5. **Results** stored as `results.attempts[]` (newest first). Each attempt has `variants[]` with posts, comments, follows/mutes/reports, trace, action histogram, tick markers, measurements, quality warnings.
6. **Re-run** appends a new attempt; individual attempts can be deleted.
7. **Reports** via `POST /reports` with `{ sources: [{ run_id, attempt_id }], title? }` → `report_generate` job → artifacts under `backend/data/reports/{id}/`.

Interrupted jobs are marked failed on backend startup (after migrations exist).

## LLM and chat flows

| Flow | Where | Notes |
| ---- | ----- | ----- |
| Persona generate | `POST /personas/generate` | Selected chat LLM or weighted stub sampling (`PERSONA_GENERATOR`) |
| Persona anecdote | persona / population gen | Short `anekdot` (≤20 words, non-political); see runbook |
| Library chat | `WS /ws/chat` (REST `POST /personas/{id}/chat` still) | Streamed tokens; `PersonaMessage` with `run_id = null`; delete/clear/resend via REST |
| Planned tick interviews | tick `interviews[]` | OASIS `ManualAction(INTERVIEW)` after reaction rounds |
| Post-hoc run interview | `WS /ws/chat` scope `run_interview` (REST still) | Scoped by attempt/variant/`through_tick_index`; feed cutoff via `run_tick_context` |
| Message variants / URL | `/messages/*` | Budskapsverkstad helpers |
| Report | report job | Deterministic metrics/charts + SSR tone/style (embeddings); no LLM narrative |

The selected chat provider key is required even when `PERSONA_GENERATOR=stub` — there is no heuristic LLM fallback for chat/reports, and no automatic fallback between Cerebras and DeepSeek.

Library chat and post-hoc run interviews share the `persona_messages` table but are **separate threads** (null vs set `run_id`). Planned tick interviews are OASIS actions, not rows in that table.

## OASIS (optional)

- Install: `cd backend && uv sync --extra oasis`
- Enable: `SIMULATION_ENGINE=oasis`
- A/B (and stimulus/control) variants run concurrently under distinct artifact dirs
- Cap overlapping körningar with `MAX_CONCURRENT_SIMULATION_JOBS`
- DeepSeek credentials are mirrored into env vars CAMEL reads (`apply_oasis_env`)
- Platforms: Twitter (default) or Reddit (scenario clock for tick markers)
- Injectors always post via manual actions; population `CREATE_POST` is gated by `oasis_options`
- Swedish environment prompts + action semantics in `oasis_swedish.py` / `oasis_profiles.py`
- Lexical convergence (`quality_warnings`) flags injection phrase-echo and cross-agent reuse (default ≥40% of population agents)
- Artifacts: `backend/data/oasis/run_{id}/{variant}/` (profiles + `simulation.db`)
- Per-attempt logs: `backend/data/oasis/run_{id}/attempts/{attempt_id}/{variant}.log` (also `log_path` / `log_dir` on stored results)
- CLI helper (persists attempt): `uv run python -m app.services.oasis_run --run-id N`
- Model benchmark (wall time + output metrics; does not persist attempt): `uv run python scripts/benchmark_simulation_models.py --run-id N` — see [backend setup](guides/backend-setup.md#benchmark-deepseek-models)

## Frontend surfaces

Admin UI (Devbrains charcoal + gold): `/runs`, `/personas`, `/populations`, `/messages`, `/tools` (configurations / playground / embedding cache), `/jobs`, `/reports/:id`.

Admin pages call FastAPI via `VITE_API_BASE_URL`. The SPA gates routes behind Supabase magic-link authentication (`/login`); the localhost-only `/dev-in` route can install a backend-issued development token when explicitly enabled. The API client reads the active token through `authAdapter.getAccessToken()`.

## Configuration sources

| Service | Module | Rule |
| ------- | ------ | ---- |
| Backend | `backend/app/config.py` | No `os.getenv` / `load_dotenv` in app code |
| Frontend | `frontend/src/lib/env.ts` | No direct `import.meta.env` outside that module |

Fail fast on missing required config.

## Current limitations

- No hosted frontend or backend environment
- No durable external job queue (in-process background tasks; Attempt research uses a DB lease, not a second job model)
- Reports are hybrid HTML, not PDF
- Supabase cutover requires a configured persistent `DATABASE_URL` and a one-time verified import of the existing SQLite data

## Related docs

- [SWE consumer runbook](guides/swe-consumer.md)
- [swe-gym experiment runbook](guides/swe-gym.md)
- [Tabular Review developer runbook](guides/tabular-review.md)
- [GLiNER2 span proposer runbook](guides/gliner-span-proposer.md)
- [OverGraph Owner mode runbook](guides/overgraph-owner-mode.md)
- [TextUnit knowledge](guides/text-unit-knowledge.md)
- [Durable research execution](guides/research-durable-execution.md)
- [Runs: interviews, branches, quality](guides/runs-interviews-and-quality.md)
- [CI](guides/ci.md)
- [Backend setup](guides/backend-setup.md)
- [TTS cache](guides/tts-cache.md) and the [word-level caching investigation](guides/tts-word-cache.md)
- [Frontend setup](guides/frontend-setup.md)
- [Supabase](guides/supabase-setup.md)
- [Client brief](client-brief.md)
- Operator OKF manuals: [knowledge/manual/](../knowledge/manual/)
- Root [README](../README.md) and [AGENTS.md](../AGENTS.md)
