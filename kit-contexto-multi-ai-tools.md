# 🇧🇷 **Português (BR)** | 🇺🇸 [English](./kit-contexto-multi-ai-tools.en.md)

## Meta-Kit Adaptativo de Contexto Multi-IA (Full-Stack & DevSecOps)

Blueprint mestre e estudo de caso completo para inicializar, enriquecer e operar projetos de software e infraestrutura entre **Google Antigravity**, **Claude Code**, **OpenAI Codex** e **OpenCode** (com suporte estendido a Gemini CLI, Qwen Code e Kimi CLI) na mesma máquina local, **sem symlinks**, **sem inchaço de tokens (*context bloat*)** e **sem sujar o histórico Git**.

> **Como usar este documento:** Aponte seu agente de IA ativo para este arquivo ao criar ou assumir um repositório usando o **Prompt de Bootstrap Inteligente (Seção 5.1)**. O próprio agente lerá as regras abaixo, combinará os perfis da sua stack (Java, Node.js, Next.js/Vercel e/ou DevSecOps Cloud) e gerará todos os arquivos do novo projeto já redigidos e calibrados.

---

## 1. Fundamentos de Engenharia de Contexto e Matriz Multi-IA (Sem Symlinks)

### 1.1 Por que modelos tradicionais de contexto falham na prática

A literatura empírica e as especificações oficiais de 2025–2026 convergiram em quatro conclusões fundamentais para engenharia assistida por múltiplos agentes:

1. **O Paradoxo do *Context Bloat* (ETH Zurich, 2026 — `arXiv:2602.11988`):** O estudo *"Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"* demonstrou que arquivos de contexto extensos ou gerados sem curadoria **aumentam o custo de tokens em mais de 20%** e **reduzem a taxa de conclusão correta**. Quando o arquivo repete o que o agente descobre sozinho (`src/`, `tests/`, scripts triviais em `package.json` ou `pom.xml`), ocorre diluição de atenção e excesso de obediência (*over-obedience*).
2. **A Regra do Bonsai (Apenas o Não-Óbvio):** Um `AGENTS.md` de alta performance respeita o teto de **≤ 75 linhas** (< 4 KB), sem piso artificial — projetos simples podem ter 20–35 linhas. Ele registra exclusivamente **invariantes de negócio**, **fronteiras entre camadas**, **guardrails DevSecOps**, **comandos com flags/wrappers específicos** e **ponteiros condicionais**.
3. **Divulgação Progressiva (*Progressive Disclosure*) e *Context Pointers*:** Detalhes arquiteturais profundos, histórico de decisões (ADRs) e glossário de domínio não devem ser carregados em todo turno. Eles ficam em `docs/` e são abertos pelo agente **apenas quando o gatilho explícito do ponteiro dispara**.
4. **Formulação Positiva (*Positive Framing*) e Autonomia Graduada:** Listas longas de proibições vagas ativam o comportamento proibido na janela de atenção, e travas globais (*"resuma em 3 linhas e aguarde confirmação antes de editar"*) paralisam subagentes e fluxos autônomos. Define-se o comportamento esperado positivamente, reservando pausas obrigatórias apenas para operações destrutivas ou de alto risco.

### 1.2 Matriz Oficial de Carregamento Nativo (Verificada em 2026)

| Ferramenta | Lê `AGENTS.md` nativamente? | Comportamento na presença de `CLAUDE.md` / `GEMINI.md` | Limites Técnicos e Leitura de `.context/` |
| :--- | :--- | :--- | :--- |
| **Google Antigravity** | **Sim** (da pasta atual até a raiz `.git`) | Carrega `AGENTS.md` e `GEMINI.md` cumulativamente. `@AGENTS.md` funciona como referência canônica **sem duplicar *inlining*** (apenas `@[label](path)` faz *inlining*). | Limite de **24 KB** por arquivo e orçamento de **20.000 tokens** para regras. Ferramenta `read_file` lê `.context/STATE.md` mesmo listado no `.gitignore`. |
| **Claude Code** | **Sim**, quando **não existe** `CLAUDE.md` | Se `CLAUDE.md` existir, ignora `AGENTS.md` a menos que `CLAUDE.md` contenha a diretiva `@AGENTS.md` (*inlining* determinístico no boot, até 4 níveis). | **Não lê** diretório `.agents/`. `respectGitignore: true` afeta apenas o autocomplete interativo `@`, permitindo leitura direta via tool `Read` em `.context/STATE.md`. |
| **OpenAI Codex** | **Sim** (concatena da raiz `.git` até o CWD) | Ignora `CLAUDE.md` por padrão quando `AGENTS.md` está presente (`project_doc_fallback_filenames = []`). | Orçamento cumulativo `project_doc_max_bytes` de **32 KiB** (truncado em bytes). Leitura local normal de `.context/`. |
| **OpenCode** | **Sim** (`discoverUp` até a raiz do projeto) | `AGENTS.md` sempre tem precedência sobre `CLAUDE.md` no mesmo diretório (`readFirst(["AGENTS.md", "CLAUDE.md"])`), sem jamais duplicar. | Suporta array complementar `instructions` em `opencode.jsonc`. Tool `read` acessa `.context/STATE.md` diretamente. |
| **Gemini CLI** *(opcional)* | Via `.gemini/settings.json` (`context.fileName`) | Busca `GEMINI.md` por padrão; suporta `@./AGENTS.md` para *inlining* no carregamento sem symlinks. | `@arquivo` filtra itens do `.gitignore`; acesse `.context/STATE.md` via leitura direta de arquivo/shell. |
| **Qwen Code / Kimi CLI** *(opcional)* | **Sim** (versões atuais / `${KIMI_AGENTS_MD}`) | Versões legadas do Qwen suportam `@AGENTS.md` isolado em `QWEN.md`. | Carregamento estático na inicialização da sessão. |

### 1.3 Padrão Raiz Limpa vs. Ponte Nativa `@AGENTS.md` (Zero Symlinks)

- **Padrão Recomendado (Raiz Ultra-Limpa):** Mantenha **apenas `AGENTS.md`** na raiz do projeto. **Antigravity, Claude Code, OpenAI Codex, OpenCode, Qwen Code e Kimi CLI** carregam `AGENTS.md` automaticamente com zero arquivos redundantes e zero risco de quebra de symlinks em Windows/macOS/Linux.
- **Compatibilidade Estendida Opcional (Sem Symlinks e Sem Prosa):** Nunca escreva texto em prosa pedindo *"Leia o arquivo AGENTS.md"* em arquivos auxiliares (isso desperdiça uma chamada extra da ferramenta `Read` em toda sessão). Se precisar suportar **Gemini CLI** ou um ambiente **Claude Code** com overrides exclusivos:
  - Opção para Gemini CLI sem arquivo extra na raiz (`.gemini/settings.json`):

    ```json
    {
      "context": {
        "fileName": ["AGENTS.md", "GEMINI.md"]
      }
    }
    ```

  - Ou arquivo-ponteiro nativo (`CLAUDE.md` ou `GEMINI.md`) usando diretiva de *inlining* no carregamento:

    ```markdown
    @AGENTS.md
    ```

---

## 2. Arquitetura de Memória Dual do Projeto Instanciado

Em fluxos locais onde todas as ferramentas de IA operam sobre a **mesma máquina e pasta**, o sistema de arquivos local já transfere o estado instantaneamente entre sessões. Por isso, este kit divide a memória em duas camadas físicas:

```text
seu-projeto/
├── AGENTS.md                 # [GIT] Núcleo Bonsai (≤ 75 linhas, < 4 KB) adaptado à stack real do projeto
├── .gitignore                # [GIT] Bloqueia segredos (.env*), chaves, CLAUDE.local.md e *.tfstate* (mantém .context/)
├── .github/                  # [GIT] Template de PR + workflow mínimo de CI rodando o Quality Gate da stack
├── LICENSE / SECURITY.md     # [GIT] Governança padrão para repositórios públicos (+ CONTRIBUTING.md, CHANGELOG.md)
├── docs/                     # [GIT] Memória ESTRUTURAL — evolui com o produto e sobe via PR para main
│   ├── ARCHITECTURE.md       # Fronteiras entre módulos, integrações, variáveis exigidas e SLOs/custos
│   ├── DECISIONS.md          # ADRs enxutos (append-only) + Armadilhas Conhecidas (Landmines)
│   └── GLOSSARY.md           # Vocabulário canônico do domínio (criado sob demanda, sem código)
└── .context/                 # [GIT] Memória OPERACIONAL — atualizada após cada solicitação e enviada no push
    ├── STATE.md              # Fotografia exata da sessão atual (< 60 linhas, sobrescrito a cada solicitação)
    └── PLAN.md               # Checklist tático da branch/entrega em andamento
```

### Orçamentos e Regras de Ouro da Estrutura

1. **`AGENTS.md` (≤ 75 linhas, < 4 KB):** Carregado em 100% dos turnos. Zero descrições óbvias de pastas, zero citações acadêmicas e zero regras de tecnologias ausentes no repositório.
2. **`docs/` (Versionado no Git):** Sobe nos Pull Requests e enriquece a `main` permanentemente. Lido pelos agentes **sob demanda** através dos gatilhos definidos no `AGENTS.md`.
3. **`.context/` (Versionado no Git):** Atualizado **ao final de cada solicitação concluída** e enviado no `git push` para o GitHub. Assim, qualquer máquina ou agente que fizer `clone`/`pull` já recebe `STATE.md` e `PLAN.md` em dia. **Regra DevSecOps:** nunca grave segredos, tokens, dados pessoais ou caminhos absolutos locais em `.context/`.
4. **Nota para Monorepos:** Se um repositório simples crescer para monorepo (`apps/web`, `services/api`), mantenha invariantes globais no `AGENTS.md` raiz e crie um `AGENTS.md` local (< 40 linhas) apenas no subpacote que exigir comandos próprios.

---

## 3. Modelos-Base Universais (Núcleo Bonsai)

### 3.1 Modelo `AGENTS.md` (Raiz do Projeto)

```markdown
# AGENTS.md

## Contexto do Projeto
[1–2 linhas objetivas: qual problema de negócio este sistema resolve, quem consome e qual a stack principal.]

## Invariantes Inegociáveis
- Idioma: responda e documente em português (PT-BR); mantenha código, identificadores, flags e mensagens de commit (Conventional Commits) em inglês.
- Escopo cirúrgico: implemente a menor mudança verificável que resolve o requisito, preservando contratos existentes.
- [Inserir 3 a 5 invariantes críticas de domínio e dos Stack Overlays selecionados na Seção 4.]
- Higiene DevSecOps: nunca exponha segredos, tokens, PII, chaves privadas ou `.env` em código, logs, testes, imagens Docker ou commits.

## Fronteiras Arquiteturais
- [Inserir 2 a 4 regras de dependência entre camadas/módulos e pastas protegidas da stack — ex.: domínio isolado de infraestrutura, migrations imutáveis após merge.]

## Autonomia Graduada por Risco
- **Executar direto (validando no Quality Gate):** implementação de features escopadas, correções de bugs, refatorações locais, testes automatizados e ajustes de documentação.
- **Alinhar antes com o humano:** migrations destrutivas de banco, quebra de contrato público de API, alteração de autenticação/autorização/IAM, adição de novas dependências externas ou mudanças em recursos produtivos/cloud.

## Quality Gate e Comandos Exatos
Execute e confirme saída limpa antes de abrir Pull Request:
- Setup / Dependências: `[comando exato com lockfile estrito]`
- Lint & Typecheck / Validação estática: `[comando exato com flags]`
- Testes automatizados: `[comando exato unitário/integração]`
- Segurança / Build / IaC check: `[comando DevSecOps + build de produção]`

## Divulgação Progressiva (Gatilhos de Leitura)
- **Ao iniciar sessão ou retomar trabalho em andamento:** leia `.context/STATE.md` e `.context/PLAN.md` (se existirem) e confira `git status -sb`.
- **Ao criar módulos, cruzar fronteiras entre camadas ou integrar serviços externos:** leia `docs/ARCHITECTURE.md`.
- **Ao enfrentar escolha arquitetural não-óbvia ou comportamento inesperado:** consulte `docs/DECISIONS.md` (verifique *Armadilhas Conhecidas*).
- **Ao nomear entidades, eventos, tabelas ou endpoints de negócio:** siga os termos canônicos de `docs/GLOSSARY.md`.
- **Ao concluir cada solicitação do usuário ou trocar de ferramenta de IA:** atualize `.context/STATE.md` (< 60 linhas, sem segredos nem caminhos locais) e `.context/PLAN.md` e inclua-os no `git push`.
```

### 3.2 Modelo `docs/ARCHITECTURE.md`

```markdown
# Arquitetura do Sistema

## Visão Geral e Fluxo Principal
[Um parágrafo objetivo explicando entrada, processamento, persistência e saída principal.]

## Fronteiras e Regras de Dependência
| Camada / Módulo | Responsabilidade Única | Pode Importar De | Proibido Importar De |
| :--- | :--- | :--- | :--- |
| `[ex.: domain/]` | Regras e entidades puras de negócio | Biblioteca padrão | `infra/`, `api/`, frameworks externos |
| `[ex.: app/]` | Casos de uso e orquestração transacional | `domain/` | Adaptadores HTTP/CLI diretos |
| `[ex.: infra/]` | Banco, mensageria, clientes externos, cloud | `domain/`, `app/` | — |

## Integrações Externas e Variáveis Exigidas (Somente Nomes)
- `[Serviço Externo]` — Finalidade, mecanismo de autenticação (ex.: OIDC / JWT), timeout/retry padrão e variáveis esperadas (`SERVICE_URL`, `SERVICE_AUDIENCE`).

## Restrições Operacionais, Segurança e FinOps
- [SLOs de latência, limites de conexão/memória serverless, isolamento multi-tenant, criptografia KMS e guardrails de custo AWS.]
```

### 3.3 Modelo `docs/DECISIONS.md` (ADRs Enxutos + Armadilhas)

> **Critério triplo de registro:** Adicione uma decisão **somente** quando ela for **(1) difícil de reverter**, **(2) surpreendente sem contexto** e **(3) fruto de trade-off real**. Histórico *append-only*: se mudar, marque a anterior como `Substituída por ADR-XXX`.

```markdown
# Decisões Arquiteturais e Armadilhas Conhecidas

## Armadilhas Conhecidas (Landmines)
- **[Componente / Integração]:** [Comportamento não-óbvio que quebra em produção ou testes e como contornar.]

---

## ADR-001 — YYYY-MM-DD — [Título curto da decisão]
- **Status:** Ativa
- **Contexto:** [Problema técnico, segurança ou restrição de negócio em 1–2 frases.]
- **Decisão:** [Escolha adotada.]
- **Alternativa descartada:** [Opção considerada e motivo objetivo da rejeição.]
- **Consequência:** [Ganho obtido e trade-off assumido.]
```

### 3.4 Modelo `docs/GLOSSARY.md` (Criado Sob Demanda)

> Contém **exclusivamente vocabulário de negócio** (zero nomes de tabelas SQL, frameworks ou detalhes de infraestrutura). Evita que diferentes IAs criem termos concorrentes no código.

```markdown
# Glossário do Domínio (Linguagem Ubíqua)

| Termo Canônico | Definição Estrita de Negócio | Sinônimos Evitados no Código |
| :--- | :--- | :--- |
| `[Ex.: Organization]` | Pessoa jurídica contratante e unidade raiz de isolamento de dados. | `Account`, `Company`, `Client` |
```

### 3.5 Modelos Operacionais `.context/STATE.md` e `.context/PLAN.md` (Versionados no Git)

**`.context/STATE.md` (Atualizar após cada solicitação concluída — manter abaixo de 60 linhas e sem segredos/paths locais):**

```markdown
# Estado Operacional da Sessão

Atualizado em: YYYY-MM-DD HH:MM
Ferramenta anterior: [Antigravity | Claude Code | Codex | OpenCode]
Branch ativa: `feat/nome-da-entrega`
Base / Último commit: `hash — mensagem`

## Objetivo da Entrega Atual
[Uma frase clara e verificável.]

## Estado Verificado Agora
- Concluído: [arquivos/comportamentos já validados]
- Em edição: [arquivo:linha ou módulo exato onde parou]

## Bloqueios ou Falhas Abertas
- Comando executado: `[comando exato]`
- Erro literal: `[mensagem curta e precisa]`
- Hipótese técnica: [causa provável identificada]

## Próxima Ação Exata
1. [Ação cirúrgica seguinte]
2. [Comando exato para comprovar correção]

## Fora de Escopo Nesta Sessão
- [O que não alterar agora para evitar deriva]
```

**`.context/PLAN.md`:**

```markdown
# Plano Tático da Branch

## Em Andamento
- [ ] [Tarefa atômica atual + critério de verificação]

## Próximos Passos
- [ ] [Implementação ou ajuste seguinte]
- [ ] [Executar Quality Gate completo + revisão DevSecOps antes do PR]

## Concluídos
- [x] [Tarefa finalizada e comprovada por teste]
```

### 3.6 Bloco Obrigatório `.gitignore` (Higiene DevSecOps)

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

## 4. Catálogo de Stack Overlays Combináveis

Ao inicializar um projeto, o agente seleciona apenas o(s) perfil(is) correspondente(s) à stack real e injeta suas regras no `AGENTS.md` e no `docs/ARCHITECTURE.md`.

### 4.1 Overlay Java Backend (Spring Boot / Quarkus)

- **Invariantes para `AGENTS.md`:**
  - Use sempre o wrapper versionado (`./mvnw` ou `./gradlew`) compatível com Java 21/25 LTS; nunca invoque binários globais sem wrapper.
  - Separe estritamente entidades de persistência JPA de contratos externos usando `record` imutáveis para Request/Response DTOs com Bean Validation (`@Valid`).
  - Represente valores monetários exclusivamente com `BigDecimal` e `RoundingMode` explícito (nunca `double`/`float`).
  - Gerencie schema exclusivamente via migrations versionadas (Flyway ou Liquibase); mantenha `spring.jpa.hibernate.ddl-auto=validate` e trate migrations já mergeadas como imutáveis.
  - Demarque `@Transactional` na camada de serviço/caso de uso (usando `readOnly = true` em consultas) e evite lazy-loading fora de transação (`open-in-view: false`).
- **Fronteiras & Segurança:** Controllers cuidam apenas de transporte HTTP e autorização (`@PreAuthorize` / filtros JWT OIDC); regras de negócio residem no domínio/serviços sem acoplamento a `HttpServletRequest`.
- **Quality Gate sugerido:** `./mvnw spotless:check test verify` (ou `./gradlew check`), cobrindo testes unitários JUnit 5 e integração real com Testcontainers.

### 4.2 Overlay Node.js Backend e APIs (TypeScript / NestJS / Fastify)

- **Invariantes para `AGENTS.md`:**
  - Opere em Node.js 22/24 LTS com TypeScript `strict: true` (`noImplicitAny`, `strictNullChecks`); tipe fronteiras explicitamente em vez de usar `any` ou casts inseguros (`as unknown as T`).
  - Valide e sanitize 100% dos payloads HTTP, query params, filas e variáveis de ambiente na inicialização usando schemas determinísticos (Zod, TypeBox ou `class-validator` com `whitelist: true` e `forbidNonWhitelisted: true`).
  - Defina `AbortSignal` / `timeout` explícito e política controlada de retry/backoff em toda chamada HTTP ou SDK externo.
  - Execute acesso a dados exclusivamente com queries parametrizadas e migrations versionadas do ORM (Prisma / Drizzle / TypeORM); instale pacotes respeitando o lockfile (`npm ci` ou `pnpm install --frozen-lockfile`).
- **Fronteiras & Segurança:** Camada de domínio não importa objetos HTTP (`req`/`res`), drivers de banco nem variáveis `process.env` diretamente (use módulo central tipado de configuração). Erros retornam formato padronizado (RFC 9457 Problem Details) sem vazar stack traces internos.
- **Quality Gate sugerido:** `pnpm lint && pnpm typecheck && pnpm test && pnpm build` (onde `typecheck` executa `tsc --noEmit`).

### 4.3 Overlay Next.js, Frontend e Serverless (Vercel)

- **Invariantes para `AGENTS.md`:**
  - Adote React Server Components por padrão no App Router; adicione `'use client'` apenas nas folhas interativas da árvore de UI para minimizar bundle JS enviado ao navegador.
  - Variáveis `NEXT_PUBLIC_*` são públicas no bundle cliente: segredos, chaves de API internas e strings de banco vivem exclusivamente no servidor (validados com `server-only`).
  - Trate toda Server Action e Route Handler como endpoint HTTP público hostil: autentique a sessão e valide o input com Zod dentro da própria função antes de mutar dados.
  - Elimine *waterfalls* de rede iniciando buscas independentes em paralelo (`Promise.all`) e utilize connection pooling compatível com runtime serverless/edge ao acessar bancos relacionais.
  - Garanta HTML semântico, navegação completa por teclado, contraste acessível e estabilidade visual (Core Web Vitals: LCP, INP, CLS).
- **Fronteiras & Segurança:** Componentes de UI nunca acessam banco diretamente; mutações server-side invalidam cache de forma explícita (`revalidatePath`/`revalidateTag`) e aplicam headers CSP/CSRF adequados.
- **Quality Gate sugerido:** `pnpm lint && pnpm tsc --noEmit && pnpm test && pnpm build`.
- **Merge com `AGENTS.md` do framework:** se o CLI (ex.: `create-next-app`) já tiver gerado um `AGENTS.md` com bloco gerenciado (como `<!-- BEGIN:nextjs-agent-rules -->`), **preserve esse bloco intacto** e faça merge apenas do que o framework não cobre (negócio, DevSecOps, autonomia e ponteiros `docs/` + `.context/`). Se o CLI criar também `CLAUDE.md`/`GEMINI.md`, reduza-o a `@AGENTS.md` para não sombrear o `AGENTS.md`.

### 4.4 Overlay DevSecOps, Containers, Kubernetes, Terraform e AWS

- **Invariantes para `AGENTS.md`:**
  - **Containers (Docker):** Inicie todo `Dockerfile` com `# syntax=docker/dockerfile:1`, use multi-stage builds com imagens base slim/distroless pinadas, cache BuildKit, `.dockerignore` restritivo (excluindo `.git`, `.env*`, `.context/`, `*.pem`, `*tfstate*`) e execução obrigatória com `USER` não-root + `HEALTHCHECK`.
  - **Kubernetes:** Defina `resources.requests` e `resources.limits`, `readinessProbe`/`livenessProbe`, `securityContext` endurecido (`runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `capabilities.drop: ["ALL"]`), RBAC mínimo por workload e zero Secrets em texto plano no Git.
  - **Terraform & AWS:** Configure state remoto em S3 criptografado com lock nativo (`use_lockfile = true`), trave versões de Terraform e providers (`versions.tf` + `.terraform.lock.hcl`), aplique IAM *least-privilege* sem curingas `*` amplos, autentique pipelines via **OIDC** (zero chaves estáticas `AWS_ACCESS_KEY_ID`), inclua tags obrigatórias de governança/FinOps (`Environment`, `Service`, `ManagedBy`) e mantenha `imports.tf` / `*.tfvars` reais fora do Git (em repos públicos, use apenas `*.example` fictícios, sem IDs reais nem nomes de repos privados).
  - **CI/CD (GitHub Actions DevSecOps):** Pine toda action de terceiros pelo **commit SHA completo de 40 caracteres** acompanhado de comentário da tag (`@<sha> # vX.Y.Z`), declare `permissions:` mínimas por job (`contents: read` por padrão) e passe entradas de eventos não confiáveis via `env:` entre aspas.
- **Padrão de Referência Verificado (Terraform Backend S3 + GitHub Actions DevSecOps):**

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

- **Quality Gate sugerido:** `gitleaks git --pre-commit --staged && hadolint Dockerfile && terraform fmt -check -recursive && terraform validate && tflint --recursive && trivy config --severity HIGH,CRITICAL .`

### 4.5 Regra de Composição Híbrida (App + DevSecOps)

Quando um repositório combina código de aplicação e infraestrutura (ex.: **API Java + Docker + Terraform AWS**, ou **Next.js + Docker + GitHub Actions**):

1. **Fusão Enxuta no `AGENTS.md`:** Selecione apenas as **3 a 4 invariantes mais críticas da stack da aplicação** + as **3 a 4 invariantes DevSecOps dos artefatos realmente presentes no repositório** (ex.: não inclua regras de Kubernetes se o deploy for AWS ECS ou Vercel serverless).
2. **Teto Inegociável de 75 Linhas:** Se a combinação ultrapassar 75 linhas, mova matrizes detalhadas de módulos, topologia de rede VPC/IAM e políticas de cache para `docs/ARCHITECTURE.md`, mantendo no `AGENTS.md` apenas os invariantes comportamentais e o comando unificado do *Quality Gate*.

---

## 5. Protocolos Operacionais Fluidos (Prompts Prontos)

### 5.1 Prompt de Bootstrap Inteligente (Iniciar Projeto Novo ou Adotar em Existente)

Copie e envie na ferramenta de IA que estiver aberta (Antigravity, Claude Code, Codex ou OpenCode):

```text
Leia o Meta-Kit em /caminho/para/kit-contexto-multi-ai-tools/kit-contexto-multi-ai-tools.md e inicialize a engenharia de contexto deste repositório para a seguinte especificação:
- Objetivo do sistema: [descreva em 1-2 frases]
- Stack e infraestrutura: [ex.: Java 21 Spring Boot + PostgreSQL + Docker + Terraform AWS]

Regras obrigatórias de geração:
1. Antes de fixar versões, imagens base ou GitHub Actions, verifique as releases estáveis atuais em fontes oficiais (Freshness Gate).
2. Crie apenas `AGENTS.md` na raiz (sem symlinks) — se um CLI de framework já tiver criado `AGENTS.md`, **preserve o bloco gerenciado do framework e faça merge** sem duplicar regras (e reduza eventual `CLAUDE.md`/`GEMINI.md` gerado a `@AGENTS.md`). Mescle somente os Stack Overlays aplicáveis à nossa stack real e mantenha o resultado final em **≤ 75 linhas** (< 4 KB), sem piso artificial, sem citações acadêmicas e sem placeholders vazios.
3. Crie `docs/ARCHITECTURE.md` adaptado à nossa arquitetura, `docs/DECISIONS.md` apenas se já houver decisão arquitetural inicial real, e `docs/GLOSSARY.md` se houver termos centrais de domínio.
4. Configure `.gitignore` com higiene DevSecOps (mantendo `.context/` **versionado** para subir no push, e ignorando `.env*`, `CLAUDE.local.md`, chaves e `*.tfstate*`) e inicialize `.context/STATE.md` (< 60 linhas, sem segredos) e `.context/PLAN.md` com o plano da primeira entrega.
5. Para repositórios públicos, crie também a governança padrão (`LICENSE` MIT, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `.github/pull_request_template.md`) e um workflow mínimo `.github/workflows/ci.yml` executando o Quality Gate real da stack com `permissions: contents: read` e Actions pinadas por commit SHA de 40 caracteres verificados ao vivo.
```

### 5.2 Protocolo de Atualização Contínua e Troca de Ferramenta (Versionado no Git)

**Regra padrão (ao concluir cada solicitação):**

```text
Após concluir a solicitação, atualize `.context/STATE.md` (< 60 linhas) com objetivo, estado verificado, erro literal (se houver, com o comando que o reproduz) e próxima ação exata; atualize `.context/PLAN.md` marcando o que já foi validado; e registre em `docs/DECISIONS.md` apenas se tomamos alguma decisão difícil de reverter. Nunca grave segredos, tokens ou caminhos pessoais em `.context/`. Inclua `.context/` no commit e no push para o GitHub.
```

**Ao abrir a Ferramenta B na mesma pasta:**

```text
Retome o trabalho lendo `.context/STATE.md`, `.context/PLAN.md` e `git status -sb`.
Continue diretamente a próxima ação exata definida em `.context/STATE.md` — só pare para perguntar se encontrar divergência entre o estado real do código e o `STATE.md`, ou se o passo exigir decisão de alto risco listada no `AGENTS.md`.
```

### 5.3 Fluxo de Entrega Limpa no GitHub (Branch → Quality Gate → PR → Squash & Merge)

1. Trabalhe sempre em branch dedicada com prefixo Conventional Commits (`feat/`, `fix/`, `refactor/`, `chore/`, `docs/`).
2. Rode o **Quality Gate completo** listado no `AGENTS.md` do projeto + varredura contra segredos.
3. Confirme com `git status -sb` e `git diff --stat` que nenhum segredo, `.env*` ou arquivo temporário entrou no stage, e inclua `.context/STATE.md` e `.context/PLAN.md` atualizados (evite `git add .` cego).
4. Envie a branch (`git push -u origin <branch>`), abra o Pull Request estruturado (`Resumo`, `Arquivos / Componentes impactados`, `Validação`), aguarde checks verdes e finalize com `gh pr merge --squash --delete-branch`, sincronizando a `main` local e limpando `.context/STATE.md` para o próximo ciclo.

---

## 6. Estudo de Caso Completo e Fontes Primárias Verificadas

### 6.1 Diagnóstico Comparativo: Modelo Antigo vs. Meta-Kit Adaptativo DevSecOps

| Dimensão | Rascunho Original Estático | Meta-Kit Adaptativo DevSecOps | Impacto Real no Dia a Dia |
| :--- | :--- | :--- | :--- |
| **Interoperabilidade** | Symlinks (`ln -s`) ou texto em prosa (*"Leia AGENTS.md"*) | `AGENTS.md` nativo nas 4 IAs + `@AGENTS.md` opcional sem symlinks | Zero chamadas extras da tool `Read`, multiplataforma e zero duplicação de prompt. |
| **Consumo de Tokens** | Mapa óbvio (`src/`, `tests/`) + scripts redundantes | Regra do Bonsai (≤ 75 linhas só com regras não-óbvias) | Mitiga o risco de inflação de tokens (>20% observados nos cenários do estudo `arXiv:2602.11988`). |
| **Fluidez e Autonomia** | Trava fixa: *"resuma em 3 linhas e aguarde confirmação"* | Autonomia graduada por risco | Subagentes e tarefas claras fluem sem interrupção; operações críticas continuam protegidas. |
| **Higiene Git e PRs** | Commits `wip:` manuais só na troca de IA | Memória Dual versionada (`docs/` estrutural + `.context/` operacional) | Estado atualizado após cada solicitação e sempre sincronizado no GitHub (sem segredos). |
| **Profundidade de Stack** | Esqueleto genérico único com `[comando]` | 4 *Stack Overlays* combináveis (Java, Node, Next, DevSecOps) | O projeto já nasce com regras reais de transações, serverless, IAM OIDC e containers. |
| **Consistência de Domínio** | Ausente (cada IA nomeia entidades de um jeito) | `docs/GLOSSARY.md` + `docs/DECISIONS.md` com *Armadilhas* | Linguagem ubíqua preservada entre sessões de Claude Code, Antigravity, Codex e OpenCode. |
| **Postura DevSecOps** | Apenas alerta genérico sobre `.env` | Pinning SHA em CI, S3 native lock, non-root Docker, scanners IaC/CVE | Prevenção ativa de vulnerabilidades de supply-chain, IAM permissivo e drift de estado. |

### 6.2 Simulação Ponta a Ponta: Microsserviço `billing-api` (Java 21 + Docker + Terraform AWS)

**Cenário:** Criação e evolução de uma API crítica de cobrança multi-tenant em **Java 21 + Spring Boot + PostgreSQL**, empacotada em **Docker** e provisionada em **AWS ECS/RDS via Terraform**, alternando entre **Antigravity → Claude Code → OpenCode / Codex** na mesma máquina local.

#### Etapa 1 — Bootstrap no Antigravity (Fusão Overlay Java + Overlay DevSecOps)

Ao rodar o Prompt de Bootstrap (Seção 5.1), o Antigravity gera o `AGENTS.md` cirúrgico abaixo (exatas **46 linhas**, zero código morto):

<!-- validate:case-study-agents-start -->
```markdown
# AGENTS.md

## Contexto do Projeto
API multi-tenant de faturamento e liquidação idempotente (`billing-api`) para clientes B2B SaaS.
Stack: Java 21 LTS, Spring Boot 4.2, PostgreSQL 17 (Flyway), Docker multi-stage e Terraform 1.17 na AWS (ECS Fargate + RDS).

## Invariantes Inegociáveis
- **Idioma:** responda e documente em PT-BR; mantenha código, schemas SQL, recursos Terraform e commits em inglês.
- **Precisão financeira:** represente valores monetários exclusivamente com `BigDecimal` (`scale = 4`, `RoundingMode.HALF_UP`).
- **Isolamento multi-tenant:** filtre toda query, evento e chave de cache por `organization_id` extraído do JWT validado.
- **Idempotência contábil:** mutações em `ledger_entries` são *append-only* (estornos geram contra-lançamento) e exigem `Idempotency-Key`.
- **Migrations e JPA:** gerencie schema apenas via Flyway (`ddl-auto=validate`, `open-in-view=false`) e `@Transactional` nos casos de uso.
- **Containers DevSecOps:** `Dockerfile` `# syntax=docker/dockerfile:1` multi-stage com JRE slim/distroless, `USER` não-root e `HEALTHCHECK`.
- **Cloud & IaC DevSecOps:** Terraform com backend S3 `use_lockfile = true`, KMS ativo, IAM *least-privilege* e tags FinOps obrigatórias.
- **Supply Chain CI/CD:** autentique na AWS exclusivamente via OIDC e pine GitHub Actions por commit SHA completo de 40 caracteres.
- **Higiene de segredos:** nunca exponha credenciais, chaves KMS, tokens ou PII em logs, testes, `.tfvars` commitados ou imagens.

## Fronteiras Arquiteturais
- `src/main/java/.../domain/` permanece puro: não importa Spring Web, anotações HTTP, entidades JPA diretas nem SDKs da AWS.
- Controllers REST recebem e retornam exclusivamente `record` DTOs imutáveis validados com `@Valid` (nunca entidades JPA).
- Migrations Flyway já presentes na `main` são imutáveis; qualquer ajuste estrutural exige uma nova migration sequencial.
- Políticas IAM base em `infra/iam/` e chaves KMS em `infra/kms/` são fronteiras protegidas contra alteração lateral.

## Autonomia Graduada por Risco
- **Executar direto (validando no Quality Gate):**
  - Implementação de casos de uso, regras de domínio, testes JUnit 5/Testcontainers e correções locais.
- **Alinhar antes com o humano:**
  - Migrations SQL destrutivas (`DROP`/`ALTER` incompatível) ou mudança no contrato OpenAPI público `/v1/charges`.
  - Alterações em políticas IAM, criptografia KMS, topologia RDS/VPC ou adição de novas dependências no `pom.xml`.

## Quality Gate e Comandos Exatos
Use sempre o wrapper `./mvnw` e confirme saída limpa antes de abrir Pull Request:
1. Formatação e análise estática Java:
   `./mvnw spotless:check checkstyle:check`
2. Testes unitários e integração real (Testcontainers PostgreSQL 17):
   `./mvnw verify`
3. Verificação DevSecOps (Segredos, Container e Terraform AWS):
   `gitleaks git --pre-commit --staged && hadolint Dockerfile`
   `terraform -chdir=infra fmt -check -recursive && terraform -chdir=infra validate && trivy config --severity HIGH,CRITICAL .`

## Divulgação Progressiva (Gatilhos de Leitura)
- **Início ou retomada de sessão:** leia `.context/STATE.md` e `.context/PLAN.md` (se existirem) + `git status -sb`.
- **Novos módulos, mensageria SQS ou topologia ECS/RDS:** abra `docs/ARCHITECTURE.md`.
- **Lock de concorrência, idempotência ou armadilhas PostgreSQL/AWS:** consulte `docs/DECISIONS.md`.
- **Nomenclatura de entidades financeiras e ciclo de cobrança:** siga `docs/GLOSSARY.md`.
- **Ao concluir cada solicitação ou trocar de IA:** atualize `.context/STATE.md` (< 60 linhas, sem segredos) e `.context/PLAN.md`.
```
<!-- validate:case-study-agents-end -->

Junto dele, o bootstrap registra em `docs/GLOSSARY.md` que `Organization` (nunca `Tenant`/`Account`), `ChargeIntent` e `LedgerEntry` são os únicos nomes permitidos no domínio, e documenta em `docs/DECISIONS.md` (`ADR-002`) uma armadilha crítica: *"PostgreSQL `SERIALIZABLE` gera retry storms sob pico de webhooks concorrentes; usamos `READ COMMITTED` + constraint única `(organization_id, idempotency_key)` com `INSERT ... ON CONFLICT DO NOTHING`"*.

#### Etapa 2 — Implementação no Claude Code e Limite de Cota com Falha Aberta

Na branch `feat/idempotent-charge-endpoint`, o desenvolvedor implementa o endpoint no **Claude Code** (que carrega `AGENTS.md` nativamente sem `CLAUDE.md` nem symlinks). Ao rodar `./mvnw verify`, 1 teste de concorrência no Testcontainers falha. A cota da sessão termina; antes de fechar, o Claude Code grava `.context/STATE.md` em disco (**25 linhas**, zero commit `wip:`):

<!-- validate:case-study-state-start -->
```markdown
# Estado Operacional da Sessão

Atualizado em: 2026-12-21 15:40
Ferramenta anterior: Claude Code
Branch ativa: `feat/idempotent-charge-endpoint`
Base / Último commit: `a4f91c2 — feat(domain): add immutable LedgerEntry and ChargeIntent records`

## Objetivo da Entrega Atual
Implementar `POST /v1/charges` idempotente por `(organization_id, idempotency_key)` com cobertura de concorrência.

## Estado Verificado Agora
- Concluído: migration `V3__create_charge_intents.sql`, DTOs `record` e `ChargeController` (7/8 testes passando).
- Em edição: `src/main/java/com/acme/billing/app/CreateChargeUseCase.java:64`.

## Bloqueios ou Falhas Abertas
- Comando executado: `./mvnw test -Dtest=CreateChargeConcurrencyIT`
- Erro literal: `org.springframework.dao.DataIntegrityViolationException: duplicate key value violates unique constraint "uk_charge_org_idempotency"`
- Hipótese técnica: captura da violação ocorre dentro da mesma `@Transactional` marcada como `rollback-only`, invalidando o `findByOrganizationAndKey` subsequente.

## Próxima Ação Exata
1. Substituir o `save` + catch em `CreateChargeUseCase.java:64` por repositório nativo `INSERT ... ON CONFLICT (organization_id, idempotency_key) DO NOTHING` conforme `docs/DECISIONS.md` (ADR-002), consultando o registro existente em seguida.
2. Validar com `./mvnw verify` e executar o gate DevSecOps completo (`hadolint` + `terraform validate` + `trivy config`).

## Fora de Escopo Nesta Sessão
- Não alterar `infra/iam/` nem implementar webhook assíncrono de liquidação (previsto para próxima branch).
```
<!-- validate:case-study-state-end -->

#### Etapa 3 — Retomada Instantânea no OpenCode / Codex e Entrega Limpa via PR

O desenvolvedor abre o **OpenCode** (ou **OpenAI Codex**) na mesma pasta e dispara o prompt de retomada (Seção 5.2). Em **um único turno**, sem re-explorar o repositório nem pedir confirmação desnecessária:

1. O agente lê `AGENTS.md` (automático) + `.context/STATE.md` + `ADR-002` em `docs/DECISIONS.md`.
2. Aplica o `INSERT ... ON CONFLICT DO NOTHING` em `CreateChargeUseCase.java:64`.
3. Executa `./mvnw spotless:check checkstyle:check verify` (8/8 verdes) e `gitleaks git --pre-commit --staged && hadolint Dockerfile && terraform -chdir=infra fmt -check -recursive && terraform -chdir=infra validate && trivy config --severity HIGH,CRITICAL .` (0 alertas).
4. Faz commit limpo (`feat(charges): enforce atomic idempotent upsert under concurrency`), abre o PR seguindo `.github/pull_request_template.md` e executa `gh pr merge --squash --delete-branch`. **Resultado:** `main` atualizada com código seguro, zero commits `wip:` e zero arquivos `.context/` vazados.

---

### 6.3 Fontes Primárias e Referências Técnicas Verificadas

1. **Padrão Aberto `AGENTS.md` (Agentic AI Foundation / Linux Foundation):** <https://agents.md>
2. **Estudo Empírico sobre Context Bloat em Agentes de Código (ETH Zurich, 2026):** Gloaguen et al., *"Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"*, <https://arxiv.org/abs/2602.11988>
3. **Claude Code — Memory, Native `AGENTS.md` & `@path` Imports:** <https://code.claude.com/docs/en/memory>
4. **Google Antigravity — Workspace Rules, Budgets & `@` References:** <https://antigravity.google/docs/rules.md>
5. **OpenAI Codex — Hierarchical `AGENTS.md` Discovery & Byte Budgets:** <https://github.com/openai/codex/blob/main/codex-rs/core/src/agents_md.rs>
6. **OpenCode — Rules Discovery, `AGENTS.md` Precedence & `opencode.jsonc`:** <https://opencode.ai/docs/rules/>
7. **Gemini CLI — `GEMINI.md`, `@file` Imports & `context.fileName`:** <https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md>
