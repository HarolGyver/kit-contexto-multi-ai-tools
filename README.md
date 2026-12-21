# 🇧🇷 **Português (BR)** | 🇺🇸 [English](./README.en.md)

## Kit Adaptativo de Contexto Multi-IA (Full-Stack & DevSecOps)

Guia educativo e **Meta-Kit de Engenharia de Contexto** para criar, enriquecer e evoluir aplicações e infraestrutura cloud alternando livremente entre **Google Antigravity**, **Claude Code**, **OpenAI Codex** e **OpenCode** (além de Gemini CLI, Qwen Code e Kimi CLI) na mesma máquina local — **sem symlinks**, **sem desperdício de tokens** e **sem poluir o histórico Git**.

- 📄 **Blueprint & Estudo de Caso Completo (PT-BR):** [kit-contexto-multi-ai-tools.md](./kit-contexto-multi-ai-tools.md)
- 📄 **Full Blueprint & Case Study (English):** [kit-contexto-multi-ai-tools.en.md](./kit-contexto-multi-ai-tools.en.md)
- 🧩 **Skill Reutilizável (`SKILL.md`):** [skills/multi-ai-context-kit/SKILL.md](./skills/multi-ai-context-kit/SKILL.md)
- 🛡️ **Dogfooding Real neste Repositório:** [AGENTS.md](./AGENTS.md) + [scripts/validate_kit.py](./scripts/validate_kit.py)

---

## 1. O Problema Real: Por que o Contexto se Perde (ou Encarece) entre IAs?

Quem desenvolve sistemas modernos em múltiplas frentes — APIs em **Java** ou **Node.js**, aplicações **Next.js / Serverless (Vercel)** e infraestrutura **DevSecOps com Docker, Kubernetes, Terraform e AWS** — raramente fica preso a um único assistente de IA. Limites de cota, diferenças de raciocínio entre modelos e preferências de terminal fazem com que uma mesma tarefa comece em uma ferramenta e termine em outra.

Na tentativa de resolver essa troca, quatro abordagens intuitivas costumam sair pela culatra:

1. **A Armadilha do *Context Bloat* (Estudo ETH Zurich 2026 — `arXiv:2602.11988`):**
   Pesquisadores da ETH Zurich demonstraram empiricamente que arquivos `AGENTS.md` / `CLAUDE.md` longos ou gerados automaticamente **aumentam o gasto de tokens em mais de 20%** e **reduzem a taxa de acerto**. Quando você escreve no arquivo de contexto coisas óbvias que o agente já descobre sozinho (`src/` tem o código, `tests/` tem os testes, `npm test` roda testes), o modelo sofre diluição de atenção e excesso de obediência (*over-obedience*), percorrendo caminhos desnecessários.
2. **A Armadilha dos Symlinks e dos Ponteiros em Prosa:**
   Criar links simbólicos para espelhar arquivos de regras frequentemente quebra em ambientes Windows ou configurações Git multiplataforma. Por outro lado, colocar um texto em prosa dizendo *"Leia o arquivo AGENTS.md antes de começar"* obriga o agente a gastar **uma chamada extra de ferramenta** em toda abertura de sessão — sendo que as ferramentas modernas já suportam `AGENTS.md` nativamente ou *inlining* determinístico via `@AGENTS.md`.
3. **A Armadilha da Paralisia Operacional:**
   Incluir no `AGENTS.md` uma regra fixa como *"Resuma em 3 linhas onde estamos e aguarde confirmação antes de editar código"* trava subagentes em background, execuções autônomas, pipelines de revisão e correções triviais de uma linha.
4. **A Armadilha dos Commits `wip:` Sujando Pull Requests:**
   Versionar rascunhos temporários de sessão (*"Onde parei: erro na linha 64"*) dentro da branch da feature gera commits `wip:` artificiais e leva lixo operacional para a `main` no momento do *squash & merge* — algo totalmente desnecessário quando todas as IAs rodam na **mesma máquina e pasta local**.

---

## 2. Arquitetura da Solução: Memória Dual + Núcleo Bonsai

Este projeto resolve os quatro problemas separando fisicamente **o que é regra imutável de todo turno**, **o que é conhecimento arquitetural permanente sob demanda** e **o que é estado efêmero da sessão atual no disco local**:

```mermaid
flowchart LR
    subgraph MetaKit["1. Bootstrap Unico (15s)"]
        KIT["Meta-Kit + Stack Overlays (Java, Node, Next, DevSecOps)"]
    end

    subgraph GitMemory["2. Memoria Permanente no Git (Sobe via PR -> main)"]
        AGENTS["AGENTS.md (Nucleo Bonsai: <= 75 linhas)"]
        ARCH["docs/ARCHITECTURE.md (Fronteiras & Integracoes)"]
        DEC["docs/DECISIONS.md (ADRs & Armadilhas)"]
        GLOSS["docs/GLOSSARY.md (Vocabulario de Dominio)"]
    end

    subgraph LocalMemory["3. Memoria Efemera Local (.gitignore — Zero WIP Commit)"]
        STATE[".context/STATE.md (Fotografia da sessao < 60 linhas)"]
        PLAN[".context/PLAN.md (Checklist tatico atual)"]
    end

    subgraph AIRotation["Rodizio Local de Agentes (Mesma Pasta)"]
        AGY["Google Antigravity"]
        CC["Claude Code"]
        CDX["OpenAI Codex"]
        OPC["OpenCode"]
    end

    KIT -->|"Instancia sob medida"| GitMemory
    KIT -->|"Inicializa"| LocalMemory
    AGENTS -->|"Carregado sempre"| AIRotation
    ARCH -. "Aberto por gatilho" .-> AIRotation
    DEC -. "Aberto por gatilho" .-> AIRotation
    GLOSS -. "Aberto por gatilho" .-> AIRotation
    AIRotation <-->|"Leitura e escrita direta em disco"| STATE
    AIRotation <-->|"Progresso verificado"| PLAN
```

---

## 3. Os 4 Pilares Educativos de Engenharia de Contexto

### Pilar 1 — A Regra do Bonsai (`AGENTS.md` ≤ 75 linhas, < 4 KB)

Pense no `AGENTS.md` como um bonsai, nunca como uma enciclopédia. Ele é injetado em **todos os turnos** da conversa — sem piso artificial (um projeto simples pode ter 20–35 linhas). Uma linha só merece entrar no `AGENTS.md` se mudar concretamente a decisão do agente e **não puder ser deduzida** lendo `package.json`, `pom.xml` ou a árvore de pastas:

- **Entra:** *"Valores monetários usam `BigDecimal` com `RoundingMode.HALF_UP`"*, *"Toda query filtra por `organization_id`"*, *"Backend Terraform S3 exige `use_lockfile = true`"*, *"Actions pinadas por SHA de 40 caracteres"*.
- **Fica de fora:** *"Escreva código limpo"*, *"A pasta `tests/` guarda os testes"*, citações bibliográficas ou regras de Kubernetes em um projeto que roda em Vercel serverless.

### Pilar 2 — Divulgação Progressiva (*Progressive Disclosure*) com Gatilhos

Em vez de despejar toda a arquitetura no prompt inicial, o `AGENTS.md` termina com **Ponteiros de Contexto (*Context Pointers*)** que dizem exatamente **quando** abrir cada documento em `docs/`:

- `docs/ARCHITECTURE.md` → aberto apenas ao criar novos módulos, cruzar camadas ou configurar integrações externas.
- `docs/DECISIONS.md` → aberto ao lidar com trade-offs não-óbvios; inclui uma seção dedicada de **Armadilhas Conhecidas (*Landmines*)** para evitar que a próxima IA repita um erro já diagnosticado.
- `docs/GLOSSARY.md` → vocabulário puro de negócio para impedir que uma IA chame o cliente de `Organization` e a outra crie `Tenant` ou `Account`.

### Pilar 3 — Formulação Positiva e Autonomia Graduada por Risco

Modelos de linguagem respondem melhor a instruções positivas e verificáveis (*"Receba e retorne `record` DTOs validados com `@Valid` nos controllers"*) do que a listas extensas de negações. Além disso, a autonomia é dividida em duas faixas claras:

- **Execução direta (com validação obrigatória no Quality Gate):** features escopadas, bugfixes, testes e refatorações locais.
- **Alinhamento humano prévio obrigatório:** migrations SQL destrutivas, quebra de contrato público de API, mudanças em IAM/KMS/autenticação, novas dependências externas ou alterações em produção.

### Pilar 4 — DevSecOps Integrado desde o Primeiro Commit (*Shift-Left*)

Segurança e frescor tecnológico (*Freshness Gate*) nascem embutidos nos perfis do kit:

- Verificação ao vivo das versões estáveis antes de declarar imagens base, providers ou GitHub Actions;
- Pinning obrigatório de GitHub Actions por **commit SHA completo de 40 caracteres** (`@<sha> # vX.Y.Z`) + autenticação cloud via **OIDC** (zero chaves estáticas);
- Containers Docker multi-stage com usuário `non-root` e manifests Kubernetes com `securityContext` restritivo;
- Bloqueio rigoroso no `.gitignore` contra vazamento de `.context/`, `.env*`, chaves privadas e `*.tfstate*`.

---

## 4. Compatibilidade Nativa Multi-IA (Por que Não Precisamos de Symlinks)

| Ferramenta | Como carrega o contexto na raiz limpa | Ponte opcional sem symlinks (quando necessária) |
| :--- | :--- | :--- |
| **Google Antigravity** | Lê `AGENTS.md` nativamente (teto 24 KB/arquivo; `@AGENTS.md` não duplica *inlining*). | Nenhuma ação extra necessária. |
| **Claude Code** | Lê `AGENTS.md` **nativamente** sempre que `CLAUDE.md` não existir no diretório. | Se precisar de overrides exclusivos do Claude, crie `CLAUDE.md` com `@AGENTS.md` na linha 1. |
| **OpenAI Codex** | Lê `AGENTS.md` nativamente (orçamento de 32 KiB) e ignora `CLAUDE.md`. | Nenhuma ação extra necessária. |
| **OpenCode** | Lê `AGENTS.md` nativamente (`AGENTS.md` sempre vence `CLAUDE.md`, zero duplicação). | Opcional: array `instructions` em `opencode.jsonc`. |
| **Gemini CLI / Qwen / Kimi** | Qwen atual e Kimi (`${KIMI_AGENTS_MD}`) leem `AGENTS.md` direto. | Para Gemini CLI: `.gemini/settings.json` com `"fileName": ["AGENTS.md", "GEMINI.md"]` ou `GEMINI.md` contendo `@./AGENTS.md`. |

> **Nota importante sobre `.context/STATE.md` e `.gitignore`:** Manter `.context/` no `.gitignore` oculta a pasta apenas de buscas *fuzzy* e seletores interativos `@`, mas **todas as 4 ferramentas principais** leem e gravam `.context/STATE.md` normalmente via suas ferramentas nativas de leitura (`Read` / `read_file` / `read`) porque o caminho exato está declarado no `AGENTS.md`.

---

## 5. Adaptação Inteligente por Stack (*Stack Overlays*)

Você não edita templates manualmente ao começar um projeto. O Meta-Kit traz **4 perfis modulares combináveis** na Seção 4 de [kit-contexto-multi-ai-tools.md](./kit-contexto-multi-ai-tools.md):

1. **Java Backend (Spring Boot / Quarkus):** wrappers `./mvnw`/`./gradlew`, Java 21/25 LTS, `record` DTOs desacoplados de entidades JPA, `BigDecimal` financeiro, Flyway/Liquibase (`ddl-auto=validate`), `@Transactional` explícito e JUnit 5 + Testcontainers.
2. **Node.js Backend & APIs (TypeScript / NestJS / Fastify):** Node 22/24 LTS, TypeScript `strict` (zero `any`), validação de borda (Zod/TypeBox/DTOs), timeouts `AbortSignal`, migrations versionadas e RFC 9457 Problem Details.
3. **Next.js, Frontend & Serverless (Vercel):** Server Components por padrão (`'use client'` restrito às folhas), segredos protegidos fora de `NEXT_PUBLIC_*`, autenticação/Zod dentro de toda Server Action, prevenção de *waterfalls*, DB pooling serverless e Core Web Vitals.
4. **DevSecOps, Containers, Kubernetes, Terraform & AWS:** Docker `# syntax=docker/dockerfile:1` multi-stage `non-root`, Kubernetes `securityContext` + probes/limits, Terraform S3 `use_lockfile = true` + IAM *least-privilege* + tags FinOps, OIDC e GitHub Actions pinadas por SHA + scanners (`gitleaks`, `hadolint`, `tflint`, `trivy`).

Quando uma aplicação combina código e infraestrutura (ex.: **Java + Docker + Terraform AWS**), a **Regra de Composição Híbrida** instrui o agente a fundir apenas os invariantes dos artefatos realmente presentes no repositório, respeitando o teto de 75 linhas do `AGENTS.md`.

---

## 6. Tutorial Passo a Passo: Como Usar no Seu Dia a Dia

### Passo 1 — Inicializar um Projeto Novo (ou Existente) em 15 Segundos

Abra sua ferramenta favorita (**Antigravity, Claude Code, Codex ou OpenCode**) na pasta do novo projeto e envie o prompt de bootstrap apontando para o Meta-Kit (use [kit-contexto-multi-ai-tools.md](./kit-contexto-multi-ai-tools.md) para projetos em português ou [kit-contexto-multi-ai-tools.en.md](./kit-contexto-multi-ai-tools.en.md) para projetos em inglês):

```text
Leia o Meta-Kit em /caminho/para/kit-contexto-multi-ai-tools/kit-contexto-multi-ai-tools.md e inicialize a engenharia de contexto deste repositório:
- Objetivo do sistema: API de pedidos B2B com processamento assíncrono.
- Stack e infraestrutura: Node.js 24 TypeScript (Fastify) + PostgreSQL + Docker + Terraform AWS ECS.

Siga todas as regras da Seção 5.1 do Meta-Kit (Freshness Gate, AGENTS.md com ≤ 75 linhas sem symlinks e sem citações acadêmicas, docs/ARCHITECTURE.md, .gitignore DevSecOps e .context/STATE.md + PLAN.md).
```

**O próprio agente fará todo o trabalho pesado:** consultará versões atuais, redigirá o `AGENTS.md` podado sob medida, estruturará `docs/ARCHITECTURE.md` e preparará `.context/` e `.gitignore`.

### Passo 2 — Trocar de Ferramenta de IA no Meio da Tarefa (Zero Commit WIP)

Bateu limite de cota ou quer trocar do **Claude Code** para o **Antigravity / Codex / OpenCode**?

1. **Antes de sair da IA atual:** peça para atualizar `.context/STATE.md` (< 60 linhas, incluindo o comando e o erro exato caso haja falha aberta) e `.context/PLAN.md`, sem criar commit WIP.
2. **Ao abrir a próxima IA na mesma pasta:** peça para ler `.context/STATE.md`, `.context/PLAN.md` e `git status -sb` e executar direto a próxima ação exata. *(Veja a simulação completa com código real na Seção 6.2 do [Meta-Kit](./kit-contexto-multi-ai-tools.md)).*

### Passo 3 — Validar e Entregar via Pull Request Limpo

Concluiu a entrega na branch `feat/...`?

1. Rode o **Quality Gate + scanners DevSecOps** definidos no `AGENTS.md`.
2. Verifique `git status -sb` (notando que `.context/` permanece fora do Git).
3. Envie a branch, abra o Pull Request estruturado (`Resumo`, `Arquivos / Componentes impactados`, `Validação`) e finalize com `gh pr merge --squash --delete-branch`.

---

## 7. Estrutura Deste Repositório e Validação Automatizada

Este repositório pratica *dogfooding* focado no que faz sentido para um kit documental (`AGENTS.md`, `validate_kit.py`, workflow de CI/CD, governança e PR template). Diretórios `docs/` e arquivos `.env.example` / `*.tfvars.example` são modelos para **projetos-alvo** que consomem o kit, não obrigatórios aqui:

```text
kit-contexto-multi-ai-tools/
├── AGENTS.md                         # Regras Bonsai (≤ 75 linhas, < 4 KB) que governam este repositório
├── README.md                         # Guia educativo detalhado (Português - BR)
├── README.en.md                      # Detailed educational guide (English)
├── kit-contexto-multi-ai-tools.md    # Meta-Kit Mestre + Overlays + Estudo de Caso (PT-BR)
├── kit-contexto-multi-ai-tools.en.md # Master Meta-Kit + Overlays + Case Study (English)
├── skills/multi-ai-context-kit/
│   └── SKILL.md                      # Skill sob demanda (Progressive Disclosure) para bootstrap e handoff
├── scripts/validate_kit.py           # Suíte de validação automatizada (Python 3 stdlib)
├── .github/
│   ├── pull_request_template.md      # Template padronizado de Pull Request
│   └── workflows/validate.yml        # CI/CD executando validate_kit.py com Actions pinadas por SHA
├── LICENSE                           # Licença MIT
├── CONTRIBUTING.md                   # Guia de contribuição
├── SECURITY.md                       # Política de segurança DevSecOps
├── CHANGELOG.md                      # Histórico de versões
└── .gitignore                        # Proteção DevSecOps (.context/, .env*, *.tfstate*)
```

Para validar localmente o que é verificado automaticamente no CI (teto Bonsai `≤ 75` linhas, paridade estrutural PT-BR ↔ EN, integridade dos links relativos, terminologia estrita `DevSecOps`, formato sintático de pinning SHA de 40 caracteres, ausência de placeholders nos exemplos do estudo de caso e arquivos de governança/CI — a verificação ao vivo da existência e atualidade de cada commit SHA na API do GitHub é executada manualmente ou pelo agente no *Freshness Gate*):

```bash
python3 scripts/validate_kit.py --scope all
```

---

## 8. Perguntas Frequentes (FAQ)

- **Por que não copiar as citações científicas (como o artigo da ETH Zurich) para o `AGENTS.md` dos meus projetos?**
  Porque citações educam humanos durante o estudo da arquitetura, mas não mudam a geração de código do modelo em runtime. Elas ficam documentadas neste repositório e fora do `AGENTS.md` das suas aplicações para economizar tokens em todos os turnos.
- **E se eu precisar usar o projeto em outro computador ou em um agente 100% na nuvem?**
  Como `.context/` é local, você pode colar o conteúdo enxuto de `.context/STATE.md` na descrição do PR/issue ou enviá-lo em uma branch temporária — **sempre revisando e removendo antes quaisquer segredos, tokens, dados pessoais ou detalhes locais sensíveis**, e limpando o arquivo antes do merge na `main`.
- **Quando devo criar `docs/GLOSSARY.md` e `docs/DECISIONS.md`?**
  Sob demanda (*lazy creation*): crie `GLOSSARY.md` assim que o primeiro conceito de negócio puder gerar ambiguidade de nomes, e registre um item em `DECISIONS.md` apenas quando uma escolha for difícil de reverter, não-óbvia e fruto de trade-off real.
- **Posso pedir para o agente detectar automaticamente quando minha cota está acabando e salvar `.context/STATE.md`?**
  Não é confiável isoladamente: agentes de IA **não enxergam** a telemetria de cota/rate-limit antes de tomar um erro `429`, e reescrever `.context/STATE.md` em todo turno desperdiçaria tokens (acelerando justamente o fim da cota). A melhor prática é **handoff por marcos** (ao concluir uma etapa testada, ao travar em um erro não trivial ou quando você avisar que vai trocar de ferramenta), apoiado por commits atômicos frequentes na branch.
- **Qual é o melhor jeito de instalar o kit no Antigravity ou em outros agentes compatíveis com `SKILL.md`?**
  Copie `skills/multi-ai-context-kit/SKILL.md` para sua pasta global de skills (ex.: `~/.gemini/config/skills/multi-ai-context-kit/SKILL.md`). Graças à divulgação progressiva, apenas o nome e a descrição curta ficam carregados no dia a dia — custo mínimo de tokens até você iniciar um projeto novo.
