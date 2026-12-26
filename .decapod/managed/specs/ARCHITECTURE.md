# Architecture

## Direction
Single-source-of-truth Markdown/HTML profile repository (`README.md`) feeding both the GitHub profile overview (`github.com/alexhraber`) and the static GitHub Pages site (`https://alexhraber.github.io/`).

## What This Project Is
`alexhraber` is Alex H. Raber's personal GitHub profile repository and canonical content source. It publishes his byte-preserved ASCII banner/portrait and faith references, reconciled positioning summary (`15+ yrs` professional software engineering), verified impact metrics (`400+ ★` combined across Decapod, Flowhawk, Memoria & open-source repos plus substantiated career impact), flagship work (Decapod, Memoria, Darkmatter, Bible Within Reach), tightened open-source ecosystem, career history, selected research, toolkit, and accessible contact & sponsorship links (`alexhraber`, `DecapodLabs`, and Ko-fi).

Architectural principles:
- **Single source of truth**: Author profile content once in `README.md`; propagate downstream to GitHub Pages via automated PRs rather than manual duplication.
- **Zero runtime dependencies**: Plain Markdown, semantic HTML, local SVG badges, and static PDF résumé assets require no application server or JavaScript runtime.
- **Public-only boundaries**: Only verified public URLs and public repositories are referenced; private source repositories remain unlinked.

## Current Facts
- Runtime/languages: Markdown, semantic HTML, GitHub Actions YAML, Python (offline ASCII portrait tooling in `assets/profile/`).
- Detected surfaces: GitHub profile README, GitHub Actions sync workflow, static assets.
- Product type: `documentation_or_site`.

## Architecture Map
- `README.md`: Authoritative GitHub profile document and HTML-comment-marked content feed for `alexhraber.github.io`.
- `.github/workflows/sync-profile-readme.yml`: Automation that syncs `README.md` changes on `master` to `alexhraber/alexhraber.github.io` branch `sync-profile-readme`.
- `.github/workflows/decapod-validate.yml`: CI validation workflow.
- `assets/alex-raber-resume.pdf`: Published résumé PDF linked from both GitHub and GitHub Pages.
- `assets/badges/`: Local SVG badges (`aws.svg`, `jax.svg`) referenced by `README.md`.
- `assets/profile/`: Offline ASCII portrait scripts (`generate_ascii.py`, `generate_bust.py`) and source text (`portrait-ascii.txt`).

## Data Flows
- Author edits `README.md` in an isolated Decapod workspace, verifies ASCII banner alignment and downstream Jekyll parsing, validates, and merges to `master`.
- GitHub renders `README.md` directly on `https://github.com/alexhraber`.
- `.github/workflows/sync-profile-readme.yml` triggers on pushes to `master` touching `README.md`, checks out `alexhraber/alexhraber.github.io`, updates `README.md` on branch `sync-profile-readme`, and pushes with `--force-with-lease`.
- `alexhraber/alexhraber.github.io` opens a reviewable pull request; merging triggers GitHub Pages Jekyll rebuild.

## Strongest Existing Primitives
- HTML comment marker blocks in `README.md` (`profile:name`, `profile:roles`, `profile:portrait`, `profile:summary`, `profile:metrics`, `profile:flagship`, `profile:opensource`, `profile:career`, `profile:research`, `profile:tools`, `profile:domains`, `profile:contact`).
- One-way automated sync workflow (`.github/workflows/sync-profile-readme.yml`) with `--force-with-lease` protection.

## Store Boundaries
- **Plane 1 — Git repository (`master`)**: Sole authoritative store for `README.md`, static assets (`assets/alex-raber-resume.pdf`, `assets/badges/*.svg`), `.decapod/config.toml`, `.decapod/governance.json`, and signed living specs (`.decapod/managed/specs/*.md`).
- **Planes 2 & 3 — Private Memoria Git sidecar (`alexhraber/alexhraber.decapod`)**: Bare sibling Git repository (`[repo].backend = "local"`, `[state] backend = "sidecar"`, `suffix = ".decapod"`, `private_only = true`) holding orchestration tasks, leases (`refs/decapod/leases/*`), knowledge, and migrated SQLite export refs (`refs/decapod/migration/sqlite-export/*`). Operational state commits never pollute `alexhraber`.
- **Plane 4 — Host-local witness custody**: `.decapod/data/witnesses.db` retains host-local execution nonces/witnesses outside Git; legacy `.decapod/data/decapod.db` has been retired and replaced by `.decapod/data/decapod.db.pre-v1-backup` (verified SHA-256 intact).
- **Downstream projection**: `alexhraber/alexhraber.github.io` receives read-only mirrors of `README.md` via pull request.

## Happy Path Sequence
```text
Edit README.md -> verify ASCII & marker schema -> decapod validate -> merge to master -> sync-profile-readme.yml pushes PR branch to alexhraber.github.io
```

## Error Path
```mermaid
sequenceDiagram
  participant Author
  participant Workflow as sync-profile-readme.yml
  participant Pages as alexhraber.github.io
  Author->>Workflow: Push README.md to master
  Workflow->>Pages: Push with --force-with-lease
  Pages--xWorkflow: Non-fast-forward or lease mismatch
  Workflow-->>Author: Action failure; re-run workflow_dispatch after reconciling branch
```

## Delivery Plan (first 3 slices)
- Slice 1: Revamp `README.md` with Decapod/Darkmatter, Bible Within Reach, open-source ecosystem, and career history grounded in `assets/alex-raber-resume.pdf`.
- Slice 2: Update downstream `alexhraber.github.io` Jekyll template and CSS in lockstep to render all new marker sections.
- Slice 3: Sync and merge both repositories so `github.com/alexhraber` and `alexhraber.github.io` publish together.

## Topology
```mermaid
flowchart LR
  R["alexhraber/README.md (master)"] --> GH["github.com/alexhraber Profile"]
  R --> WF[".github/workflows/sync-profile-readme.yml"]
  WF --> PR["alexhraber.github.io (sync-profile-readme PR)"]
  PR --> Pages["https://alexhraber.github.io/ (Jekyll)"]
```

## Execution Path
- **Ingress**: Author edits `README.md` or updates `assets/alex-raber-resume.pdf` in an isolated Decapod workspace.
- **Verification**: Assert ASCII banner width alignment, HTTP 200 public URLs, and downstream Jekyll marker parsing, then pass `decapod validate`.
- **Sync emission**: Merging to `master` runs `.github/workflows/sync-profile-readme.yml`, pushing `README.md` to `alexhraber/alexhraber.github.io` branch `sync-profile-readme`.

## Concurrency and Runtime Model
- **Execution model**: Static repository assets rendered on demand by GitHub (`github.com/alexhraber`) and synced asynchronously via GitHub Actions.
- **Isolation boundaries**: `sync-profile-readme.yml` uses `concurrency: { group: sync-profile-readme, cancel-in-progress: false }` and `--force-with-lease` to serialize updates safely.

## Data and Contracts
- **Inbound contracts**: Manual/agent commits to `README.md` and `assets/` governed by Decapod worktrees.
- **Outbound contracts**: HTML comment markers consumed by `alexhraber/alexhraber.github.io/index.html` (documented in [INTERFACES.md](./INTERFACES.md)).
- **Data ownership**: `alexhraber` owns profile prose and marker blocks; `alexhraber.github.io` owns presentation templates and CSS.

## ADR Register
| ADR | Title | Status | Rationale | Date |
|---|---|---|---|---|
| ADR-001 | README as single source of truth for GitHub profile and GitHub Pages | Accepted | Avoids prose drift between `github.com/alexhraber` and `alexhraber.github.io` | 2026-11-20 |
| ADR-002 | Expand marker contract for flagship products, ministry, open source, and career | Accepted | Showcases Decapod, Memoria, Darkmatter, Bible Within Reach, and full résumé career on both surfaces | 2026-12-08 |
| ADR-003 | Allow public open-source `DecapodLabs/darkmatter` in `scripts/check_profile.py` and bind `decapod-validate.yml` coverage | Accepted | `DecapodLabs/darkmatter` is public open source (`private=false`), so `scripts/check_profile.py` removes the obsolete Darkmatter private-slug blocklist entries while preserving private-repo guards (`bible-within-reach`, `propodus`, `clack`) ahead of `#6` | 2026-12-23 |
| ADR-004 | Cut over Decapod control-plane state from legacy SQLite `decapod.db` to private Memoria Git sidecar (`alexhraber/alexhraber.decapod`) | Accepted | Executed `decapod 0.204.0` lift-and-shift ETL migration (`Closes #10`): migrated 36 tables (2,422 source rows -> 793 exported rows; 1,629 ephemeral broker-read rows / ~695,146 bytes reclaimed; 3 active + 3 archived tasks) from `1,761,280`-byte `decapod.db` (`sha256:08a505ddea13082fee8a76213c05ecbd4e17f530c4bc36f9ec7b332d79499e74`) into bare sidecar (`154,439` bytes live, 38 `refs/decapod/*` refs pushed to private `alexhraber/alexhraber.decapod`), verified with zero row/SHA-256 mismatches and intact pre-v1 backup | 2026-12-26 |

## Deployment Topology
- **Primary surface**: GitHub profile README served directly from `master` on `github.com/alexhraber`.
- **Downstream surface**: Reviewable PR into `alexhraber/alexhraber.github.io` `master` deploying static GitHub Pages.
- **Rollback strategy**: Standard Git revert on `master`; re-running the sync workflow restores the previous `README.md` downstream.

## Risks and Mitigations
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Marker syntax drift breaks `alexhraber.github.io` Liquid parser | Medium | High | Document marker schema in [INTERFACES.md](./INTERFACES.md) and verify downstream parse before merge |
| Accidental link to a private repository | Low | Medium | Verify HTTP 200 public accessibility for every external link |
| ASCII portrait box misalignment | Low | Low | Assert uniform line width across `<pre>` lines before committing |
| Résumé drift between PDF and career summary | Medium | Medium | Source every role, period, and metric directly from `assets/alex-raber-resume.pdf` |

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Core modules (0): none detected
- Plugin/extension modules (0): none detected
- Build manifests (0): none detected
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `6e7e51201603eedb2107616fd2c3c3f0cdd6db1b3f28d39b32e685867de3372e`
- Significant implementation surfaces: `.github/` (2 files), `README.md/` (1 files), `assets/` (2 files), `scripts/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
