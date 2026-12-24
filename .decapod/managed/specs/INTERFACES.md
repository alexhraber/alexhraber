# Interfaces

## README → GitHub Pages Marker Contract
`alexhraber/alexhraber.github.io` parses `README.md` at Jekyll build time using deterministic Liquid `split` filters. Changing marker names or nested element structure requires updating `alexhraber.github.io/index.html` in lockstep.

| Marker | Expected Inner Structure | Consumer |
|---|---|---|
| `<!-- profile:name=... -->` | Single-line full name | Hero `<h1>`, header wordmark, `<title>`, OG metadata |
| `<!-- profile:roles=... -->` | Middle-dot (`·`) separated role list | Hero `.roles` subtitle, OG title |
| `<!-- profile:portrait -->...<!-- /profile:portrait -->` | ASCII portrait rows inside `<pre>` box frame | `_includes/profile-portrait.html` |
| `<!-- profile:summary -->...<!-- /profile:summary -->` | Positioning paragraph inside `<p>` | Hero `.hero-summary`, `<meta name="description">` |
| `<!-- profile:metrics -->...<!-- /profile:metrics -->` | `<li><strong>VALUE</strong> — <small>LABEL</small></li>` | `.metrics-bar` telemetry band |
| `<!-- profile:flagship -->...<!-- /profile:flagship -->` | `<li data-tag="..."><a href="..."><strong>Title</strong></a> <code>Tag</code><br><small>Desc</small></li>` | `#work` flagship cards (`Building Now`) |
| `<!-- profile:opensource -->...<!-- /profile:opensource -->` | Same card structure as `profile:flagship` | `#opensource` 2-column ecosystem grid |
| `<!-- profile:career -->...<!-- /profile:career -->` | `<li data-kind="role\|client"><strong>Org</strong> — <em>Role</em> <code>Period</code><br><small>Summary</small></li>` | `#career` timeline & inset client mandates grid |
| `<!-- profile:research -->...<!-- /profile:research -->` | `<li><a href="...">Title</a><br><small>Desc</small></li>` | `#research` editorial list |
| `<!-- profile:tools -->...<!-- /profile:tools -->` | Badge `<img ... alt="Tool Name" />` tags | `#toolkit` tool chips |
| `<!-- profile:domains -->...<!-- /profile:domains -->` | Middle-dot (`·`) separated domain names | `#toolkit` domain list |
| `<!-- profile:contact -->...<!-- /profile:contact -->` | `<a href="...">Label</a>` links (`data-profile-resume` marks hero résumé CTA; includes `x.com/alexhraber`, `sponsors/alexhraber`, `sponsors/DecapodLabs`, and Ko-fi) | Hero CTAs & `#contact` footer |

## Inbound Contracts
- **Human / agent authoring**: Edits to `README.md` and `assets/alex-raber-resume.pdf` land via governed Decapod workspaces and pull requests targeting `master`.
- **Workflow triggers**: `.github/workflows/sync-profile-readme.yml` triggers on `push` to `master` touching `README.md` or manual `workflow_dispatch`.

## Outbound Dependencies
| Dependency | Purpose | Fallback / Handling |
|---|---|---|
| `alexhraber/alexhraber.github.io` | Downstream GitHub Pages repository receiving synced `README.md` via `PAGES_README_DEPLOY_KEY` | Pull request review gate prevents broken syncs from auto-deploying |
| `img.shields.io` & `ko-fi.com` | External badge imagery on GitHub profile view | `alt` text preserves tool and link names on both GitHub and Jekyll |
| Public destination sites (`decapodlabs.ai`, `biblewithinreach.app`, `github.com`) | Linked products, ministry, open source, and research | Verified HTTP 200 before publishing |

## Data Ownership
- **`alexhraber/alexhraber` owns**: `README.md` prose, marker blocks, ASCII banner/portrait, and résumé source copy.
- **`alexhraber/alexhraber.github.io` owns**: Jekyll presentation template (`index.html`, `_includes/profile-portrait.html`) and stylesheet (`assets/profile/site.css`).
- **Consistency**: `sync-profile-readme.yml` enforces one-way propagation of `README.md` from `alexhraber` to `alexhraber.github.io`.

## Failure Semantics
| Failure Class | Detection | Recovery |
|---|---|---|
| Missing or malformed `profile:*` marker | Downstream Pages parse check or omitted section on preview | Restore marker tags matching table above and re-sync |
| Broken external link or accidental private repo URL | HTTP status check before commit | Replace with verified public URL or public release repository |
| Sync push conflict on `sync-profile-readme` | `--force-with-lease` fails in GitHub Actions | Re-run `workflow_dispatch` after inspecting downstream branch |

## Asset & Sync Interfaces
- `assets/alex-raber-resume.pdf` is duplicated in `alexhraber.github.io/assets/alex-raber-resume.pdf` so relative link `./assets/alex-raber-resume.pdf` resolves identically on GitHub and GitHub Pages.
- `.github/workflows/sync-profile-readme.yml` syncs only `README.md` via `PAGES_README_DEPLOY_KEY` to `refs/heads/sync-profile-readme` in `alexhraber/alexhraber.github.io`.

<!-- decapod:capability-overlay:public-api:start -->

Generated capability obligations: `public-api` is declared for this project. These are decisions and proof requirements, not claims of implemented behavior. Resolve each against project source and tests; record unsupported or non-applicable mechanisms explicitly.

## Public API Capability Overlay

### API Contract Requirements
- All public endpoints MUST define explicit request/response schemas
- Versioning strategy MUST be documented (URL path or header-based)
- All public endpoints MUST implement idempotency for mutating operations
- Rate limiting and pagination MUST be implemented for list endpoints

### Compatibility Guarantees
- Backward-compatible changes ONLY within a version
- Breaking changes require new version (v1, v2, etc.)
- Deprecation and removal policy MUST be selected for this project and proven against its consumers

### Security Requirements
- All public endpoints MUST implement authentication
- Abuse-control enforcement point MUST be a documented project decision
- Input validation MUST reject malformed requests with typed errors
<!-- decapod:capability-overlay:public-api:end -->

<!-- decapod:codebase-contract:start -->

## Codebase Contract Snapshot

- CLI/RPC/protocol surfaces (0): none detected
- Manifest authority path: `.decapod/managed/.manifest.json`
<!-- decapod:codebase-contract:end -->

<!-- decapod:codebase-attestation:start -->

## Codebase Attestation

- Repository signal fingerprint: `82499eace64d34561b1975c573b02323757e8ab21cebbf12699b20af2ee6ce32`
- Significant implementation surfaces: `.github/` (2 files), `README.md/` (1 files), `assets/` (2 files), `scripts/` (1 files)
- Refreshed from the current codebase by `decapod rpc --op specs.refresh`
<!-- decapod:codebase-attestation:end -->
