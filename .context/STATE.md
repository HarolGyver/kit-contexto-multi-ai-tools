# Estado Operacional da Sessão

Atualizado em: 2026-12-22
Ferramenta atual: Antigravity
Branch ativa: `feat/data-minimization-iac-rule`

## Objetivo Atual
Propagar a regra de minimização de dados para IaC (`imports.tf` no `.gitignore` + `*.example` sanitizados sem IDs reais ou nomes de repositórios privados) para todo o kit e a skill.

## Estado Verificado Agora
- Concluído: `.gitignore`, `SKILL.md`, `kit-contexto-multi-ai-tools.md`, `kit-contexto-multi-ai-tools.en.md`, `scripts/validate_kit.py` e `CHANGELOG.md` (`v1.3.1`).
- No `github-platform-iac` (branch local `develop`): `imports.tf` removido do índice Git (`git rm --cached`), `*.example` sanitizados e regra adicionada ao `AGENTS.md`.

## Próxima Ação Exata
1. Validar com `python3 scripts/validate_kit.py --scope all`, abrir PR, aguardar CI verde e fazer *squash & merge* na `main`.
2. Sincronizar a cópia raiz de `kit-contexto-multi-ai-tools.md`.

## Fora de Escopo Nesta Sessão
- Não reescrever o histórico remoto de `github-platform-iac` sem autorização explícita.
