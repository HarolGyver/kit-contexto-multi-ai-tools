# Changelog

Todas as mudanças relevantes deste repositório são documentadas aqui.  
Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e versionamento semântico.

## [1.3.2] - 2026-12-22

### Adicionado
- Regra de **merge com `AGENTS.md` gerado por frameworks** (ex.: `create-next-app` com bloco `<!-- BEGIN:nextjs-agent-rules -->`) na skill `multi-ai-context-kit`, no Overlay Next.js e nos prompts de bootstrap (PT-BR e EN), evitando sobrescrita de docs da versão instalada e sombra por `CLAUDE.md`/`GEMINI.md` duplicado.

## [1.3.1] - 2026-12-22

### Segurança
- Adicionada regra de minimização de dados para IaC em repositórios públicos: `imports.tf` (com `!imports.tf.example`) incluído no `.gitignore` padrão e proibido versionar IDs reais ou nomes de repositórios privados em `*.example`.

## [1.3.0] - 2026-12-22

### Alterado
- `.context/STATE.md` e `.context/PLAN.md` passam a ser **versionados no Git** (enviados no `git push` para o GitHub) e **atualizados após cada solicitação concluída**, garantindo portabilidade imediata entre agentes e máquinas.
- Removido `.context/` do `.gitignore` padrão e reforçado o aviso DevSecOps para nunca gravar segredos, tokens, PII ou caminhos locais sensíveis em `.context/`.
- `scripts/validate_kit.py` atualizado para garantir que `.context/` permaneça rastreável no Git.

## [1.2.0] - 2026-12-21

### Adicionado
- Bootstrap de governança para repositórios públicos (`LICENSE`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `.github/pull_request_template.md`) e workflow mínimo `.github/workflows/ci.yml` da stack adicionado à skill `multi-ai-context-kit` e aos prompts de bootstrap (PT-BR e EN).

## [1.1.0] - 2026-12-21

### Adicionado
- Workflow de CI/CD `.github/workflows/validate.yml` executando `scripts/validate_kit.py --scope all` com Actions pinadas por commit SHA completo.
- Arquivos de governança: `LICENSE` (MIT), `CONTRIBUTING.md`, `SECURITY.md` e `CHANGELOG.md`.
- Validação automatizada contra placeholders vazios nos exemplos do estudo de caso (`case-study-agents` e `case-study-state`).

### Alterado
- Teto Bonsai simplificado para **≤ 75 linhas** (`< 4 KB`) sem piso artificial de 45 linhas.
- Removida URL pessoal de repositório em `skills/multi-ai-context-kit/SKILL.md`.
- Linguagem ajustada para distinguir **paridade estrutural** e **formato de SHA** (automatizados no script) de **paridade semântica** e **verificação ao vivo de SHAs** (etapas do *Freshness Gate*).
- Adicionado aviso explícito de redação/remoção de segredos e detalhes locais antes de compartilhar `.context/STATE.md` em PRs/issues.
- Delimitadas as afirmações sobre o estudo ETH Zurich (`arXiv:2602.11988`) aos cenários avaliados no artigo.

## [1.0.0] - 2026-12-21

### Adicionado
- Meta-Kit Adaptativo bilíngue (PT-BR e EN) com 4 *Stack Overlays* (Java, Node.js, Next.js/Vercel e DevSecOps/AWS).
- Estudo de caso `billing-api`, `README.md` / `README.en.md` educativos, `AGENTS.md` (*dogfooding*), `scripts/validate_kit.py` e skill versionada `skills/multi-ai-context-kit/SKILL.md`.
