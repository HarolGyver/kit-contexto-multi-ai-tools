# Política de Segurança / Security Policy

## Versões Suportadas / Supported Versions

| Versão | Suportada |
| :--- | :--- |
| `main` (última release / `v1.x`) | ✅ Sim |
| Versões anteriores | ❌ Não |

## Reportando Vulnerabilidades / Reporting a Vulnerability

Este repositório contém documentação, templates Markdown, uma skill (`SKILL.md`) e um script validador em biblioteca padrão Python. Se você encontrar:
- Qualquer segredo, token, chave privada ou dado pessoal exposto;
- Um exemplo de código, Dockerfile, Terraform ou GitHub Action inseguro;
- Uma falha no script `scripts/validate_kit.py` ou no workflow de CI;

**Por favor, não abra uma issue pública para dados sensíveis.** Utilize a aba **Security → Advisories → Report a vulnerability** do repositório no GitHub para envio privado.

## Invariantes DevSecOps Aplicados

- Todas as GitHub Actions de terceiros são pinadas por commit SHA completo de 40 caracteres.
- O workflow de CI utiliza `permissions: contents: read` por padrão.
- O `.gitignore` bloqueia `.context/`, `.env*`, chaves privadas e `*.tfstate*`.
