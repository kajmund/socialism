# swe-gym developer runbook

`crates/swe-gym/` is the **Sweycoin / budget gym**: a standalone Rust experiment
that consumes the pinned SWE engine. It is **not** production research code.
Nothing under `backend/app` may import it (enforced by governance in
[`crates/swe-gym/AGENTS.md`](../../crates/swe-gym/AGENTS.md)).

For the product consumer path (Python `swe` + `swe_native` in the backend), use
[swe-consumer.md](swe-consumer.md).

## Intent

| Owns | Location |
| --- | --- |
| Ledger, metered driver, budget arms, replay/fixtures | `crates/swe-gym/src/` |
| Frozen benches + redacted blindtest artifacts | `crates/swe-gym/benchmarks/` |
| Offline eval / blindtest drivers (Python + Rust bins) | `crates/swe-gym/tools/`, `examples/` |
| Experiment governance (honest measurement, cost caps) | `crates/swe-gym/AGENTS.md` |
| Engine pin (`swe-native`, `swe-budget`) | `crates/swe-gym/Cargo.toml` → same `kajmund/swe` tag as the backend |

## Pin (must match Socialism consumer)

On `main` the gym depends on git tag **`v0.1.0`** of
[`kajmund/swe`](https://github.com/kajmund/swe), identical to Makefile
`SWE_TAG` and `backend/pyproject.toml` `swe-engine`. Bumping one without the
others breaks CI (`swe-gym` + `swe-consumer` jobs).

## Local checks

Requires Rust **1.83** (crate `rust-version`) and network once to fetch the
pinned SWE crates.

```bash
cd crates/swe-gym
cargo fmt --check
cargo test --locked
```

CI runs the same pair in the `swe-gym` job (path-filtered; see [ci.md](ci.md)).
Do not present scripted/mocked scores as live model quality — every published
number must state data, model, seed, and cost (`AGENTS.md` non-negotiables).

Blind-test / GLiNER chain write-ups for humans live under
`docs/architecture/gliner2-*.md` (protocol + frozen results). Gym tools under
`tools/` are the executable drivers; prefer those docs over inventing a second
measurement narrative.

## Common pitfalls

| Symptom | Cause | Fix |
| --- | --- | --- |
| Gym build fails resolving `swe-native` | Offline / wrong tag / private clone needed | Ensure GitHub reachability; keep `Cargo.toml` tag = `v0.1.0` (or the current shared pin) |
| Temptation to `use` gym types from `backend/app` | Violates import direction | Keep adapters in Socialism; move generic engine needs to `kajmund/swe` |
| Editing only backend SWE pin | Pin skew with gym crates | Bump Makefile, `pyproject.toml`, and `crates/swe-gym/Cargo.toml` together |
| Treating gym CI green as research product readiness | Different surface | Product path is [swe-consumer.md](swe-consumer.md) + research bridge tests |

## Related

- SWE consumer (product): [swe-consumer.md](swe-consumer.md)
- CI layout: [ci.md](ci.md)
- Extraction archive (historical): [`docs/swe-standalone/`](../swe-standalone/README.md)
- GLiNER / blindtest architecture notes: `docs/architecture/gliner2-*.md`
