# Durable background research execution

Attempt research is accepted on the HTTP request and executed by an in-process
worker that owns a database lease. `execute_attempt_research` remains the only
entry point; its wave loop runs on SWE through
`app/services/research/swe_bridge.py`. There is no fallback path.

**Last verified against `main`:** `3ce0de06` (2026-12-27) — lease defaults
60s / 0.5s poll / need timeout 900s; concurrency defaults
`RESEARCH_SOURCE_CONCURRENCY=1`, `RESEARCH_DOCUMENT_CONCURRENCY=1`,
`RESEARCH_WORKER_LOOP_ENABLED=true`. Need reclaim still
pending→running only on main ([#468](https://github.com/kajmund/socialism/pull/468)
is open **draft**).

## Claim / lease semantics

`execution_research_claims` is infrastructure, not a second business status.

| Field | Meaning |
| ----- | ------- |
| `attempt_id` | One row per Attempt. Unique. |
| `worker_id` / `lease_token` | Current owner. Empty when unclaimed. |
| `lease_expires_at` | Ownership ends at this timestamp. |
| `start_request` | Objective / plan / context from the start call. |
| `claimed_at` | When the current lease was taken. |

Attempt.status stays the domain truth: `created` → `researching` → `ready` or
`failed`. A claim never says "complete".

Compare-and-set claim:

```text
UPDATE execution_research_claims
SET worker_id, lease_token, lease_expires_at, claimed_at
WHERE attempt_id = ?
  AND (worker_id IS NULL OR lease_expires_at IS NULL OR lease_expires_at <= now)
```

Two workers cannot hold the same active lease. The owner heartbeats
(`research_claim_lease_seconds`, default 60s) by token. Release clears
ownership. A lost heartbeat does **not** mark research complete or failed.
If renew returns false after another worker reclaimed, the old worker
sets a lease-lost fence and cancels its executor so it cannot keep writing.

## Start / idempotency

`POST /execution/attempts/{id}/research`:

- `ready` → **200** with the persisted research read model. No new claim work.
- `created` or `researching` → persist set-once snapshots if supplied, upsert
  the single claim row, **202** with current Attempt state.
- `failed` / `running` / `completed` → **409**. Terminal failed is not re-run.

Repeated starts reuse the same claim. They do not create a second EvidenceSet,
runtime-need inventory, or need-execution rows.

The HTTP handler does not call `execute_attempt_research` and does not keep
the request `AsyncSession` for the worker.

## Worker

1. Open a **new** session from `research_session_factory()` (production:
   `SessionLocal` via the jobs factory; tests inject the in-memory factory).
2. CAS-claim the Attempt.
3. Build router / assessor / planners in that session.
4. Call `execute_attempt_research(..., session_factory=factory)` from
   `app/services/research_worker.py` (outside the LLM-free research package).
5. Heartbeat until the engine returns, then release the lease.

The wave loop itself runs in the SWE engine; the worker still owns the CAS
claim, heartbeat and release. There is no second in-process loop.

The reclaim loop only **schedules** tracked worker tasks. It does not
await a reclaimed job inline, so scanning other expired claims continues.
Shutdown stops accepting new work and cancels only the poll loop. In-flight
executors keep running; `CancelledError` does not fail-close recoverable
research. Errors while binding assessor / follow-up / completeness (before
`execute_attempt_research`) persist `failed` via `fail_incomplete_research`.

`execute_attempt_research` is the single execution implementation. Direct
calls remain the synchronous test seam.

## Database connections during model work

The initial planner, local assessor, completeness reviewer and follow-up
normalizer run after the current session commits its prepared input checkpoint.
Barrier quality scoring also commits derived evidence before calling the model.
Production sessions use `expire_on_commit=False`, so prepared inputs remain
available without another database read. Result persistence opens the next
transaction; model failures still follow the existing failure/recovery path.
Previously committed evidence is retained and does not imply a completed assessment.

The lagen.nu domain-result cache releases its transaction under the source
session lock, on both hits and misses, before document interpretation. Claims
and edges remain deferred until all documents have been interpreted.

Document retrieval also commits after preparing cached TextUnits, even when no
MCP fetch is needed, and after loading ingested TextUnits before passage routing.
Reindexing an unchanged document releases the TextUnit read transaction before
checking vectors or requesting embeddings. The connection-release regression
tests run four cached needs with one pool connection and probe a separate DB
client at external boundaries. Claim support inserts use the unique
`(claim_id, text_unit_id)` conflict target so concurrent rediscovery is idempotent.

These boundaries return connections to the pool while external work is pending,
leaving capacity for progress reads and lease heartbeats. Pool sizes and timeout
settings are unchanged.

## Recovery

A worker crash leaves Attempt `researching` and the lease to expire. The
reclaim loop (`research_worker_poll_seconds`) or the next start wakes a
worker. Resume:

- reuses `research_objective_snapshot` and `research_plan_snapshot`
- does **not** run the initial `ResearchPlanner` again
- reuses the attached EvidenceSet and existing runtime / need-execution rows
- continues the loop from persisted `research_wave` through the SWE bridge;
  the OverGraph run store is observability only, never the recovery mechanism

### Need-execution rows left `running` (main)

`pending_need_pairs` returns every non-terminal need row (`pending` and
`running`). After reclaim, SWE can map those rows again.

On **main**, `claim_need_execution_running` is only `pending → running`.
If the row is already `running`, the CAS does not claim it, but
`execute_one_need` still continues into provider work (it only returns early
for terminal statuses). Evidence item uniqueness (`delivery_key` / conflict
targets) still prevents duplicate *items*; it does **not** by itself stop a
second provider call while a prior in-process worker may still be alive after
a split-brain reclaim window.

Practical implication for operators/developers:

- After a reclaim, expect possible duplicate provider work until the old
  worker observes lease-lost and cancels.
- `CancelledError` on main does not reopen the need row to `pending`.

Tracked hardening (open **draft**, not on main):
[#468](https://github.com/kajmund/socialism/pull/468) (branch
`fix/research-need-reclaim-duplicate`). Verified symbol map on that tip:

| Symbol | File | Role after #468 |
| --- | --- | --- |
| `reopen_running_need_executions` | `services/execution/service.py` | Called in `run_research_claim` immediately after a successful attempt lease CAS: every `running` row for the attempt → `pending`, clears `started_at` |
| `reopen_need_execution_to_pending` | same | Single-row `running → pending` helper used on cancel paths |
| `claim_need_execution_running` | same | Returns `(row, claimed)`; CAS matches `pending` **or** stale `running` (`started_at` null / older than `research_claim_lease_seconds`) |
| `execute_one_need` | `services/research/execution.py` | Emits `need_running` only when `claimed`; returns early when `claimed` is false (no second provider call) |
| `_claim_executions` + cancel | `services/research_worker.py` | Starting a reclaimed attempt cancels any prior in-process executor for that attempt id before taking the new lease |

`CancelledError` and lease-lost fencing leave that work recoverable. Actual
engine or pre-loop setup failures still fail-closed (`created`/`researching`
→ `failed`, EvidenceSet failed, no freeze).

Startup no longer marks in-flight research failed.

## Out of scope

WebSocket progress (later spec), distributed schedulers, report jobs, and
explicit cancellation.

## Answer review scheduling

The common freeze/ready boundary records one final answer basis per question,
combining all sources and derived evidence. It only writes `awaiting_ttl` work;
research does not call Jev for TTL or wait for any review process. A separate
bounded classifier chooses `soon`, `later`, or `never`, and an indexed candidate
process promotes due schedules. No provider has TTL logic, and lagen.nu no longer
calls graph-impact revalidation after write-back. Freeze does not enqueue
Graph revalidation work.
See [answer-review-ttl.md](answer-review-ttl.md) for semantics, retries, and commands.

## Need deadlines

Each ResearchNeed runs under `research_need_timeout_seconds` (default 900).
When that deadline is missed the worker persists one `error` evidence item
(`metadata.reason=need_deadline_exceeded`) and completes the need — the same
path as a source-level provider exception: `evidence_error` then
`need_completed`. The Attempt barrier still fails the Attempt only when a
need execution is actually `failed` (orchestration or worker exceptions).
A timeout cannot leave the Attempt in `researching`, and it does not
fail-close the EvidenceSet. Assessment treats the need as insufficient
(no found evidence) so follow-up or completeness can retry. If persist
already committed before the deadline fires (for example during graph
upsert), the timeout handler writes nothing.

The research view loads the overview and progress events, then applies
websocket frames as they are committed. Each overview refresh also reads
progress events after the sequence already shown, so a missed frame still
updates questions, evidence and status. The overview includes runtime needs
that do not yet have a research question, together with evidence already
committed on their Attempt, while the Attempt is still researching.
