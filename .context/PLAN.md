# Plano Tático da Branch (`feat/data-minimization-iac-rule`)

## Em Andamento
- [ ] Rodar `validate_kit.py --scope all`, abrir PR #6, confirmar CI verde e fazer *squash & merge*

## Próximos Passos
- [ ] Sincronizar cópia raiz de `kit-contexto-multi-ai-tools.md`

## Concluídos
- [x] Auditar arquivos rastreados em `github-platform-iac` e remover `imports.tf` do Git
- [x] Sanitizar `imports.tf.example` e `terraform.tfvars.example` no `github-platform-iac`
- [x] Atualizar `.gitignore`, `SKILL.md` (repo + global), Meta-Kits, `validate_kit.py` e `CHANGELOG.md`
