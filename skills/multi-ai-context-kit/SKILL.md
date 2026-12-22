---
name: multi-ai-context-kit
description: Bootstrap, tailor, or hand off repository context (AGENTS.md, docs/, and Git-tracked .context/) across Antigravity, Claude Code, OpenAI Codex, and OpenCode with zero symlinks, Bonsai line budgets, and DevSecOps Stack Overlays. Use when initializing a new project, onboarding an existing repo, adding AGENTS.md, or switching AI coding tools mid-task.
---

# Multi-AI Context Kit (Full-Stack & DevSecOps)

Bootstrap and maintain portable, lean repository context across **Google Antigravity**, **Claude Code**, **OpenAI Codex**, and **OpenCode** with **zero symlinks** and **zero context bloat**.

## When to Bootstrap or Onboard a Repository

1. **Detect or confirm the active stack** (combine only artifacts physically present):
   - **Java Backend (Spring Boot / Quarkus):** committed `./mvnw`/`./gradlew` wrapper, Java 21/25 LTS, immutable `record` DTOs (`@Valid`) decoupled from JPA entities, `BigDecimal` money precision, versioned Flyway/Liquibase (`ddl-auto=validate`, `open-in-view=false`), explicit `@Transactional`, JUnit 5 + Testcontainers.
   - **Node.js Backend / APIs (TypeScript / NestJS / Fastify):** Node 22/24 LTS, TS `strict` (zero `any`), boundary validation (Zod/TypeBox/DTOs), explicit `AbortSignal` timeouts, parameterized queries + versioned ORM migrations, RFC 9457 errors, locked installs (`npm ci` / `pnpm install --frozen-lockfile`).
   - **Next.js, Frontend & Serverless (Vercel):** Server Components by default (`'use client'` on interactive leaves only), secrets strictly outside `NEXT_PUBLIC_*` (`server-only`), authn + Zod validation inside every Server Action/Route Handler, parallel fetches (`Promise.all`), serverless DB pooling, semantic HTML & Core Web Vitals.
   - **DevSecOps, Containers, Kubernetes, Terraform & AWS:** Dockerfile `# syntax=docker/dockerfile:1` multi-stage slim/distroless non-root + `HEALTHCHECK` + strict `.dockerignore`; Kubernetes `requests`/`limits`, probes, `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `capabilities.drop: ["ALL"]`, least-privilege RBAC; Terraform S3 backend with `encrypt = true` and `use_lockfile = true`, pinned providers + `.terraform.lock.hcl`, least-privilege IAM, FinOps tags, AWS OIDC (zero static keys); GitHub Actions pinned to full 40-char commit SHAs (`@<sha> # vX.Y.Z`) with minimal job-scoped `permissions:`; secret scanning via `gitleaks git --pre-commit --staged`.
2. **Run the Freshness Gate first:** Verify current stable versions for runtimes, base images, providers, and GitHub Actions from live authoritative sources (Context7 MCP or `gh api repos/<owner>/<repo>/releases/latest`) before writing version pins.
3. **Create a clean root (`AGENTS.md` only — zero symlinks):**
   - Keep strictly **≤ 75 lines** (< 4 KB), with no artificial minimum — include only what is non-obvious: project context (1–2 lines), non-negotiable invariants, architectural boundaries, risk-tiered autonomy (direct execution for scoped work vs. human alignment for destructive migrations/IAM/contracts/prod), exact Quality Gate commands, and progressive-disclosure pointers.
   - Omit obvious directory maps, generic prose, academic citations, and rules for unused stacks.
   - For Gemini CLI or Claude-only overrides without symlinks, use `.gemini/settings.json` (`"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}`) or a 1-line `@AGENTS.md` import inside `CLAUDE.md`/`GEMINI.md`.
   - **If a framework CLI already generated `AGENTS.md`** (e.g., `create-next-app` with `<!-- BEGIN:nextjs-agent-rules -->`): **merge instead of overwriting** — keep the framework's managed block intact, append only non-overlapping Bonsai rules (business invariants, DevSecOps, risk-tiered autonomy, `docs/` + `.context/` pointers), and reduce any generated sibling `CLAUDE.md`/`GEMINI.md` to `@AGENTS.md` (or remove it) so all tools share one source of truth.
4. **Create Dual-Memory directories (both Git-tracked):**
   - Structural docs (`docs/`): `docs/ARCHITECTURE.md`; create `docs/DECISIONS.md` (append-only ADRs meeting costly + non-obvious + real trade-off + *Known Landmines*) and `docs/GLOSSARY.md` (pure domain vocabulary) lazily as needed.
   - Live handoff context (`.context/`, **tracked in Git so pushes sync across machines**): `.context/STATE.md` (< 60 lines) and `.context/PLAN.md`. Never store secrets, tokens, PII, or sensitive local absolute paths inside `.context/`.
5. **Harden `.gitignore`:** Keep `.context/` **unignored** so it pushes to GitHub, and ignore `CLAUDE.local.md`, `.env`, `.env.*` (`!.env.example`), `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*credentials*.json`, `.terraform/`, `*.tfstate`, `*.tfstate.*`, `crash.log`, `imports.tf` (`!imports.tf.example`), and `*.tfvars` (`!*.tfvars.example`). Never commit real resource inventories, live IDs, or private repository names into `*.example` templates of public repos.
6. **Bootstrap public-repo governance & starter CI/CD (default for public/learning repos):**
   - Add `LICENSE` (MIT unless specified otherwise), `CONTRIBUTING.md` (branch → checks → PR workflow), `SECURITY.md` (private reporting via GitHub Security Advisories + DevSecOps invariants), `CHANGELOG.md` (Keep a Changelog + SemVer), and `.github/pull_request_template.md`.
   - Add a minimal `.github/workflows/ci.yml` running the detected stack's real Quality Gate with `permissions: contents: read`, `timeout-minutes`, `concurrency`, and third-party actions pinned to **live-verified 40-char commit SHAs** (`@<sha> # vX.Y.Z`).

## Handoff Protocol (Update After Every Completed Request + Push to GitHub)

- **After finishing every user request** (feature, fix, refactor, or doc edit): overwrite `.context/STATE.md` (< 60 lines: goal, verified state, literal failing command/error + hypothesis if any, exact next step, out-of-scope items) and update `.context/PLAN.md`.
- **Sanitize before saving/pushing:** never write secrets, tokens, credentials, personal data, or sensitive local machine paths into `.context/STATE.md` or `.context/PLAN.md`.
- **Push with Git:** include updated `.context/STATE.md` and `.context/PLAN.md` in your branch commits and push to GitHub so any machine cloning or pulling immediately gets the latest state.
- **On resume in any AI tool or machine:** read `.context/STATE.md`, `.context/PLAN.md`, and `git status -sb`, then execute the exact next step directly unless files contradict `STATE.md` or the step crosses a high-risk boundary in `AGENTS.md`.

## Reference Blueprint

For full copy-paste templates, the `billing-api` end-to-end case study, and verified primary sources, consult the kit's canonical repository (`kit-contexto-multi-ai-tools.md` for PT-BR or `kit-contexto-multi-ai-tools.en.md` for English).
