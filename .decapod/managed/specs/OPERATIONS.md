# Operations

## Operational Readiness Checklist
- [x] Repository owner defined (`alexhraber`).
- [x] Static profile integrity verification enforced on every PR (`scripts/check_profile.py` via `.github/workflows/decapod-validate.yml`).
- [x] Downstream sync automation serialized with GitHub Actions concurrency lock (`.github/workflows/sync-profile-readme.yml`).
- [x] Decapod control-plane state migrated from legacy SQLite `decapod.db` to private Memoria Git sidecar (`alexhraber/alexhraber.decapod`) using `decapod 0.204.0`.
- [x] Rollback backup retained locally with verified SHA-256 parity (`.decapod/data/decapod.db.pre-v1-backup`).
- [x] Root checkout isolation maintained (`INV-ROOT-ISOLATION`: zero commits or dirty files on root `master`).

## Deployment Model
`alexhraber` is a static GitHub profile repository (`product_type = "documentation_or_site"`). There is no runtime application server, database daemon, or container workload in production:
- **Profile publication**: Merging a validated PR to `master` updates `https://github.com/alexhraber` immediately.
- **Downstream Pages sync**: `.github/workflows/sync-profile-readme.yml` triggers on pushes to `master` modifying `README.md` (or manual `workflow_dispatch`), pushes updated `README.md` to `alexhraber/alexhraber.github.io` branch `sync-profile-readme` with `--force-with-lease`, and relies on PR review/merge in `alexhraber.github.io` to publish GitHub Pages.
- **Decapod state plane**: Configured in `.decapod/config.toml` as `[repo].backend = "local"` with `[state] backend = "sidecar"`, `suffix = ".decapod"`, `remote_url = "https://github.com/alexhraber/alexhraber.decapod.git"`, and `private_only = true`.

## Decapod v0.204.0 Lift-and-Shift ETL Cutover Receipt (`#10`)
- **Tooling**: Host `decapod 0.204.0` (`/opt/homebrew/bin/decapod`).
- **Source SQLite DB**: `/Users/arx/src/alexhraber/.decapod/data/decapod.db` (`1,761,280` bytes; `sha256:08a505ddea13082fee8a76213c05ecbd4e17f530c4bc36f9ec7b332d79499e74`).
- **Pre-v1 Backup**: `/Users/arx/src/alexhraber/.decapod/data/decapod.db.pre-v1-backup` (`backup_sha256_intact: true`, identical SHA-256).
- **Parity & Reclamation**: `36` tables migrated and verified (`verified_ok: true`, `row_count_mismatches: []`, `sha256_mismatches: []`); `2,422` source rows -> `793` exported rows; `1,629` ephemeral broker-read rows reclaimed (`~695,146` bytes est.); `3` active tasks migrated, `3` completed tasks archived, `0` approvals, `0` knowledge entries, `0` Plane-4 witness rows migrated.
- **Live Sidecar Store**: Bare Git repo at `/Users/arx/src/alexhraber.decapod` (`154,439` bytes live disk footprint vs `1,761,280` bytes legacy SQLite), pushed via explicit `refs/decapod/*:refs/decapod/*` (`38` refs) to verified private remote `https://github.com/alexhraber/alexhraber.decapod` (`isPrivate: true`).
- **Zero-Recurrence Guarantee**: Post-cutover `decapod state status` reports `physical_state_backend = "sidecar"` and `legacy_sqlite_bytes = null`; `decapod.db` is never recreated during normal Decapod operations or `decapod validate`.

## Service Level Objectives
| SLI | SLO Target | Measurement Window | Owner |
|---|---|---|---|
| Profile README availability | Managed by GitHub (`github.com`) | 30d | `alexhraber` |
| Static profile check pass rate (`profile-static`) | 100% on `master` | Per PR | `alexhraber` |
| Downstream sync workflow success | 100% on `README.md` changes | Per merge | `alexhraber` |
| Sidecar state parity (`decapod state verify`) | 0 row / SHA-256 mismatches | Per cutover / audit | `alexhraber` |

## Monitoring & Health Checks
- **Static contract check**: `python3 scripts/check_profile.py` (enforced via `.github/workflows/decapod-validate.yml` and `[proof.commands]`).
- **Control-plane state check**: `decapod state status --format json` and `decapod state verify --format json` confirm sidecar health, remote CAS lease operation, and absence of legacy `decapod.db`.
- **Sidecar privacy check**: `gh repo view alexhraber/alexhraber.decapod --json isPrivate` must always return `true`.
- **Downstream sync health**: GitHub Actions run status on `.github/workflows/sync-profile-readme.yml` (serialized by `concurrency.group = sync-profile-readme`).

## Incident Response & Rollback Strategy
- **README or workflow regression**: Revert the offending merge commit on `master` via standard PR and re-trigger `.github/workflows/sync-profile-readme.yml` via `workflow_dispatch`.
- **Sidecar push/ref safety**: Always push `refs/decapod/*:refs/decapod/*` (never `--all`) to a newly provisioned sidecar remote before running any `decapod` command so `fetch_control_refs` (`git fetch --prune`) cannot prune local refs against an empty remote.
- **Emergency state rollback**: `.decapod/data/decapod.db.pre-v1-backup` preserves the exact pre-cutover SQLite database (`sha256:08a505ddea13082fee8a76213c05ecbd4e17f530c4bc36f9ec7b332d79499e74`) on the local host if rollback to SQLite were ever required.

## Capacity Planning & Logging
- **Capacity**: Static assets and Markdown prose stay well under GitHub repository limits; bare sidecar compresses migrated operational tables to `154,439` bytes (`~91.2%` smaller than the `1,761,280`-byte SQLite store).
- **Logging**: CI logs reside in GitHub Actions workflow runs; local Decapod state traces reside in `.decapod/data/state-traces.jsonl` (gitignored runtime ephemeral).

## Secrets Management
| Secret | Source | Rotation | Consumer |
|---|---|---|---|
| `PAGES_README_DEPLOY_KEY` | GitHub Actions repository secret | Manual rotation by `alexhraber` | `.github/workflows/sync-profile-readme.yml` |
| Sidecar SSH / GitHub auth | Host SSH key / `gh` CLI credentials | Host-managed | `alexhraber/alexhraber.decapod` (private) |

## Security Testing & Compliance
| Test Type | Cadence | Tooling |
|---|---|---|
| Public-link & private-repo guardrails | Each PR | `scripts/check_profile.py` |
| Governance, proof & spec validation | Each PR | `decapod validate` / `.github/workflows/decapod-validate.yml` |
| Sidecar repository privacy enforcement | Cutover & periodic audit | `gh repo view ... --json isPrivate` (`private_only = true`) |

## Pre-Promotion Security Checklist
- [x] `scripts/check_profile.py` confirms no private repository links leak into `README.md`.
- [x] `alexhraber/alexhraber.decapod` verified `isPrivate: true` and configured with `private_only = true`.
- [x] `decapod validate` passes on the exact candidate commit before PR creation.
- [x] No secrets committed to tracked repository files or living specs.

<!-- decapod:capability-overlay:background-processing:start -->

Generated capability obligations: `background-processing` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Background Processing Operations Overlay

### Queue Visibility
- Queue depth, processing rate, and latency MUST be monitored
- If a dead-letter queue exists, define visibility and alerting obligations for it
- Worker health and processing rate metrics required

### Shutdown Behavior
- Graceful shutdown: stop accepting new work, finish current job
- Drain behavior and timeout MUST be selected for the deployment
- Termination and requeue behavior MUST be selected and proven for the deployment

### Worker Health
- Worker liveness and readiness probes
- Queue depth alerts for backpressure detection
- Processing latency percentiles (p50, p95, p99)
<!-- decapod:capability-overlay:background-processing:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Operational/deployment/workflow surfaces (2): `.github/workflows/decapod-validate.yml`, `.github/workflows/sync-profile-readme.yml`
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `6e7e51201603eedb2107616fd2c3c3f0cdd6db1b3f28d39b32e685867de3372e`
- Significant implementation surfaces: `.github/` (2 files), `README.md/` (1 files), `assets/` (2 files), `scripts/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
