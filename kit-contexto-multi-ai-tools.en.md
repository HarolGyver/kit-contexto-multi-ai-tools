# 🇺🇸 **English** | 🇧🇷 [Português (BR)](./kit-contexto-multi-ai-tools.md)

## Adaptive Multi-AI Context Meta-Kit (Full-Stack & DevSecOps)

Master blueprint and complete case study for bootstrapping, enriching, and operating software and cloud infrastructure repositories across **Google Antigravity**, **Claude Code**, **OpenAI Codex**, and **OpenCode** (with extended compatibility for Gemini CLI, Qwen Code, and Kimi CLI) on the same local machine—**with zero symlinks**, **zero context bloat**, and **zero Git history pollution**.

> **How to use this document:** Point your active AI coding agent to this file when starting or onboarding a repository using the **Smart Bootstrap Prompt (Section 5.1)**. The agent reads these rules, merges only the overlays matching your stack (Java, Node.js, Next.js/Vercel, and/or Cloud DevSecOps), and generates every target file already tailored and line-calibrated.

---

## 1. Context Engineering Foundations & Multi-AI Matrix (Zero Symlinks)

### 1.1 Why traditional static context templates break down in production

Empirical research and official 2025–2026 specifications across leading AI coding agents converge on four core engineering findings:

1. **The Context Bloat Paradox (ETH Zurich, 2026 — `arXiv:2602.11988`):** The study *"Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"* demonstrated that sprawling or auto-generated repository context files **inflate token consumption by over 20%** while **reducing task success rates**. Restating facts the agent easily discovers by inspecting the repository (`src/`, `tests/`, standard `package.json` or `pom.xml` scripts) triggers attention dilution and *over-obedience*.
2. **The Bonsai Rule (Capture Only What Is Non-Obvious):** A high-signal `AGENTS.md` stays strictly **≤ 75 lines** (< 4 KB), with no artificial minimum — simple projects may need only 20–35 lines. It records exclusively **domain invariants**, **architectural boundaries**, **DevSecOps guardrails**, **non-obvious wrapper/flag commands**, and **conditional context pointers**.
3. **Progressive Disclosure & Context Pointers:** Deep architectural topologies, Architecture Decision Records (ADRs), and domain glossaries do not belong in every turn's system prompt. They live under `docs/` and are loaded by the agent **only when an explicit pointer trigger fires**.
4. **Positive Framing & Risk-Tiered Autonomy:** Long lists of vague prohibitions prime the forbidden behavior inside the model's attention window, while blanket human-confirmation freezes (*"summarize in 3 lines and wait for confirmation before editing"*) paralyze subagents and autonomous runs. Target behaviors are phrased positively, reserving mandatory human checkpoints strictly for high-risk or destructive operations.

### 1.2 Official Native Loading Matrix (Verified in 2026)

| AI Tool | Reads `AGENTS.md` natively? | Behavior alongside `CLAUDE.md` / `GEMINI.md` | Technical Limits & `.context/` Access |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | **Yes** (hierarchical up to `.git` root) | Loads `AGENTS.md` and `GEMINI.md` cumulatively. `@AGENTS.md` acts as a canonical path reference **without double-inlining** (only `@[label](path)` inlines content). | **24 KB** per-file cap and **20,000-token** aggregate rules budget. `read_file` reads `.context/STATE.md` even when listed in `.gitignore`. |
| **Claude Code** | **Yes**, when **no** `CLAUDE.md` exists | If `CLAUDE.md` exists, reads `CLAUDE.md` only—unless `CLAUDE.md` contains `@AGENTS.md` (deterministic load-time inlining, up to 4 hops). | **Ignores** `.agents/` folder. `respectGitignore: true` only filters the interactive `@` picker; explicit `Read` calls access `.context/STATE.md` directly. |
| **OpenAI Codex** | **Yes** (concatenates `.git` root down to CWD) | Ignores `CLAUDE.md` by default when `AGENTS.md` is present (`project_doc_fallback_filenames = []`). | Cumulative `project_doc_max_bytes` budget of **32 KiB** (raw byte truncation). Full local disk access to `.context/`. |
| **OpenCode** | **Yes** (`discoverUp` to project root) | `AGENTS.md` strictly wins over `CLAUDE.md` in the same directory (`readFirst(["AGENTS.md", "CLAUDE.md"])`), never duplicating. | Supports optional `instructions` array in `opencode.jsonc`. Explicit `read` tool reads `.context/STATE.md` cleanly. |
| **Gemini CLI** *(optional)* | Via `.gemini/settings.json` (`context.fileName`) | Defaults to `GEMINI.md`; supports `@./AGENTS.md` for deterministic load-time inlining without symlinks. | Interactive `@file` skips `.gitignore` paths; read `.context/STATE.md` via direct file/shell tools. |
| **Qwen Code / Kimi CLI** *(optional)* | **Yes** (current releases / `${KIMI_AGENTS_MD}`) | Legacy Qwen releases support standalone `@AGENTS.md` inside `QWEN.md`. | Static injection during session initialization. |

### 1.3 Clean-Root Default vs. Native `@AGENTS.md` Bridge (Zero Symlinks)

- **Recommended Default (Ultra-Clean Root):** Keep **only `AGENTS.md`** at the repository root. **Antigravity, Claude Code, OpenAI Codex, OpenCode, Qwen Code, and Kimi CLI** ingest `AGENTS.md` automatically with zero extra files and zero broken symlinks across Windows, macOS, and Linux.
- **Extended Compatibility Bridge (Zero Symlinks, Zero Prose):** Never write prose wrapper files saying *"Please read and follow AGENTS.md"* (which wastes an extra `Read` tool call every session and relies on model compliance). When supporting **Gemini CLI** or a **Claude Code** setup with tool-specific overrides:
  - Option for Gemini CLI with zero extra root files (`.gemini/settings.json`):

    ```json
    {
      "context": {
        "fileName": ["AGENTS.md", "GEMINI.md"]
      }
    }
    ```

  - Or a 1-line native load-time import inside `CLAUDE.md` or `GEMINI.md`:

    ```markdown
    @AGENTS.md
    ```

---

## 2. Dual-Memory Architecture of an Instantiated Project

When switching between AI agents on the **same local machine and workspace directory**, the local filesystem already shares state across tools in real time. Separating durable engineering knowledge from transient session state eliminates `wip:` commit noise:

```text
your-project/
├── AGENTS.md                 # [GIT] Bonsai Core (≤ 75 lines, < 4 KB) tailored to the project's exact stack
├── .gitignore                # [GIT] Blocks secrets (.env*), keys, CLAUDE.local.md, and *.tfstate* (keeps .context/)
├── .github/                  # [GIT] PR template + minimal CI workflow running the stack's Quality Gate
├── LICENSE / SECURITY.md     # [GIT] Standard governance for public repos (+ CONTRIBUTING.md, CHANGELOG.md)
├── docs/                     # [GIT] STRUCTURAL Memory — evolves with the codebase and merges via PR to main
│   ├── ARCHITECTURE.md       # Module boundaries, external integrations, required env vars, SLOs/FinOps
│   ├── DECISIONS.md          # Lean append-only ADRs + Known Landmines (Gotchas)
│   └── GLOSSARY.md           # Canonical domain vocabulary (created lazily, implementation-free)
└── .context/                 # [GIT] OPERATIONAL Memory — updated after every request and pushed to GitHub
    ├── STATE.md              # Exact snapshot of the active session (< 60 lines, updated per request)
    └── PLAN.md               # Tactical checklist for the current branch/deliverable
```

### Context Budgets & Structural Golden Rules

1. **`AGENTS.md` (≤ 75 lines, < 4 KB):** Injected on every turn. Zero obvious directory maps, zero academic citations, and zero rules for unused technologies.
2. **`docs/` (Git-Tracked):** Delivered via Pull Requests to enrich `main` permanently. Read **on demand** when triggered by `AGENTS.md` context pointers.
3. **`.context/` (Git-Tracked):** Updated **after every completed request** and pushed to GitHub alongside your code. Any machine or agent that clones/pulls immediately has the latest `STATE.md` and `PLAN.md`. **DevSecOps Rule:** never store secrets, tokens, personal data, or sensitive absolute local paths inside `.context/`.
4. **Monorepo Note:** If a simple repository grows into a monorepo (`apps/web`, `services/api`), keep repo-wide guardrails in the root `AGENTS.md` and add a lean (< 40 lines) package-level `AGENTS.md` only where build/test commands diverge.

---

## 3. Universal Base Templates (Bonsai Core)

### 3.1 Base `AGENTS.md` Template (Repository Root)

```markdown
# AGENTS.md

## Project Context
[1–2 crisp lines: business problem solved, target consumers, and primary technology stack.]

## Non-Negotiable Invariants
- Surgical scope: ship the smallest verifiable change that satisfies the requirement while preserving existing contracts.
- [Insert 3 to 5 high-leverage domain and Stack Overlay invariants selected from Section 4.]
- DevSecOps secret hygiene: never expose secrets, tokens, PII, private keys, or `.env` values in code, logs, tests, container layers, or commits.

## Architectural Boundaries
- [Insert 2 to 4 dependency rules across layers/modules and protected paths — e.g., domain isolated from infrastructure, merged migrations immutable.]

## Risk-Tiered Autonomy
- **Execute directly (verifying via Quality Gate):** scoped feature work, bug fixes, local refactoring, automated tests, and documentation updates.
- **Align with human first:** destructive database migrations, breaking public API contract changes, authn/authz/IAM modifications, new external dependencies, or live cloud/production changes.

## Quality Gate & Exact Commands
Run and confirm clean output before opening any Pull Request:
- Setup / Dependencies: `[exact strict-lockfile command]`
- Lint & Typecheck / Static analysis: `[exact command with flags]`
- Automated tests: `[exact unit + integration command]`
- DevSecOps & Production Build: `[exact security scan + build command]`

## Progressive Disclosure (Reading Triggers)
- **Starting or resuming an active session:** read `.context/STATE.md` and `.context/PLAN.md` (if present on disk) and check `git status -sb`.
- **Adding modules, crossing layer boundaries, or wiring external services:** read `docs/ARCHITECTURE.md`.
- **Facing non-obvious architectural choices or surprising behavior:** check `docs/DECISIONS.md` (inspect *Known Landmines*).
- **Naming domain entities, events, database tables, or endpoints:** enforce canonical terms from `docs/GLOSSARY.md`.
- **After completing every user request or switching AI tools:** overwrite `.context/STATE.md` (< 60 lines, zero secrets/local paths) and update `.context/PLAN.md` so they ship on `git push`.
```

### 3.2 Base `docs/ARCHITECTURE.md` Template

```markdown
# System Architecture

## Overview & Primary Data Flow
[One concise paragraph tracing ingress, domain processing, persistence, and egress.]

## Module Boundaries & Dependency Matrix
| Layer / Module | Single Responsibility | Allowed Imports | Forbidden Imports |
| :--- | :--- | :--- | :--- |
| `[e.g., domain/]` | Pure business entities and invariants | Standard library | `infra/`, `api/`, external frameworks |
| `[e.g., app/]` | Use cases and transactional orchestration | `domain/` | Raw HTTP/CLI transport adapters |
| `[e.g., infra/]` | Database, messaging, external SDKs, cloud | `domain/`, `app/` | — |

## External Integrations & Required Env Vars (Names Only)
- `[External Service]` — Purpose, authentication method (e.g., OIDC / JWT), timeout/retry policy, and required env var names (`SERVICE_URL`, `SERVICE_AUDIENCE`).

## Operational, DevSecOps & FinOps Constraints
- [Latency SLOs, serverless memory/connection limits, multi-tenant isolation rules, KMS encryption requirements, and AWS cost guardrails.]
```

### 3.3 Base `docs/DECISIONS.md` Template (Lean ADRs + Landmines)

> **Triple recording bar:** Record an ADR **only** when all three hold: **(1) costly to reverse**, **(2) surprising without context**, and **(3) chosen over real alternatives**. Append-only history: mark superseded entries as `Superseded by ADR-XXX`.

```markdown
# Architectural Decisions & Known Landmines

## Known Landmines (Gotchas)
- **[Component / Integration]:** [Non-obvious runtime or test pitfall and exact safe workaround.]

---

## ADR-001 — YYYY-MM-DD — [Short decision title]
- **Status:** Active
- **Context:** [Technical, security, or business constraint in 1–2 sentences.]
- **Decision:** [Chosen approach.]
- **Rejected alternative:** [Option evaluated and objective reason it lost.]
- **Consequence:** [Benefit gained and cost/trade-off accepted.]
```

### 3.4 Base `docs/GLOSSARY.md` Template (Created Lazily)

> Contains **pure business/domain concepts only** (zero SQL table names, framework classes, or infrastructure details). Prevents competing synonyms across AI sessions.

```markdown
# Domain Glossary (Ubiquitous Language)

| Canonical Term | Strict Business Definition | Synonyms Forbidden in Code |
| :--- | :--- | :--- |
| `[e.g., Organization]` | Contracting B2B legal entity and root data-isolation boundary. | `Account`, `Company`, `Client` |
```

### 3.5 Operational `.context/STATE.md` and `.context/PLAN.md` Templates (Git-Tracked)

**`.context/STATE.md` (Update after every completed request — keep under 60 lines with zero secrets/local paths):**

```markdown
# Session Operational State

Updated at: YYYY-MM-DD HH:MM
Previous AI tool: [Antigravity | Claude Code | Codex | OpenCode]
Active branch: `feat/deliverable-slug`
Base / Latest commit: `hash — commit message`

## Current Deliverable Goal
[One clear, verifiable sentence.]

## Verified State Right Now
- Completed: [files/behaviors already passing tests]
- In progress: [exact file:line or module currently touched]

## Open Blockers or Failing Tests
- Command run: `[exact reproduction command]`
- Literal error: `[concise exact error output]`
- Working hypothesis: [likely root cause identified]

## Exact Next Step
1. [Immediate surgical edit or action]
2. [Exact command to prove the fix]

## Out of Scope This Session
- [Items intentionally deferred to prevent scope creep]
```

**`.context/PLAN.md`:**

```markdown
# Tactical Branch Plan

## In Progress
- [ ] [Current atomic task + verification criterion]

## Next Up
- [ ] [Subsequent implementation or edge-case test]
- [ ] [Run full Quality Gate + DevSecOps checks prior to PR]

## Completed
- [x] [Finished task backed by passing test]
```

### 3.6 Mandatory `.gitignore` Block (DevSecOps Hygiene)

```gitignore
# Local-only AI preferences (`.context/` is tracked in Git for cross-machine sync)
CLAUDE.local.md

# Secrets, keys, and local environment configs
.env
.env.*
!.env.example
*.pem
*.key
*.p12
*.pfx
*credentials*.json

# Terraform / Cloud state, generated imports & variables
.terraform/
*.tfstate
*.tfstate.*
crash.log
imports.tf
!imports.tf.example
*.tfvars
!*.tfvars.example
```

---

## 4. Composable Stack Overlays Catalog

During bootstrap, the active AI selects only the overlay(s) matching the repository's real stack and merges them into `AGENTS.md` and `docs/ARCHITECTURE.md`.

### 4.1 Java Backend Overlay (Spring Boot / Quarkus)

- **Invariants for `AGENTS.md`:**
  - Invoke only the committed build wrapper (`./mvnw` or `./gradlew`) targeting Java 21/25 LTS; never rely on unpinned global binaries.
  - Decouple JPA persistence entities from external contracts using immutable `record` Request/Response DTOs validated with Bean Validation (`@Valid`).
  - Represent monetary quantities exclusively with `BigDecimal` and explicit `RoundingMode` (never `double`/`float`).
  - Manage database schemas strictly through versioned migrations (Flyway or Liquibase) with `spring.jpa.hibernate.ddl-auto=validate`, treating merged migrations as immutable.
  - Declare `@Transactional` boundaries at the application/service layer (`readOnly = true` for queries) and keep `open-in-view: false`.
- **Boundaries & Security:** REST controllers handle HTTP transport and authorization (`@PreAuthorize` / OIDC JWT filters) only; business logic stays framework-agnostic inside domain/service packages.
- **Suggested Quality Gate:** `./mvnw spotless:check test verify` (or `./gradlew check`), running JUnit 5 unit tests plus real Testcontainers integration suites.

### 4.2 Node.js Backend & APIs Overlay (TypeScript / NestJS / Fastify)

- **Invariants for `AGENTS.md`:**
  - Target Node.js 22/24 LTS with TypeScript `strict: true` (`noImplicitAny`, `strictNullChecks`); model boundaries explicitly without `any` or unsafe `as unknown as T` casts.
  - Validate and sanitize 100% of HTTP payloads, query params, queue messages, and startup environment variables via deterministic schemas (Zod, TypeBox, or `class-validator` with `whitelist: true` and `forbidNonWhitelisted: true`).
  - Enforce explicit `AbortSignal` / `timeout` budgets and bounded retry/backoff on every outbound HTTP or third-party SDK call.
  - Access databases exclusively via parameterized queries and versioned ORM migrations (Prisma / Drizzle / TypeORM); install dependencies with locked manifests (`npm ci` or `pnpm install --frozen-lockfile`).
- **Boundaries & Security:** Domain modules never import HTTP transport objects (`req`/`res`), raw DB drivers, or unvalidated `process.env`. Return standardized error payloads (RFC 9457 Problem Details) without leaking internal stack traces.
- **Suggested Quality Gate:** `pnpm lint && pnpm typecheck && pnpm test && pnpm build` (with `typecheck` running `tsc --noEmit`).

### 4.3 Next.js, Frontend & Serverless Overlay (Vercel)

- **Invariants for `AGENTS.md`:**
  - Default to React Server Components in the App Router; push `'use client'` down to interactive leaf components to minimize client JavaScript bundles.
  - Treat `NEXT_PUBLIC_*` variables as public browser assets: keep all secrets, internal API keys, and database credentials strictly server-side (guarded by `server-only`).
  - Treat every Server Action and Route Handler as a public, untrusted HTTP endpoint: verify session authentication/authorization and validate inputs with Zod inside the handler before mutating state.
  - Eliminate network waterfalls by launching independent fetches concurrently (`Promise.all`) and use serverless-safe connection pooling for relational databases.
  - Enforce semantic HTML, full keyboard navigation, accessible contrast, and Core Web Vitals stability (LCP, INP, CLS).
- **Boundaries & Security:** UI components never query databases directly; mutations invalidate caches explicitly (`revalidatePath`/`revalidateTag`) and enforce CSP/CSRF protections.
- **Suggested Quality Gate:** `pnpm lint && pnpm tsc --noEmit && pnpm test && pnpm build`.
- **Merging with framework-generated `AGENTS.md`:** if a CLI (e.g., `create-next-app`) already created an `AGENTS.md` with a managed block (such as `<!-- BEGIN:nextjs-agent-rules -->`), **keep that block intact** and merge only what the framework does not know (domain invariants, DevSecOps, autonomy, and `docs/` + `.context/` pointers). If the CLI also generated `CLAUDE.md`/`GEMINI.md`, reduce it to `@AGENTS.md` so it never shadows `AGENTS.md`.

### 4.4 DevSecOps, Containers, Kubernetes, Terraform & AWS Overlay

- **Invariants for `AGENTS.md`:**
  - **Containers (Docker):** Start every `Dockerfile` with `# syntax=docker/dockerfile:1`, use multi-stage builds with pinned slim/distroless base images, BuildKit cache mounts, a strict `.dockerignore` (excluding `.git`, `.env*`, `.context/`, `*.pem`, `*tfstate*`), non-root `USER`, and `HEALTHCHECK`.
  - **Kubernetes:** Define explicit `resources.requests` and `resources.limits`, `readinessProbe`/`livenessProbe`, hardened `securityContext` (`runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `capabilities.drop: ["ALL"]`), workload-scoped RBAC, and zero plaintext Secrets in Git.
  - **Terraform & AWS:** Store state in encrypted S3 with native locking (`use_lockfile = true`), pin Terraform and provider versions (`versions.tf` + `.terraform.lock.hcl`), enforce least-privilege IAM without broad `*` wildcards, authenticate CI pipelines via **AWS OIDC** (zero static `AWS_ACCESS_KEY_ID` secrets), apply mandatory FinOps governance tags (`Environment`, `Service`, `ManagedBy`), and keep generated `imports.tf` / real `*.tfvars` out of Git (in public repos, commit only sanitized `*.example` files with zero real IDs or private repo names).
  - **CI/CD (GitHub Actions DevSecOps):** Pin every third-party action to a **full 40-character commit SHA** with a version comment (`@<sha> # vX.Y.Z`), declare minimal job-scoped `permissions:` (`contents: read` default), and pass untrusted event fields through quoted `env:` variables.
- **Verified Reference Pattern (Terraform S3 Native Lock + Hardened GitHub Actions DevSecOps):**

```hcl
terraform {
  required_version = "~> 1.17"
  backend "s3" {
    bucket       = "org-tfstate-prod-account"
    key          = "service/terraform.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true
  }
}
```

```yaml
permissions:
  contents: read

jobs:
  devsecops-verify:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
      - uses: aws-actions/configure-aws-credentials@789683517d297d8e6dae7a179e3ab5483a61a739 # v6.3.3
        with:
          role-to-assume: arn:aws:iam::123456789012:role/github-ci-oidc-role
          aws-region: us-east-1
      - uses: aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25 # v0.36.0
        with:
          scan-type: config
          severity: CRITICAL,HIGH
          exit-code: "1"
```

- **Suggested Quality Gate:** `gitleaks git --pre-commit --staged && hadolint Dockerfile && terraform fmt -check -recursive && terraform validate && tflint --recursive && trivy config --severity HIGH,CRITICAL .`

### 4.5 Hybrid Composition Rule (App + DevSecOps)

When a repository houses both application code and cloud infrastructure (e.g., **Java API + Docker + Terraform AWS**, or **Next.js + Docker + GitHub Actions**):

1. **Lean Fusion in `AGENTS.md`:** Merge only the **3 to 4 highest-impact application invariants** + the **3 to 4 DevSecOps invariants for artifacts physically present in the repo** (e.g., omit Kubernetes rules when deploying to AWS ECS Fargate or Vercel serverless).
2. **Hard 75-Line Ceiling:** If the combined rules exceed 75 lines, push detailed module matrices, VPC/IAM topologies, and caching charts down into `docs/ARCHITECTURE.md`, keeping `AGENTS.md` focused strictly on behavioral invariants and the unified *Quality Gate*.

---

## 5. Fluid Operational Protocols (Ready-to-Use Prompts)

### 5.1 Smart Bootstrap Prompt (New Project or Existing Repo Onboarding)

Copy and run inside your currently active AI coding tool (Antigravity, Claude Code, Codex, or OpenCode):

```text
Read the Meta-Kit at /path/to/kit-contexto-multi-ai-tools/kit-contexto-multi-ai-tools.en.md and bootstrap the context engineering files for this repository using the following specification:
- System goal: [describe in 1-2 sentences]
- Stack and infrastructure: [e.g., Java 21 Spring Boot + PostgreSQL + Docker + Terraform AWS]

Mandatory generation rules:
1. Verify current stable releases for runtimes, base images, and GitHub Actions against authoritative live sources first (Freshness Gate).
2. Create only `AGENTS.md` at the repository root (zero symlinks) — if a framework CLI already generated `AGENTS.md`, **preserve the framework's managed block and merge** without duplicating rules (and reduce any sibling `CLAUDE.md`/`GEMINI.md` to `@AGENTS.md`). Merge strictly the Stack Overlays matching our real stack and keep the output **≤ 75 lines** (< 4 KB) with no artificial minimum, zero academic citations, and zero unfilled placeholders.
3. Create `docs/ARCHITECTURE.md` tailored to our system boundaries, `docs/DECISIONS.md` only if a real architectural trade-off already exists, and `docs/GLOSSARY.md` if core domain terms are established.
4. Configure `.gitignore` with DevSecOps hygiene (keeping `.context/` **Git-tracked** for pushes, and ignoring `.env*`, `CLAUDE.local.md`, private keys, and `*.tfstate*`) and initialize `.context/STATE.md` (< 60 lines, zero secrets) and `.context/PLAN.md` for our initial deliverable.
5. For public repositories, also bootstrap standard governance (`LICENSE` MIT, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `.github/pull_request_template.md`) and a minimal `.github/workflows/ci.yml` running the stack's real Quality Gate with `permissions: contents: read` and live-verified 40-char SHA-pinned GitHub Actions.
```

### 5.2 Continuous Update & Tool Switch Protocol (Git-Tracked)

**Default rule (after every completed request):**

```text
After finishing this request, overwrite `.context/STATE.md` (< 60 lines) with the current goal, verified working state, literal error output (if any, plus exact reproduction command), and exact next action; update `.context/PLAN.md` marking verified items done; and append to `docs/DECISIONS.md` only if we made an irreversible architectural decision. Never write secrets, tokens, or personal local paths into `.context/`. Include `.context/` in the commit and push to GitHub.
```

**Upon opening AI Tool B in the same local folder:**

```text
Resume work by reading `.context/STATE.md`, `.context/PLAN.md`, and `git status -sb`.
Execute the exact next step recorded in `.context/STATE.md` directly—only pause to ask me if actual workspace files contradict `STATE.md` or if the step crosses a high-risk boundary in `AGENTS.md`.
```

### 5.3 Clean GitHub Delivery Flow (Branch → Quality Gate → PR → Squash & Merge)

1. Always work on a dedicated Conventional Commits branch (`feat/`, `fix/`, `refactor/`, `chore/`, `docs/`).
2. Run the project's full **Quality Gate** defined in `AGENTS.md` alongside secret scanning.
3. Verify via `git status -sb` and `git diff --stat` that no secrets, `.env*`, or temporary files are staged, and include the updated `.context/STATE.md` and `.context/PLAN.md` (avoid blind `git add .`).
4. Push the branch (`git push -u origin <branch>`), open a structured Pull Request (`Summary`, `Impacted Files / Components`, `Validation`), confirm green CI checks, complete with `gh pr merge --squash --delete-branch`, sync local `main`, and reset `.context/STATE.md` for the next feature.

---

## 6. Complete Case Study & Verified Primary Sources

### 6.1 Comparative Diagnosis: Legacy Static Draft vs. Adaptive DevSecOps Meta-Kit

| Dimension | Legacy Static Draft | Adaptive DevSecOps Meta-Kit | Real Engineering Impact |
| :--- | :--- | :--- | :--- |
| **Interoperability** | Symlinks (`ln -s`) or prose wrappers (*"Read AGENTS.md"*) | Native `AGENTS.md` across all 4 tools + optional `@AGENTS.md` | Zero wasted `Read` tool calls, cross-OS safety, and zero duplicate prompt injection. |
| **Token Efficiency** | Obvious directory map (`src/`, `tests/`) + redundant commands | Bonsai Rule (≤ 75 lines of non-obvious constraints only) | Mitigates the token-bloat risk (>20% overhead observed in scenarios evaluated by `arXiv:2602.11988`). |
| **Workflow Fluidity** | Hard freeze: *"summarize in 3 lines and wait for confirmation"* | Risk-tiered autonomy | Subagents and scoped edits run uninterrupted; high-risk operations remain gated. |
| **Git & PR Hygiene** | Manual `wip:` commits only on tool switch | Versioned Dual Memory (`docs/` structural + `.context/` operational) | State updated after every request and always synced on GitHub (zero secrets). |
| **Stack Enrichment** | Generic one-size-fits-all `[command]` placeholders | 4 composable *Stack Overlays* (Java, Node.js, Next.js, DevSecOps) | Repositories start with concrete rules for transactions, serverless, OIDC IAM, and containers. |
| **Domain Cohesion** | Missing (each AI invents competing entity names) | `docs/GLOSSARY.md` + `docs/DECISIONS.md` with *Landmines* | Preserves ubiquitous language seamlessly across Claude Code, Antigravity, Codex, and OpenCode. |
| **DevSecOps Posture** | Basic `.env` reminder only | SHA-pinned CI, S3 native lock, non-root Docker, IaC/CVE scans | Proactively blocks supply-chain tampering, over-permissive IAM, and state corruption. |

### 6.2 End-to-End Simulation: `billing-api` Microservice (Java 21 + Docker + Terraform AWS)

**Scenario:** Bootstrapping and evolving a mission-critical multi-tenant billing API built with **Java 21 + Spring Boot + PostgreSQL**, packaged with **Docker**, and deployed on **AWS ECS/RDS via Terraform**, rotating across **Antigravity → Claude Code → OpenCode / Codex** in the same local folder.

#### Stage 1 — Bootstrap in Antigravity (Fusing Java Overlay + DevSecOps Overlay)

Running the Smart Bootstrap Prompt (Section 5.1) in Antigravity produces the surgical `AGENTS.md` below (exact **45 lines**, zero dead weight):

<!-- validate:case-study-agents-start -->
```markdown
# AGENTS.md

## Project Context
Multi-tenant idempotent billing and settlement API (`billing-api`) for B2B SaaS customers.
Stack: Java 21 LTS, Spring Boot 4.2, PostgreSQL 17 (Flyway), multi-stage Docker, and Terraform 1.17 on AWS (ECS Fargate + RDS).

## Non-Negotiable Invariants
- **Financial precision:** represent monetary amounts exclusively with `BigDecimal` (`scale = 4`, `RoundingMode.HALF_UP`); never floats.
- **Multi-tenant isolation:** filter every query, event, and cache key by `organization_id` extracted from the verified OIDC JWT.
- **Ledger immutability:** `ledger_entries` mutations are strictly *append-only* (reversals post counter-entries) and require `Idempotency-Key`.
- **Migrations & JPA:** manage schema only via versioned Flyway migrations (`ddl-auto=validate`, `open-in-view=false`) and `@Transactional` services.
- **Container DevSecOps:** `Dockerfile` `# syntax=docker/dockerfile:1` multi-stage with slim/distroless JRE, non-root `USER`, and `HEALTHCHECK`.
- **Cloud & IaC DevSecOps:** Terraform S3 backend with `use_lockfile = true`, KMS encryption, least-privilege IAM, and mandatory FinOps tags.
- **CI/CD Supply Chain:** authenticate to AWS exclusively via OIDC and pin all GitHub Actions to full 40-character commit SHAs.
- **Secret hygiene:** never expose credentials, KMS keys, tokens, or PII in logs, tests, committed `.tfvars`, or container layers.

## Architectural Boundaries
- `src/main/java/.../domain/` stays pure: zero imports from Spring Web, HTTP annotations, direct JPA entities, or AWS SDKs.
- REST controllers accept and return immutable `record` DTOs validated with `@Valid` exclusively (never JPA entities).
- Flyway migrations already merged to `main` are immutable; schema changes require a new sequential migration file.
- Base IAM policies under `infra/iam/` and KMS definitions under `infra/kms/` are protected boundaries against incidental edits.

## Risk-Tiered Autonomy
- **Execute directly (verifying via Quality Gate):**
  - Domain logic, application use cases, JUnit 5/Testcontainers suites, and scoped bug fixes.
- **Align with human first:**
  - Destructive SQL migrations (`DROP`/incompatible `ALTER`) or public OpenAPI contract changes under `/v1/charges`.
  - Changes to IAM trust policies, KMS keys, RDS/VPC topology, or adding external dependencies in `pom.xml`.

## Quality Gate & Exact Commands
Always use `./mvnw` and verify clean output before opening a Pull Request:
1. Java formatting and static checks:
   `./mvnw spotless:check checkstyle:check`
2. Unit and real PostgreSQL 17 integration tests (Testcontainers):
   `./mvnw verify`
3. DevSecOps verification (Secrets, Container, and Terraform AWS):
   `gitleaks git --pre-commit --staged && hadolint Dockerfile`
   `terraform -chdir=infra fmt -check -recursive && terraform -chdir=infra validate && trivy config --severity HIGH,CRITICAL .`

## Progressive Disclosure (Reading Triggers)
- **Session start or resume:** read `.context/STATE.md` and `.context/PLAN.md` (if present) + `git status -sb`.
- **New modules, SQS messaging, or ECS/RDS topology:** open `docs/ARCHITECTURE.md`.
- **Concurrency locks, idempotency, or PostgreSQL/AWS pitfalls:** check `docs/DECISIONS.md`.
- **Financial entity naming and charge lifecycle states:** follow `docs/GLOSSARY.md`.
- **After every completed request or AI switch:** update `.context/STATE.md` (< 60 lines, zero secrets) and `.context/PLAN.md`.
```
<!-- validate:case-study-agents-end -->

Alongside `AGENTS.md`, bootstrap captures in `docs/GLOSSARY.md` that `Organization` (never `Tenant`/`Account`), `ChargeIntent`, and `LedgerEntry` are the sole canonical terms, and records a critical landmine in `docs/DECISIONS.md` (`ADR-002`): *"PostgreSQL `SERIALIZABLE` triggers retry storms under concurrent webhook bursts; use `READ COMMITTED` + unique constraint `(organization_id, idempotency_key)` with atomic `INSERT ... ON CONFLICT DO NOTHING`"*.

#### Stage 2 — Implementation in Claude Code & Quota Cutoff on a Failing Test

On branch `feat/idempotent-charge-endpoint`, the engineer implements the charge endpoint in **Claude Code** (which reads `AGENTS.md` natively with zero symlinks). During `./mvnw verify`, 1 concurrency integration test fails under Testcontainers. Session quota runs out; before exiting, Claude Code writes `.context/STATE.md` to local disk (**25 lines**, zero `wip:` commit):

<!-- validate:case-study-state-start -->
```markdown
# Session Operational State

Updated at: 2026-12-21 15:40
Previous AI tool: Claude Code
Active branch: `feat/idempotent-charge-endpoint`
Base / Latest commit: `a4f91c2 — feat(domain): add immutable LedgerEntry and ChargeIntent records`

## Current Deliverable Goal
Implement idempotent `POST /v1/charges` keyed by `(organization_id, idempotency_key)` with concurrency test coverage.

## Verified State Right Now
- Completed: Flyway migration `V3__create_charge_intents.sql`, `record` DTOs, and `ChargeController` (7/8 tests green).
- In progress: `src/main/java/com/acme/billing/app/CreateChargeUseCase.java:64`.

## Open Blockers or Failing Tests
- Command run: `./mvnw test -Dtest=CreateChargeConcurrencyIT`
- Literal error: `org.springframework.dao.DataIntegrityViolationException: duplicate key value violates unique constraint "uk_charge_org_idempotency"`
- Working hypothesis: catching the constraint violation inside the same `@Transactional` marks the Hibernate session `rollback-only`, poisoning the fallback `findByOrganizationAndKey` query.

## Exact Next Step
1. Replace `save` + catch in `CreateChargeUseCase.java:64` with native repository `INSERT ... ON CONFLICT (organization_id, idempotency_key) DO NOTHING` per `docs/DECISIONS.md` (ADR-002), then query the persisted row.
2. Verify with `./mvnw verify` and run the full DevSecOps gate (`gitleaks` + `hadolint` + `terraform validate` + `trivy config`).

## Out of Scope This Session
- Do not modify `infra/iam/` or implement asynchronous settlement webhooks (scheduled for next branch).
```
<!-- validate:case-study-state-end -->

#### Stage 3 — Instant Resume in OpenCode / Codex & Clean PR Delivery

Opening **OpenCode** (or **OpenAI Codex**) in the same directory and running the resume prompt (Section 5.2) resolves the blocker in **a single turn** without re-exploring the codebase:

1. The agent automatically loads `AGENTS.md`, reads `.context/STATE.md`, and checks `ADR-002` in `docs/DECISIONS.md`.
2. Refactors `CreateChargeUseCase.java:64` to atomic `INSERT ... ON CONFLICT DO NOTHING`.
3. Runs `./mvnw spotless:check checkstyle:check verify` (8/8 green) plus `gitleaks git --pre-commit --staged && hadolint Dockerfile && terraform -chdir=infra fmt -check -recursive && terraform -chdir=infra validate && trivy config --severity HIGH,CRITICAL .` (0 findings).
4. Commits cleanly (`feat(charges): enforce atomic idempotent upsert under concurrency`), opens the structured PR, and executes `gh pr merge --squash --delete-branch`. **Outcome:** `main` receives production-hardened code, permanent architecture docs, zero `wip:` commits, and zero leaked `.context/` files.

---

### 6.3 Verified Primary Sources & Technical References

1. **Open `AGENTS.md` Standard (Agentic AI Foundation / Linux Foundation):** <https://agents.md>
2. **Empirical Study on Coding Agent Context Bloat (ETH Zurich, 2026):** Gloaguen et al., *"Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"*, <https://arxiv.org/abs/2602.11988>
3. **Claude Code — Memory, Native `AGENTS.md` & `@path` Imports:** <https://code.claude.com/docs/en/memory>
4. **Google Antigravity — Workspace Rules, Budgets & `@` References:** <https://antigravity.google/docs/rules.md>
5. **OpenAI Codex — Hierarchical `AGENTS.md` Discovery & Byte Budgets:** <https://github.com/openai/codex/blob/main/codex-rs/core/src/agents_md.rs>
6. **OpenCode — Rules Discovery, `AGENTS.md` Precedence & `opencode.jsonc`:** <https://opencode.ai/docs/rules/>
7. **Gemini CLI — `GEMINI.md`, `@file` Imports & `context.fileName`:** <https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md>
