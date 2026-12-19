# Agent Instructions

This file is the source of truth for any coding agent (Claude Code, Cursor, Codex, etc.) working in this repo. Read it before touching code.

## Critical rule: release database connections before external calls

**Mandatory for every code path: never hold a checked-out database connection, an open transaction, or a database lock while calling or waiting for an external service. Violations block approval of a change.** This includes LLMs, embeddings, MCP, HTTP APIs, remote vector stores, object storage, streaming, retries and cache hits as well as misses.

- Split work into three phases: a short database transaction to load/materialize inputs; external work with the connection returned to the pool; a new short transaction to persist results.
- End the input transaction deliberately: commit intended durable writes, or roll back read-only/abandoned work. Do not commit a caller's unrelated pending writes just to release a connection; give the operation its own transaction boundary.
- A `SELECT` can start a transaction and retain a connection. An `AsyncSession` staying alive does not mean its connection has been released. Materialize everything needed, including ORM fields, before external work; avoid lazy loads that reopen a transaction during that work.
- Never put external calls inside `session.begin()`, database lock scopes, or connection contexts. Apply the same rule inside database-backed provider/cache adapters; nested sessions must not make the caller retain a connection while another session or service is awaited.
- Increasing pool size/timeouts or adding a fallback is not a fix. Correct transaction ownership and release connections on success, failure and cancellation.
- When adding or changing a path that combines database access and external calls, include a focused regression test proving another client can acquire a connection while the external call is pending. Prefer a one-connection pool so accidental retention fails visibly.

## Overgraph ownership (permanent architecture rule)

Every active Overgraph catalog has exactly one authoritative Owner. Ownership is
logical per catalog; process placement is separate (initially one Owner process
per active catalog). Backend processes, workers and experts must not open or
write an Owner-owned catalog directly. No silent fallback to local catalog
access.

- The catalog is the isolation boundary. Shared knowledge, tenant knowledge,
  memory, workflow and cache are separate catalogs when their data/lifecycles
  require it. Route by catalog and enforce access before graph operations; do not
  add a generic tenant filter inside the graph.
- Use the same Owner protocol, transactions, lifecycle and routing for every
  catalog type. Different catalog types may have semantic repositories, not
  different Owner implementations.
- Owner owns catalog lifecycle, authoritative graph operations, bounded queries
  and vector search, atomic mutations/durability, generations and change
  history. Backend/SWE/Jev/experts own workflows, routing, business logic,
  reasoning and orchestration. Owner is not an agent/workflow engine.
- Overgraph is authoritative for graph knowledge stored there. Tantivy, caches
  and projections are derived and rebuildable. SQL is for application metadata,
  document administration and orchestration, not a competing clause/document
  understanding store.
- Knowledge changes publish nodes/relations, provenance, generations and derived
  index change records atomically where applicable. Failed mutations and
  duplicate replays must not create new changes.
- Derived indexes must not produce misleading evidence: validate stale
  candidates against Owner (document version, fact status, validity), fail
  explicitly on lag, and keep generation/checkpoints durable.
- One Owner serializes writes per catalog; reads may run in parallel under
  verified guarantees. Keep `read_write` + four read workers as default and
  `--lock-mode global` as diagnostic fallback. No multiple writing Owners.
- No unnecessary backward compatibility: the project has no customers. Remove
  legacy/duplicated paths once migration is verified.
- Reuse existing Owner functionality before building new stores, queues, index
  processes or abstraction layers.
- `write_paths_ready` is per catalog type/function, not a false global guarantee;
  do not set it true until every relevant production path has a runtime
  acceptance test with direct catalog access forbidden.

Full decision record: [docs/architecture/catalog-owner-routing.md](docs/architecture/catalog-owner-routing.md).

## Product

**Socialism** — internal tool for political messaging simulation and due diligence against AI agent populations (personas grounded in local context). Swedish UI by default.

## Reuse before new (mandatory for coding agents)

**This is a permanent standard. Every spec, experiment, and implementation must follow it before adding abstractions.**

1. Inventory existing code, tests, interfaces, workflows, and related patterns.
2. Write a reuse-vs-new matrix (existing counterpart, reuse/extend/new, justification if new).
3. Default to extending SWE, Jev, assessment, quality, and `loop_control`. New frameworks, wrappers, parallel runners, or duplicated domain models need an explicit documented reason.
4. Prove the reused path with a real integration test that invokes the existing primitive.
5. Keep mocked/scripted benchmarks separate from live model measurements. Do not present scripted scores as model quality.

Full standard: [docs/architecture/reuse-before-new.md](docs/architecture/reuse-before-new.md). Example matrix: [docs/architecture/evidence-sufficiency-reuse-audit.md](docs/architecture/evidence-sufficiency-reuse-audit.md).

## Architecture-first RCA (product + engine boundary)

Treat a bug as an RCA before a patch. Inventory existing Owner, SWE, Jev and
Research-bridge paths first (`Reuse before new` above). Ask: wrong
architecture; function needed; SWE generic vs Socialism adapter vs Research
epistemics; would this add a parallel store or keep a retired engine copy.

OverGraph catalogs hold knowledge nodes, relations and provenance. Original
document bytes stay in the product's document administration / object store,
not as graph payloads. Do not add a second research scheduler, knowledge
SQLite, or local SWE engine copy. Research remains a pinned consumer;
Socialism does not implement Research.

## Execution policy (workflow-first)

**Deterministic first, Jev second, reusable typed subworkflows third, bounded narrative agent only when Jev says it is necessary and deterministic quality gates permit.** Agent tools are allowlisted typed workflows — not generic search or database tools. Strict prompts, schemas, provenance, budgets, and recursion limits. Do not silently truncate evidence.

This is the execution policy for new orchestration. Today's production evidence-sufficiency assessor stays on the PR #420 budgeted Cerebras path. The complete-EvidenceSet assessor is an opt-in experiment.

Full policy: [docs/architecture/workflow-first-execution.md](docs/architecture/workflow-first-execution.md). Reuse audit: [docs/architecture/evidence-sufficiency-reuse-audit.md](docs/architecture/evidence-sufficiency-reuse-audit.md). Experiment: [docs/guides/evidence-sufficiency-experiment.md](docs/guides/evidence-sufficiency-experiment.md).

## Stack

- **Backend:** Python + FastAPI
- **Frontend:** Vite + React SPA + TypeScript
- **Persistent database:** Supabase Postgres via SQLAlchemy + `psycopg`
- **Local/test database:** SQLite via SQLAlchemy + `aiosqlite`
- **Migrations:** SQLAlchemy models + Alembic from the backend
- **Auth:** Supabase magic link (email). Role + kund binding live in `user_accounts` on the backend.
- **Runtime:** Local development only; no hosting target has been selected
- **LLM:** Cerebras `gpt-oss-120b` default via OpenAI-compatible SDK; DeepSeek retained for A/B (`LLM_PROVIDER=deepseek`)
- **Embeddings (SSR):** OpenAI `text-embedding-3-large` (separate `OPENAI_API_KEY`)

The application stack is locked unless explicitly changed. Hosting is not part of that lock: no provider has been selected. Persistent database code and migrations must support PostgreSQL; keep SQLite support for local development and fast tests.

## Repo layout

```text
socialism/
├── AGENTS.md           # this file
├── README.md
├── .github/workflows/  # CI (pytest, frontend checks, OKF validate)
├── okf.project.yaml    # OKF project (end-user manuals → MCP later)
├── data/               # local corpus + download script (payloads gitignored)
├── docs/               # developer specs, briefs, setup, architecture
├── integrations/       # MCP servers + shared OKF helpers
├── knowledge/          # OKF bundles (end-user manuals)
│   └── manual/         # Swedish operator guides
├── backend/            # FastAPI service (see backend/AGENTS.md)
├── crates/swe-gym/     # experiment consuming the pinned standalone SWE repo
├── frontend/           # React SPA (see frontend/AGENTS.md)
└── word-addin/         # Word desktop task pane (expertgranskning)
```

## Documentation split

Keep audiences separate:

| Location | Audience | Contents |
| -------- | -------- | -------- |
| `docs/` | Developers / agents shipping code | Setup, architecture, engineering notes. Execution policy: [docs/architecture/workflow-first-execution.md](docs/architecture/workflow-first-execution.md) |
| `knowledge/manual/` | Operators using the Swedish UI | OKF how-to guides (`type: guide`) |

Rules for agents:

- **New user-facing UI flows** → add or update a guide under `knowledge/manual/` (Swedish, no implementation detail) and list it in `knowledge/manual/index.md`.
- **Snabbrapport layout or metrics** → update the operator guide `knowledge/manual/lasa-simuleringsrapport.md` (and `knowledge/manual/log.md` when the change is user-visible).
- **Setup, API, architecture, env, troubleshooting for builders** → `docs/` (and service `AGENTS.md` files).
- Do not duplicate the same guide in both places.
- Reuse existing manual tags: `korningar`, `personas`, `populationer`, `budskap`, `grunddata`, `jobb`, `rapporter`.
- Reserved OKF files: `index.md` (listing; root may have only `okf_version` frontmatter), `log.md` (changelog). Concept guides need YAML frontmatter with non-empty `type`.
- Validate before merging manual changes: `make knowledge-validate`.

OKF MCP (later): `npx -y @mfdaves/okf-mcp@0.3.3 --project ./okf.project.yaml mcp`.

## Frontend visual system

- **Visual source of truth:** [`frontend/mockup/extracted/`](frontend/mockup/extracted/) (HTML/CSS/JSX mockup + Devbrains tokens under `_ds/`). Match that look and density for **all admin pages and reports** — do not invent a parallel visual language.
- **Admin surfaces** (Personas, Populationer, Körningar, Jobs, Tools, …): Devbrains charcoal + gold — Tailwind tokens in `frontend/src/index.css` + shadcn, aligned with the mockup. Dense run-config chrome lives in `frontend/src/styles/admin-runs.css`.
- **Reports** (HTML under `/reports/:id` and backend-generated `report.html`): same visual system as the mockup/admin chrome (typography, charcoal/gold, spacing, hierarchy) — not a generic document stylesheet.
- **Admin scrolling:** nothing may scroll under the left sidenav (or the mobile top bar). See [frontend/AGENTS.md](frontend/AGENTS.md) → **Admin shell / scrolling** (`admin-page` / `admin-page-body`). Do not reintroduce sticky/fixed nav over page content.

## Frontend i18n (mandatory)

**When changing or updating the GUI, always use the i18n system.** Do not hardcode user-facing strings (labels, headings, buttons, placeholders, toasts, empty states, aria-labels, error copy, etc.) in components.

- Add/update keys in `frontend/src/i18n/messages/sv.ts` and the matching keys in `en.ts`.
- Render via `useLocale()` → `t("section.key")` (and `intl` for dates/numbers).
- Full workflow and exceptions: `frontend/AGENTS.md` → section **i18n / L10n**.

## Dependency policy

**Default: write it yourself. Reach for a library only when the alternative would be non-trivial, error-prone, or reinvention of a standard.** Every dependency is a liability — bundle size, supply-chain risk, future upgrade work.

OK to depend on:

- Things that are genuinely hard to get right (HTTP clients, ASGI servers, SQL drivers, parsers, LLM SDKs, ORM, migrations, auth SDKs).
- The declared stack (FastAPI, React, Vite, Supabase clients, DeepSeek via OpenAI SDK, etc.).

Not OK:

- Helper libraries that wrap 5–20 lines of stdlib or platform APIs.
- Frameworks where a function would do.
- "Nicer API" layers on top of an already-present dependency.

Before adding a runtime dep, answer in the commit message:

1. What exactly does it do that we can't write in <30 lines of clear code?
2. How often does it get used?
3. What's its maintenance / transitive-dep footprint?

Per-stack specifics live in `backend/AGENTS.md` and `frontend/AGENTS.md`.

## Configuration

A single settings module is the source of truth for environment per service (`backend/app/config.py`, `frontend/src/lib/env.ts`). Do not call `os.getenv` / read `process.env` directly in app code. Do not call `load_dotenv` anywhere. If a third-party SDK reads env vars directly, mirror them in the settings module — don't sprinkle `setdefault` elsewhere.

Fail fast on startup if required config is missing. No silent fallbacks that hide real config errors.

**LLM prompts live in the database**, not in application code. Runtime prompt text comes from the active configuration (`prompts` map). See [backend/AGENTS.md](backend/AGENTS.md) → **Prompts (database, not code)**.

## No fallbacks

**Do not implement fallback paths** — not in config, not in LLM/model selection, not in external APIs, not in simulation engines. Fallbacks make behavior non-deterministic: the same input can produce different output depending on what failed silently upstream.

- One configured path per concern. If it fails, **fail loudly** with a clear error — do not try an alternate model, provider, heuristic, stub, or degraded mode unless the user explicitly asked for that alternate.
- Do not suggest "if X fails, try Y" in code, scripts, or docs for this repo unless the user requested Y.
- Tests may mock boundaries; production and benchmark code must not mask missing config or API errors with substitutes.

## CI

GitHub Actions ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs on every pull request, on every push to `main` (including merges), and on merge-queue groups. Jobs: backend `pytest`, research reuse contracts, SWE consumer contracts against the pinned [standalone repository](https://github.com/kajmund/swe), swe-gym, PostgreSQL schema, frontend oxlint + vitest, word-addin, and `make knowledge-validate`. SWE's package, contract-freeze and mutation gates run in that repository; Socialism CI rejects a local engine copy and tests its adapters against the pinned release tag. The required status check is named **CI**. Do not merge a PR while it is red or pending. Setup and the merge-gate ruleset: [docs/guides/ci.md](docs/guides/ci.md). Local: `make test` for the fast suites and `make test-swe` for the SWE consumer contracts.

## Project tracking (Trello)

When creating or updating tasks for this repo via Trello MCP, **always use this board** (do not invent another):

- **Name:** Socialism
- **URL:** https://trello.com/b/BT9e2tNf/socialism
- **Board ID:** `6a71aeccf10fb662906cfe94`
- **Short link:** `BT9e2tNf`

Set it as the active board (`set_active_board`) before list/card operations if the tool requires a default.

**Every new card must include a description** with:

1. **Vad** — en mening om vad det handlar om
2. **Att göra** — korta punkter om vad som behöver göras

Do not create title-only cards.

## Code style (universal)

- **Small, obvious functions.** A 15-line function with clear names beats a three-class abstraction.
- **No premature abstraction.** Three similar lines is better than a badly-named base class. Extract when there's a third caller, not a hypothetical one.
- **No error handling for cases that can't happen.** Trust internal callers and framework guarantees. Validate only at boundaries: HTTP input, external APIs, DB writes, untrusted parsing.
- **No backwards-compat shims** unless explicitly asked for.
- **No feature flags** added speculatively.
- **Comments:** explain *why* when non-obvious, never *what*. Remove stale TODOs.
- **Keep files focused.** Prefer small modules.
