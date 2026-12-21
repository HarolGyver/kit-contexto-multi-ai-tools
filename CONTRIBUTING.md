# Contribuindo / Contributing

Obrigado por ajudar a evoluir o **kit-contexto-multi-ai-tools**!  
Thank you for helping improve **kit-contexto-multi-ai-tools**!

## Fluxo de Contribuição / Contribution Workflow

1. Crie uma branch dedicada seguindo Conventional Commits (`feat/`, `fix/`, `docs/`, `chore/`, `refactor/`).
2. Mantenha **paridade estrutural bilíngue** entre PT-BR e EN:
   - `kit-contexto-multi-ai-tools.md` ↔ `kit-contexto-multi-ai-tools.en.md`
   - `README.md` ↔ `README.en.md`
3. Respeite os invariantes DevSecOps e o **teto Bonsai** (`≤ 75` linhas e `< 4 KB` para `AGENTS.md`; `< 60` linhas para `.context/STATE.md`).
4. Antes de abrir o Pull Request, execute o validador local:

```bash
python3 scripts/validate_kit.py --scope all
```

5. Ao atualizar versões de runtimes, frameworks ou GitHub Actions, verifique as releases estáveis atuais em fontes oficiais (*Freshness Gate*) e pine actions por **commit SHA completo de 40 caracteres** (`@<sha> # vX.Y.Z`).
6. Abra o Pull Request usando `.github/pull_request_template.md` e aguarde o check automático do GitHub Actions ficar verde.
