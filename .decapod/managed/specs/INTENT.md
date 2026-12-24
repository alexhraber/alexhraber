# Intent

## Product Outcome
`alexhraber` is Alex H. Raber's personal GitHub profile repository (`github.com/alexhraber`) and the canonical single-source-of-truth content feed for `https://alexhraber.github.io/`.

Visitors—engineers, founders, recruiters, open-source collaborators, and ministry readers—immediately see:
- **Flagship products & ministry (#6)**: **Decapod** (`github.com/DecapodLabs/decapod`), **Memoria** (`github.com/DecapodLabs/memoria`), **Darkmatter** (`github.com/DecapodLabs/darkmatter`), and **Bible Within Reach** (`biblewithinreach.app`).
- **Verified metrics & links (#6)**: Reconciled `15+ yrs` professional software engineering timeline, verified `400+ ★` combined GitHub traction (448 public non-fork stars as checked Dec 23, 2026: Decapod 249, Flowhawk 84, Memoria 72, Tensors to Consciousness 16, plus 27 across remaining public repos), removed unverified blanket download counts and unverified Flowhawk throughput claims, corrected both X links to `https://x.com/alexhraber`, and published personal sponsorship (`github.com/sponsors/alexhraber`), organization sponsorship (`github.com/sponsors/DecapodLabs`), and Ko-fi (`ko-fi.com/decapodlabs`) cleanly after the work.
- **Public-repo verifier currency**: `scripts/check_profile.py` enforces marker integrity, ASCII banner alignment, local asset presence, and private-repo exclusion (`alexhraber/bible-within-reach`, `DecapodLabs/propodus`, `DecapodLabs/clack`), permitting public open-source `DecapodLabs/darkmatter`.
- **Open-source ecosystem**: Amnion, Pincher, Dactyl, Flowhawk, Kait, Tensors to Consciousness, Builddeck, and Qwenputer for macOS.
- **Career track record**: Buildkite (Founding FDE), EverOps (Forward Deployed Staff Engineering Manager across Cloud/Security/CI/CD) with embedded enterprise mandates at Coinbase (Corporate Cloud Security Architect), Zendesk (DevOps Architect), Metromile (DevOps/CloudOps Engineer), and AutoGrid (DevOps/CloudOps Engineer), plus Sock Finance (Backend Architect), Fonality (DevOps Engineer), and U.S. Navy (IT Communications Watch Officer, USS Curtis Wilbur).
- **Research, toolkit, résumé PDF, and direct contact links**.

## What This Project Is
A curated Markdown/HTML profile repository (`README.md`) paired with static profile assets (`assets/alex-raber-resume.pdf`, `assets/badges/*.svg`, `assets/profile/*`) and an automated GitHub Actions sync workflow (`.github/workflows/sync-profile-readme.yml`) that opens reviewable sync pull requests against `alexhraber/alexhraber.github.io`.

## Scope
| Area | In Scope | Proof Surface |
|---|---|---|
| Profile content (`README.md`) | ASCII banner/portrait, summary, metrics, flagship products/ministry, open-source projects, career history, research, tools, domains, contact links | Visual review + ASCII width check + Pages parser verification |
| Marker contract | Stable HTML comment markers (`profile:name`, `profile:roles`, `profile:portrait`, `profile:summary`, `profile:metrics`, `profile:flagship`, `profile:opensource`, `profile:career`, `profile:research`, `profile:tools`, `profile:domains`, `profile:contact`) | [INTERFACES.md](./INTERFACES.md) + `alexhraber.github.io/index.html` parse verification |
| Automated sync | `.github/workflows/sync-profile-readme.yml` pushes `README.md` changes from `master` to `alexhraber/alexhraber.github.io` branch `sync-profile-readme` | GitHub Actions workflow |

## Non-Goals (Falsifiable)
| Non-goal | How to falsify |
|---|---|
| Linking or exposing private repositories | Any link in `README.md` targets a private GitHub repository or returns HTTP 404 for anonymous users |
| Duplicating profile content manually across repos | Editing prose independently in `alexhraber.github.io` instead of syncing from `README.md` |
| Unverified résumé claims | Any career role, date, or metric in `README.md` contradicts `assets/alex-raber-resume.pdf` or public repository facts |

## Constraints
- **GitHub Markdown compatibility**: Avoid inline `style="..."` attributes stripped by GitHub's sanitizer; rely on standard Markdown and clean semantic HTML.
- **Public-only linking**: Never link to private repositories (`darkmatter`, `bible-within-reach`, `propodus`, `clack`); link only to verified HTTP 200 public sites or public repositories.
- **Single-source marker integrity**: Keep all `<!-- profile:* -->` markers intact so `alexhraber/alexhraber.github.io` parses `README.md` cleanly at Jekyll build time.
- **Résumé fidelity**: Every career role, date, and impact metric must match `assets/alex-raber-resume.pdf` or verified public GitHub repository facts.

## Acceptance Criteria
- [x] `README.md` preserves the exact aligned ASCII banner and `<!-- profile:portrait -->` markers.
- [x] Flagship section spotlights Decapod, Darkmatter, and Bible Within Reach using verified public URLs.
- [x] Career section accurately reflects all requested roles grounded in `assets/alex-raber-resume.pdf`.
- [x] All HTML markers parse cleanly in `alexhraber.github.io/index.html`.
- [ ] `decapod validate` passes on the committed candidate.

<!-- decapod:declared-capabilities:start -->

## Declared Capability Surfaces

These declarations select authoring and proof obligations; they do not attest implemented runtime guarantees.

- `background-processing`
- `infrastructure-management`
- `public-api`

<!-- decapod:declared-capabilities:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- Tracked significant codebase files: 6 across `.github/` (2), `README.md/` (1), `assets/` (2), `scripts/` (1)
- Core modules: 0 | Workflows: 2 | Integration targets: 0
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `e5cb664354050602f1c0bdab9a7a969b8047b05bcf84f9a41b012b440962f5ce`
- Significant implementation surfaces: `.github/` (2 files), `README.md/` (1 files), `assets/` (2 files), `scripts/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
