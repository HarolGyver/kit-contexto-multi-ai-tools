# 🇺🇸 **English** | 🇧🇷 [Português (BR)](./README.md)

## Adaptive Multi-AI Context Kit (Full-Stack & DevSecOps)

Educational guide and **Context Engineering Meta-Kit** for bootstrapping, enriching, and evolving full-stack applications and cloud infrastructure while switching seamlessly across **Google Antigravity**, **Claude Code**, **OpenAI Codex**, and **OpenCode** (plus Gemini CLI, Qwen Code, and Kimi CLI) on the same local machine—**with zero symlinks**, **zero token bloat**, and **zero Git history pollution**.

- 📄 **Full Blueprint & Case Study (English):** [kit-contexto-multi-ai-tools.en.md](./kit-contexto-multi-ai-tools.en.md)
- 📄 **Blueprint & Estudo de Caso Completo (PT-BR):** [kit-contexto-multi-ai-tools.md](./kit-contexto-multi-ai-tools.md)
- 🧩 **Reusable Skill (`SKILL.md`):** [skills/multi-ai-context-kit/SKILL.md](./skills/multi-ai-context-kit/SKILL.md)
- 🛡️ **Live Dogfooding in This Repository:** [AGENTS.md](./AGENTS.md) + [scripts/validate_kit.py](./scripts/validate_kit.py)

---

## 1. The Core Problem: Why Project Context Breaks (or Gets Expensive) Across AI Tools

Engineers working across diverse production workloads—**Java** or **Node.js** APIs, **Next.js / Serverless (Vercel)** web apps, and **DevSecOps cloud infrastructure with Docker, Kubernetes, Terraform, and AWS**—rarely stay locked into a single AI coding tool. Quota limits, model strengths, and terminal workflows routinely require starting a feature in one agent and finishing it in another.

When teams try to share project memory across tools, four common anti-patterns cause friction:

1. **The Context Bloat Trap (ETH Zurich 2026 Study — `arXiv:2602.11988`):**
   Researchers at ETH Zurich proved empirically that sprawling or auto-generated `AGENTS.md` / `CLAUDE.md` files **inflate token costs by more than 20%** and **reduce task completion accuracy**. Restating facts the agent can trivially inspect on its own (`src/` holds source code, `tests/` holds tests, `npm test` runs tests) causes attention dilution and *over-obedience*, sending agents down unnecessary reasoning loops.
2. **The Symlink & Prose-Wrapper Trap:**
   Filesystem symlinks frequently break on Windows or cross-platform Git checkouts. Meanwhile, prose wrapper files saying *"Please read AGENTS.md before editing"* force the agent to spend **an extra file-read tool call** on every session startup—even though modern agents either ingest `AGENTS.md` natively or inline it deterministically at boot via `@AGENTS.md`.
3. **The Workflow Paralysis Trap:**
   Hardcoding a global rule like *"Summarize where we are in 3 lines and wait for human confirmation before editing code"* inside `AGENTS.md` stalls background subagents, autonomous workflows, CI review bots, and straightforward bug fixes.
4. **The `wip:` Commit Pollution Trap:**
   Committing transient session notes (*"Where I stopped: line 64 throwing constraint error"*) into feature branches creates noisy `wip:` commits and leaks stale scratchpads into `main` during *squash & merge*—completely unnecessary when your AI tools already share the **same local machine and workspace directory**.

---

## 2. Solution Architecture: Dual Memory + Bonsai Core

This kit eliminates all four traps by physically separating **always-loaded behavioral invariants**, **on-demand permanent engineering knowledge**, and **ephemeral local session state**:

```mermaid
flowchart LR
    subgraph MetaKit["1. One-Time Bootstrap (15s)"]
        KIT["Meta-Kit + Stack Overlays (Java, Node, Next, DevSecOps)"]
    end

    subgraph GitMemory["2. Permanent Git Memory (Merges via PR -> main)"]
        AGENTS["AGENTS.md (Bonsai Core: <= 75 lines)"]
        ARCH["docs/ARCHITECTURE.md (Boundaries & Integrations)"]
        DEC["docs/DECISIONS.md (Lean ADRs & Landmines)"]
        GLOSS["docs/GLOSSARY.md (Domain Vocabulary)"]
    end

    subgraph LocalMemory["3. Ephemeral Local Memory (.gitignore — Zero WIP Commits)"]
        STATE[".context/STATE.md (Session snapshot < 60 lines)"]
        PLAN[".context/PLAN.md (Tactical branch checklist)"]
    end

    subgraph AIRotation["Local AI Agent Rotation (Same Folder)"]
        AGY["Google Antigravity"]
        CC["Claude Code"]
        CDX["OpenAI Codex"]
        OPC["OpenCode"]
    end

    KIT -->|"Tailors & calibrates"| GitMemory
    KIT -->|"Initializes"| LocalMemory
    AGENTS -->|"Always loaded"| AIRotation
    ARCH -. "Opened on trigger" .-> AIRotation
    DEC -. "Opened on trigger" .-> AIRotation
    GLOSS -. "Opened on trigger" .-> AIRotation
    AIRotation <-->|"Direct local disk read/write"| STATE
    AIRotation <-->|"Verified progress"| PLAN
```

---

## 3. The 4 Educational Pillars of Context Engineering

### Pillar 1 — The Bonsai Rule (`AGENTS.md` ≤ 75 Lines, < 4 KB)

Treat `AGENTS.md` like a bonsai tree, never an encyclopedia. Because it sits in context on **every single turn**, there is no artificial minimum line count (a small service may need only 20–35 lines). A line earns its place only if it actively changes how the agent writes or verifies code and **cannot be inferred** from `package.json`, `pom.xml`, or directory layout:

- **Belongs in `AGENTS.md`:** *"Monetary fields use `BigDecimal` with `RoundingMode.HALF_UP`"*, *"Every query filters by `organization_id`"*, *"Terraform S3 backend requires `use_lockfile = true`"*, *"Pin GitHub Actions to 40-character commit SHAs"*.
- **Stays out:** *"Write clean code"*, *"Tests live in `tests/`"*, academic paper citations, or Kubernetes rules inside a serverless Vercel repository.

### Pillar 2 — Progressive Disclosure via Sharp Context Pointers

Instead of front-loading deep reference material into every prompt, `AGENTS.md` ends with **Context Pointers** defining the exact **trigger condition** for opening each file in `docs/`:

- `docs/ARCHITECTURE.md` → opened only when adding modules, crossing layer boundaries, or wiring external integrations.
- `docs/DECISIONS.md` → consulted when facing non-obvious trade-offs; includes a dedicated **Known Landmines** section so incoming AI sessions never repeat a previously diagnosed failure.
- `docs/GLOSSARY.md` → pure business vocabulary preventing one AI from naming an entity `Organization` while another introduces `Tenant` or `Account`.

### Pillar 3 — Positive Framing & Risk-Tiered Autonomy

Language models follow positive target behaviors (*"Accept and return immutable `record` DTOs validated with `@Valid` in controllers"*) far more reliably than walls of negations. Execution autonomy is split cleanly by risk:

- **Execute directly (verifying via Quality Gate):** scoped features, bug fixes, automated tests, and local refactoring.
- **Align with human first:** destructive SQL migrations, breaking public API changes, IAM/KMS/authentication modifications, new external dependencies, or live cloud/production operations.

### Pillar 4 — Shift-Left DevSecOps & Live Freshness Gate

Security and toolchain freshness are baked directly into every generated project:

- Live verification of current stable releases before pinning base images, Terraform providers, or GitHub Actions;
- Mandatory **40-character commit SHA pinning** (`@<sha> # vX.Y.Z`) on third-party GitHub Actions + **AWS OIDC** federation (zero static cloud keys);
- Multi-stage non-root Docker builds and hardened Kubernetes `securityContext` specs;
- Hardened `.gitignore` blocking `.context/`, `.env*`, private keys, and `*.tfstate*` leaks.

---

## 4. Native Multi-AI Compatibility Matrix (Why Symlinks Are Obsolete)

| AI Tool | How it loads context from a clean root | Optional zero-symlink bridge (only if needed) |
| :--- | :--- | :--- |
| **Google Antigravity** | Reads `AGENTS.md` natively (24 KB/file cap; `@AGENTS.md` does not double-inline). | None required. |
| **Claude Code** | Reads `AGENTS.md` **natively** whenever no `CLAUDE.md` exists in the directory. | For Claude-only overrides, add `CLAUDE.md` starting with `@AGENTS.md`. |
| **OpenAI Codex** | Reads `AGENTS.md` natively (32 KiB byte cap) and ignores `CLAUDE.md`. | None required. |
| **OpenCode** | Reads `AGENTS.md` natively (`AGENTS.md` strictly takes precedence over `CLAUDE.md`). | Optional: `instructions` array in `opencode.jsonc`. |
| **Gemini CLI / Qwen / Kimi** | Current Qwen and Kimi (`${KIMI_AGENTS_MD}`) read `AGENTS.md` directly. | For Gemini CLI: `.gemini/settings.json` with `"fileName": ["AGENTS.md", "GEMINI.md"]` or `GEMINI.md` containing `@./AGENTS.md`. |

> **Technical note on `.context/STATE.md` and `.gitignore`:** Listing `.context/` in `.gitignore` hides it only from fuzzy file pickers and directory globs. **All 4 primary AI agents** read and write `.context/STATE.md` directly via their native file tools (`Read` / `read_file` / `read`) because the exact relative path is declared in `AGENTS.md`.

---

## 5. Adaptive Enrichment via Composable *Stack Overlays*

You never manually trim boilerplate when starting a project. Section 4 of [kit-contexto-multi-ai-tools.en.md](./kit-contexto-multi-ai-tools.en.md) provides **4 composable profiles**:

1. **Java Backend (Spring Boot / Quarkus):** `./mvnw`/`./gradlew` wrappers, Java 21/25 LTS, immutable `record` DTOs decoupled from JPA entities, `BigDecimal` money precision, Flyway/Liquibase (`ddl-auto=validate`), explicit `@Transactional`, and JUnit 5 + Testcontainers.
2. **Node.js Backend & APIs (TypeScript / NestJS / Fastify):** Node 22/24 LTS, TypeScript `strict` (zero `any`), boundary validation (Zod/TypeBox/DTOs), explicit `AbortSignal` timeouts, versioned ORM migrations, and RFC 9457 Problem Details.
3. **Next.js, Frontend & Serverless (Vercel):** Server Components by default (`'use client'` pushed to interactive leaves), secrets strictly outside `NEXT_PUBLIC_*`, authn/Zod checks inside every Server Action, zero network waterfalls, serverless DB pooling, and Core Web Vitals.
4. **DevSecOps, Containers, Kubernetes, Terraform & AWS:** Docker `# syntax=docker/dockerfile:1` multi-stage `non-root`, Kubernetes `securityContext` + probes/limits, Terraform S3 `use_lockfile = true` + least-privilege IAM + FinOps tags, AWS OIDC, and SHA-pinned GitHub Actions + scanners (`gitleaks`, `hadolint`, `tflint`, `trivy`).

For full-stack or app-plus-infra repositories (e.g., **Java + Docker + Terraform AWS**), the **Hybrid Composition Rule** fuses only the invariants matching artifacts physically present in the repo while enforcing the 75-line `AGENTS.md` ceiling.

---

## 6. Step-by-Step Tutorial: Daily Engineering Workflow

### Step 1 — Bootstrap a New (or Existing) Project in 15 Seconds

Open your active AI tool (**Antigravity, Claude Code, Codex, or OpenCode**) inside your target repository and run the bootstrap prompt pointing to [kit-contexto-multi-ai-tools.en.md](./kit-contexto-multi-ai-tools.en.md) (or [kit-contexto-multi-ai-tools.md](./kit-contexto-multi-ai-tools.md) for PT-BR teams):

```text
Read the Meta-Kit at /path/to/kit-contexto-multi-ai-tools/kit-contexto-multi-ai-tools.en.md and bootstrap context engineering for this repository:
- System goal: Multi-tenant B2B order processing API with async settlement.
- Stack and infrastructure: Node.js 24 TypeScript (Fastify) + PostgreSQL + Docker + Terraform AWS ECS.

Follow all Section 5.1 rules in the Meta-Kit (Freshness Gate, root AGENTS.md at ≤ 75 lines with zero symlinks and zero academic citations, docs/ARCHITECTURE.md, DevSecOps .gitignore, and .context/STATE.md + PLAN.md).
```

**The active agent handles all authoring automatically:** verifying live versions, composing a pruned `AGENTS.md`, drafting `docs/ARCHITECTURE.md`, and initializing `.context/` + `.gitignore`.

### Step 2 — Switch AI Tools Mid-Feature (Zero WIP Commits)

Hit a rate limit or want to switch from **Claude Code** to **Antigravity / Codex / OpenCode**?

1. **Before closing Tool A:** ask it to overwrite `.context/STATE.md` (< 60 lines, including exact command and literal error if a test is red) and update `.context/PLAN.md`, with no WIP commit.
2. **Upon opening Tool B in the same folder:** ask it to read `.context/STATE.md`, `.context/PLAN.md`, and `git status -sb`, and execute the exact next action immediately. *(See the complete production walkthrough in Section 6.2 of the [Meta-Kit](./kit-contexto-multi-ai-tools.en.md)).*

### Step 3 — Validate & Deliver via Clean Pull Request

Once implementation on `feat/...` is complete:

1. Run the full **Quality Gate + DevSecOps scanners** listed in `AGENTS.md`.
2. Check `git status -sb` (confirming `.context/` stays untracked and ignored).
3. Push the branch, open a structured Pull Request (`Summary`, `Impacted Files / Components`, `Validation`), and merge cleanly with `gh pr merge --squash --delete-branch`.

---

## 7. Repository Layout & Automated Quality Gate

This repository practices focused *dogfooding* suited to a documentation kit (`AGENTS.md`, `validate_kit.py`, CI/CD workflow, governance files, and PR template). Target-project files such as `docs/`, `.env.example`, and `*.tfvars.example` are blueprints for **consuming projects**, not required here:

```text
kit-contexto-multi-ai-tools/
├── AGENTS.md                         # Bonsai rules (≤ 75 lines, < 4 KB) governing this repository
├── README.md                         # Guia educativo detalhado (Português - BR)
├── README.en.md                      # Detailed educational guide (English)
├── kit-contexto-multi-ai-tools.md    # Master Meta-Kit + Overlays + Case Study (PT-BR)
├── kit-contexto-multi-ai-tools.en.md # Master Meta-Kit + Overlays + Case Study (English)
├── skills/multi-ai-context-kit/
│   └── SKILL.md                      # On-demand skill (Progressive Disclosure) for bootstrap & handoff
├── scripts/validate_kit.py           # Automated quality gate (Python 3 stdlib)
├── .github/
│   ├── pull_request_template.md      # Standardized Pull Request template
│   └── workflows/validate.yml        # CI/CD running validate_kit.py with SHA-pinned Actions
├── LICENSE                           # MIT License
├── CONTRIBUTING.md                   # Contribution guide
├── SECURITY.md                       # DevSecOps security policy
├── CHANGELOG.md                      # Version history
└── .gitignore                        # DevSecOps protection (.context/, .env*, *.tfstate*)
```

Run the automated test suite locally to verify the same checks enforced in CI (Bonsai `≤ 75` line ceiling, PT-BR ↔ EN structural parity, relative link resolution, strict `DevSecOps` terminology, 40-char SHA pinning format, zero unfilled placeholders in case-study blocks, and governance/CI presence — live existence/freshness checks against the GitHub API remain part of the *Freshness Gate*):

```bash
python3 scripts/validate_kit.py --scope all
```

---

## 8. Frequently Asked Questions (FAQ)

- **Why keep academic citations (such as the ETH Zurich study) out of generated project `AGENTS.md` files?**
  Citations educate human engineers reviewing the methodology, not the LLM generating code at runtime. Keeping citations inside this reference repository saves tokens on every turn across your production apps.
- **What if I need to hand off work across two different machines or a cloud-only agent?**
  Because `.context/` lives locally by default, you can paste `.context/STATE.md` into the issue/PR comment or push a temporary working branch — **always redacting any secrets, tokens, personal data, or sensitive local environment details first**, and cleaning it up before merging to `main`.
- **When should `docs/GLOSSARY.md` and `docs/DECISIONS.md` be created?**
  Lazily: create `GLOSSARY.md` as soon as the first domain term risks synonym drift, and add an entry to `DECISIONS.md` only when a choice is costly to reverse, non-obvious without context, and selected over genuine alternatives.
- **Can I ask the agent to automatically detect low quota and save `.context/STATE.md`?**
  Not reliably on its own: AI agents **cannot inspect** billing or rate-limit telemetry before hitting a `429` error, and rewriting `.context/STATE.md` on every turn burns extra tokens (accelerating quota exhaustion). Best practice is **milestone-driven handoff** (checkpointing after a green test milestone, when hitting a non-trivial blocker, or when you explicitly signal a tool switch), backed by small atomic Git commits on the active branch.
- **What is the best way to install this kit in Antigravity or other `SKILL.md`-compatible tools?**
  Copy `skills/multi-ai-context-kit/SKILL.md` into your global skills directory (e.g., `~/.gemini/config/skills/multi-ai-context-kit/SKILL.md`). Thanks to progressive disclosure, only the short name and description remain loaded—near-zero token overhead until you bootstrap or hand off a project.
