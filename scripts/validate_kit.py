#!/usr/bin/env python3
"""Automated quality gate for kit-contexto-multi-ai-tools (PT-BR & EN)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

BARE_DEVOPS_RE = re.compile(r"\bdevops\b", re.IGNORECASE)
PERSONAL_PATH_RE = re.compile(r"/home/[A-Za-z0-9_.-]+/")
PERSONAL_REPO_URL_RE = re.compile(r"github\.com/HarolGyver/", re.IGNORECASE)
DEPRECATED_GITLEAKS_RE = re.compile(r"\bgitleaks\s+protect\b")
EOL_SPRING_BOOT_RE = re.compile(r"\bSpring\s+Boot\s+3\.5\b")
PLACEHOLDER_RE = re.compile(r"\[(?:inserir|insert|descreva|describe|ex\.|e\.g\.|comando|command|hash|nome)", re.IGNORECASE)
NUMBERED_H2_RE = re.compile(r"^##\s+(\d+)\.\s+.+$", re.MULTILINE)
FENCED_BLOCK_RE = re.compile(r"(`{3,}|~{3,})[^\n]*\r?\n.*?\1", re.DOTALL)
YAML_BLOCK_RE = re.compile(r"(`{3,}|~{3,})ya?ml[^\n]*\r?\n(.*?)\1", re.DOTALL | re.IGNORECASE)
USES_LINE_RE = re.compile(r"^\s*-?\s*uses:\s*(.+?)\s*$", re.MULTILINE)
SHA_PINNED_USES_RE = re.compile(
    r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@[0-9a-f]{40}\s+#\s+v\d+\.\d+(?:\.\d+)?$"
)
SYMLINK_CMD_RE = re.compile(r"\bln\s+-[A-Za-z]*s[A-Za-z]*\s+")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def extract_inner_fenced_lines(text: str, marker_name: str, errors: list[str], label: str) -> list[str] | None:
    pattern = re.compile(
        rf"<!--\s*validate:{re.escape(marker_name)}-start\s*-->\s*"
        r"(`{3,}|~{3,})[^\n]*\n(.*?)\n\1\s*"
        rf"<!--\s*validate:{re.escape(marker_name)}-end\s*-->",
        re.DOTALL,
    )
    match = pattern.search(text)
    if not match:
        errors.append(f"{label}: missing bounded fenced block for marker 'validate:{marker_name}'")
        return None
    body = match.group(2)
    return body.splitlines()


def check_no_bare_devops(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    for lineno, line in enumerate(text.splitlines(), start=1):
        if BARE_DEVOPS_RE.search(line):
            errors.append(
                f"{path.name}:{lineno}: found forbidden bare 'DevOps' (must use 'DevSecOps'): {line.strip()}"
            )
        if PERSONAL_PATH_RE.search(line):
            errors.append(
                f"{path.name}:{lineno}: found hardcoded personal '/home/...' path in public doc: {line.strip()}"
            )
        if DEPRECATED_GITLEAKS_RE.search(line):
            errors.append(
                f"{path.name}:{lineno}: found deprecated 'gitleaks protect' (use 'gitleaks git --pre-commit --staged')"
            )


def check_relative_links(path: Path, errors: list[str]) -> None:
    text = path.read_text(encoding="utf-8")
    prose_only = INLINE_CODE_RE.sub("", FENCED_BLOCK_RE.sub("", text))
    for match in MD_LINK_RE.finditer(prose_only):
        raw_target = match.group(1).strip()
        if (
            not raw_target
            or raw_target.startswith(("http://", "https://", "mailto:", "#"))
        ):
            continue
        target_path_str = raw_target.split("#", 1)[0]
        if not target_path_str:
            continue
        resolved = (path.parent / target_path_str).resolve()
        if not resolved.exists():
            errors.append(f"{path.name}: broken relative link '{raw_target}'")


def validate_self(root: Path, errors: list[str]) -> None:
    gitignore = root / ".gitignore"
    if not gitignore.is_file():
        errors.append(".gitignore: file is missing")
    else:
        gi_text = gitignore.read_text(encoding="utf-8")
        gi_lines = {ln.strip() for ln in gi_text.splitlines()}
        if ".context/" in gi_lines:
            errors.append(".gitignore: must NOT ignore '.context/' (STATE.md/PLAN.md are now Git-tracked)")
        for required in (".env", "CLAUDE.local.md", "*.tfstate", ".terraform/", "imports.tf"):
            if required not in gi_lines:
                errors.append(f".gitignore: missing required DevSecOps line '{required}'")

    pr_tpl = root / ".github" / "pull_request_template.md"
    if not pr_tpl.is_file():
        errors.append(".github/pull_request_template.md: file is missing")
    else:
        check_no_bare_devops(pr_tpl, errors)

    agents = root / "AGENTS.md"
    if not agents.is_file():
        errors.append("AGENTS.md: file is missing at repository root")
        return

    check_no_bare_devops(agents, errors)
    content = agents.read_text(encoding="utf-8")
    lines = content.splitlines()
    byte_len = len(content.encode("utf-8"))
    if not (1 <= len(lines) <= 75):
        errors.append(f"AGENTS.md: Bonsai ceiling violated ({len(lines)} lines; expected <= 75)")
    if byte_len >= 4000:
        errors.append(f"AGENTS.md: byte budget violated ({byte_len} bytes; expected < 4000)")
    if "python3 scripts/validate_kit.py" not in content:
        errors.append("AGENTS.md: must reference 'python3 scripts/validate_kit.py' in Quality Gate")


def validate_kit_doc(
    path: Path, counterpart_rel: str, errors: list[str], *, check_links: bool = True
) -> tuple[int, int]:
    if not path.is_file():
        errors.append(f"{path.name}: file is missing")
        return (0, 0)

    check_no_bare_devops(path, errors)
    if check_links:
        check_relative_links(path, errors)

    text = path.read_text(encoding="utf-8")
    non_empty = [ln for ln in text.splitlines() if ln.strip()]
    if not non_empty or counterpart_rel not in non_empty[0]:
        errors.append(f"{path.name}: first non-empty line must link to '{counterpart_rel}'")

    sections = NUMBERED_H2_RE.findall(text)
    if sections != ["1", "2", "3", "4", "5", "6"]:
        errors.append(f"{path.name}: expected numbered sections ['1'..'6'], got {sections}")

    for keyword in ("Java", "Node.js", "Next.js", "DevSecOps", "use_lockfile = true"):
        if keyword not in text:
            errors.append(f"{path.name}: missing required technical content '{keyword}'")

    for citation in ("2602.11988", "agents.md", "code.claude.com", "antigravity.google", "opencode.ai"):
        if citation not in text:
            errors.append(f"{path.name}: missing verified primary source citation '{citation}'")

    # Ensure no executable symlink instruction in code blocks
    for block_match in FENCED_BLOCK_RE.finditer(text):
        if SYMLINK_CMD_RE.search(block_match.group(0)):
            errors.append(f"{path.name}: fenced code block contains forbidden 'ln -s' symlink command")

    # Ensure every GitHub Action uses: line in YAML blocks is pinned to a 40-char commit SHA
    uses_count = 0
    for yaml_match in YAML_BLOCK_RE.finditer(text):
        yaml_body = yaml_match.group(2)
        for uses_match in USES_LINE_RE.finditer(yaml_body):
            uses_count += 1
            target = uses_match.group(1)
            if not SHA_PINNED_USES_RE.match(target):
                errors.append(
                    f"{path.name}: unpinned GitHub Action '{target}' (must be owner/repo@<40-hex-sha> # vX.Y.Z)"
                )
    if uses_count == 0:
        errors.append(f"{path.name}: must include at least one SHA-pinned GitHub Action YAML example")

    cs_agents = extract_inner_fenced_lines(text, "case-study-agents", errors, path.name)
    if cs_agents is not None:
        if not (1 <= len(cs_agents) <= 75):
            errors.append(
                f"{path.name}: case-study AGENTS.md has {len(cs_agents)} lines (expected <= 75)"
            )
        cs_agents_text = "\n".join(cs_agents)
        cs_bytes = len(cs_agents_text.encode("utf-8"))
        if cs_bytes >= 4000:
            errors.append(f"{path.name}: case-study AGENTS.md has {cs_bytes} bytes (expected < 4000)")
        if EOL_SPRING_BOOT_RE.search(cs_agents_text):
            errors.append(f"{path.name}: case-study AGENTS.md uses EOL 'Spring Boot 3.5'")
        if PLACEHOLDER_RE.search(cs_agents_text):
            errors.append(f"{path.name}: case-study AGENTS.md contains an unfilled placeholder")
        before_agents = text.split("<!-- validate:case-study-agents-start -->", 1)[0][-300:]
        if not re.search(rf"\*\*{len(cs_agents)}\s+(?:linhas|lines)\*\*", before_agents):
            errors.append(
                f"{path.name}: prose caption before case-study-agents must match actual line count ({len(cs_agents)})"
            )

    cs_state = extract_inner_fenced_lines(text, "case-study-state", errors, path.name)
    if cs_state is not None:
        if not (1 <= len(cs_state) < 60):
            errors.append(
                f"{path.name}: case-study STATE.md has {len(cs_state)} lines (expected < 60)"
            )
        if PLACEHOLDER_RE.search("\n".join(cs_state)):
            errors.append(f"{path.name}: case-study STATE.md contains an unfilled placeholder")
        before_state = text.split("<!-- validate:case-study-state-start -->", 1)[0][-350:]
        if not re.search(rf"\*\*{len(cs_state)}\s+(?:linhas|lines)\*\*", before_state):
            errors.append(
                f"{path.name}: prose caption before case-study-state must match actual line count ({len(cs_state)})"
            )

    overlay_ids = re.findall(r"^###\s+(4\.\d+)\s+.+$", text, re.MULTILINE)
    if overlay_ids != ["4.1", "4.2", "4.3", "4.4", "4.5"]:
        errors.append(
            f"{path.name}: expected Section 4 subsections ['4.1'..'4.5'], got {overlay_ids}"
        )

    return (len(sections), len(overlay_ids))


def validate_readme(path: Path, counterpart_rel: str, kit_rel: str, errors: list[str]) -> None:
    if not path.is_file():
        errors.append(f"{path.name}: file is missing")
        return

    check_no_bare_devops(path, errors)
    check_relative_links(path, errors)

    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    non_empty = [ln for ln in lines if ln.strip()]
    if not non_empty or counterpart_rel not in non_empty[0]:
        errors.append(f"{path.name}: first non-empty line must link to '{counterpart_rel}'")
    if len(lines) < 120:
        errors.append(f"{path.name}: educational README too short ({len(lines)} lines; expected >= 120)")
    if "```mermaid" not in text:
        errors.append(f"{path.name}: must include an educational Mermaid architecture diagram")
    if kit_rel not in text:
        errors.append(f"{path.name}: must link to '{kit_rel}'")
    for term in ("AGENTS.md", "DevSecOps", ".context/STATE.md", "2602.11988"):
        if term not in text:
            errors.append(f"{path.name}: missing key educational concept '{term}'")
    for block_match in FENCED_BLOCK_RE.finditer(text):
        if SYMLINK_CMD_RE.search(block_match.group(0)):
            errors.append(f"{path.name}: fenced code block contains forbidden 'ln -s' symlink command")


def validate_skill(path: Path, errors: list[str]) -> None:
    if not path.is_file():
        errors.append(f"{path.relative_to(REPO_ROOT)}: file is missing")
        return
    check_no_bare_devops(path, errors)
    check_relative_links(path, errors)
    text = path.read_text(encoding="utf-8")
    if PERSONAL_REPO_URL_RE.search(text):
        errors.append(f"{path.relative_to(REPO_ROOT)}: contains personal repository URL")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        errors.append(f"{path.relative_to(REPO_ROOT)}: missing YAML frontmatter")
        return
    frontmatter = text[4:].split("\n---\n", 1)[0]
    for field in ("name:", "description:"):
        if field not in frontmatter:
            errors.append(f"{path.relative_to(REPO_ROOT)}: frontmatter missing '{field}'")


def validate_governance_and_ci(root: Path, errors: list[str]) -> None:
    for gov_file in ("LICENSE", "CONTRIBUTING.md", "SECURITY.md", "CHANGELOG.md"):
        if not (root / gov_file).is_file():
            errors.append(f"{gov_file}: missing governance file")

    wf = root / ".github" / "workflows" / "validate.yml"
    if not wf.is_file():
        errors.append(".github/workflows/validate.yml: missing CI workflow")
        return

    wf_text = wf.read_text(encoding="utf-8")
    if "contents: read" not in wf_text:
        errors.append(".github/workflows/validate.yml: missing least-privilege 'contents: read'")
    uses_lines = list(USES_LINE_RE.finditer(wf_text))
    if not uses_lines:
        errors.append(".github/workflows/validate.yml: expected at least one SHA-pinned 'uses:' step")
    for match in uses_lines:
        target = match.group(1)
        if not SHA_PINNED_USES_RE.match(target):
            errors.append(
                f".github/workflows/validate.yml: unpinned action '{target}' (must be owner/repo@<40-hex-sha> # vX.Y.Z)"
            )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Multi-AI Context Kit repository.")
    parser.add_argument(
        "--scope",
        choices=("self", "pt-br", "kits", "all"),
        default="all",
        help="Validation scope tier.",
    )
    args = parser.parse_args(argv)

    errors: list[str] = []
    validate_self(REPO_ROOT, errors)

    if args.scope in ("pt-br", "kits", "all"):
        pt_counts = validate_kit_doc(
            REPO_ROOT / "kit-contexto-multi-ai-tools.md",
            "./kit-contexto-multi-ai-tools.en.md",
            errors,
            check_links=(args.scope != "pt-br"),
        )
    else:
        pt_counts = (0, 0)

    if args.scope in ("kits", "all"):
        en_counts = validate_kit_doc(
            REPO_ROOT / "kit-contexto-multi-ai-tools.en.md",
            "./kit-contexto-multi-ai-tools.md",
            errors,
        )
        if pt_counts != en_counts:
            errors.append(f"Bilingual structural parity mismatch: PT-BR={pt_counts} vs EN={en_counts}")

    if args.scope == "all":
        validate_readme(
            REPO_ROOT / "README.md",
            "./README.en.md",
            "./kit-contexto-multi-ai-tools.md",
            errors,
        )
        validate_readme(
            REPO_ROOT / "README.en.md",
            "./README.md",
            "./kit-contexto-multi-ai-tools.en.md",
            errors,
        )
        validate_skill(REPO_ROOT / "skills" / "multi-ai-context-kit" / "SKILL.md", errors)
        validate_governance_and_ci(REPO_ROOT, errors)

    if errors:
        print(f"[FAIL] Scope '{args.scope}' failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"[OK] Scope '{args.scope}' passed all checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
