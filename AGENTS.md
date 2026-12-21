# AGENTS.md

## Contexto do Repositório

Meta-Kit Adaptativo de Contexto Multi-IA e Estudo de Caso (PT-BR e EN) para engenharia Full-Stack e DevSecOps.
Projetado para operação fluida entre Antigravity, Claude Code, OpenAI Codex e OpenCode sem symlinks.

## Invariantes Inegociáveis

- **Paridade Estrutural Bilíngue:** Mantenha `kit-contexto-multi-ai-tools.md` e `kit-contexto-multi-ai-tools.en.md` equivalentes.
- **Guias Sincronizados:** Mantenha `README.md` (PT-BR) e `README.en.md` (EN) equivalentes e com links cruzados na linha 1.
- **Skill Versionada:** Mantenha `skills/multi-ai-context-kit/SKILL.md` enxuta, alinhada aos 4 *Overlays* e sem paths/URLs pessoais.
- **Terminologia DevSecOps:** Utilize exclusivamente o termo completo com segurança integrada em todo texto, perfil e exemplo.
- **Teto Bonsai:** Mantenha este `AGENTS.md` e os exemplos instanciados em **≤ 75 linhas** (< 4 KB), sem piso artificial.
- **Orçamento de Sessão:** Mantenha todo modelo ou exemplo de `.context/STATE.md` estritamente abaixo de **60 linhas**.
- **Zero Symlinks:** Priorize `AGENTS.md` nativo na raiz e `@AGENTS.md` / `.gemini/settings.json` apenas como ponte opcional.
- **Pinning por SHA:** Pine toda GitHub Action com commit SHA de 40 caracteres (`@<sha> # vX.Y.Z`) verificado ao vivo no *Freshness Gate*.
- **State Locking Nativo:** Exija `use_lockfile = true` em exemplos de backend S3 do Terraform na AWS.
- **Higiene de Segredos:** Nunca versione `.env*`, chaves privadas, tokens, `*.tfstate*` ou arquivos de `.context/`.

## Fronteiras Arquiteturais

- Mantenha o Meta-Kit 100% autocontido em Markdown, sem exigir scripts externos de bootstrap nos projetos-alvo.
- Restrinja `scripts/validate_kit.py` à biblioteca padrão do Python 3.12+ (zero pacotes externos).
- Mantenha citações acadêmicas e fontes primárias apenas nos documentos educativos do Kit, nunca no `AGENTS.md` gerado em projetos-alvo.
- Preserve os marcadores HTML `validate:case-study-*` ao redor dos exemplos aferidos automaticamente no estudo de caso.
- Entregue alterações sempre via branch Conventional Commits (`feat/`, `fix/`, `docs/`, `chore/`, `refactor/`) e Pull Request.

## Autonomia Graduada por Risco

- **Executar direto (validando localmente):**
  - Correções de redação, clareza didática e sincronização bilíngue PT-BR ↔ EN.
  - Atualização de SHAs e versões estáveis verificadas em fontes oficiais (*Freshness Gate*).
  - Evolução de asserções determinísticas em `scripts/validate_kit.py`.
- **Alinhar antes com o humano:**
  - Alteração da arquitetura de Memória Dual (`docs/` permanente vs. `.context/` efêmero).
  - Adição, remoção ou reestruturação dos 4 *Stack Overlays* principais.
  - Mudança de visibilidade, licença ou governança de branches do repositório.

## Quality Gate Obrigatório

Rode e confirme saída limpa antes de cada commit ou abertura de Pull Request:

1. Validação automatizada (teto Bonsai, paridade estrutural PT-BR/EN, links, formato de SHA e governança/CI):
   `python3 scripts/validate_kit.py --scope all`
2. Conferência de árvore Git limpa e ausência de arquivos locais/sensíveis:
   `git status -sb && git diff --stat`
3. Template obrigatório no Pull Request: `.github/pull_request_template.md` (`Resumo`, `Arquivos`, `Validação`).

## Divulgação Progressiva (Quando Abrir Cada Arquivo)

- **Retomada ou troca local de IA:** leia `.context/STATE.md` e `.context/PLAN.md` caso existam no disco local.
- **Edição de templates, Overlays, prompts ou estudo de caso:** abra `kit-contexto-multi-ai-tools.md` e `kit-contexto-multi-ai-tools.en.md`.
- **Edição de documentação didática, diagramas Mermaid ou quickstart:** abra `README.md` e `README.en.md`.
- **Ajuste da skill reutilizável (Bootstrap/Handoff):** abra `skills/multi-ai-context-kit/SKILL.md`.
- **Ajuste de regras de validação automatizada:** abra `scripts/validate_kit.py`.
- **Abertura de Pull Request:** siga `.github/pull_request_template.md`.
