<div align="center">

# N8N Automation Portfolio

### Automação de processos · Integrações · Inteligência artificial

[![n8n](https://img.shields.io/badge/n8n-workflow%20automation-EA4B71?logo=n8n&logoColor=white)](https://n8n.io/)
[![JavaScript](https://img.shields.io/badge/JavaScript-automations-F7DF1E?logo=javascript&logoColor=222)](https://developer.mozilla.org/docs/Web/JavaScript)
[![APIs](https://img.shields.io/badge/APIs-REST%20%7C%20Webhooks-2563EB)](#competencias-demonstradas)
[![Portfolio](https://img.shields.io/badge/status-portfolio%20demonstrativo-0F766E)](#transparencia-e-escopo)

**Portfólio técnico para demonstrar conhecimentos em n8n, desenho de workflows,
integração de sistemas, automação de atendimento e aplicação de IA em processos.**

[Projetos](#projetos-em-destaque) · [Competências](#competencias-demonstradas) ·
[Arquitetura](docs/architecture/overview.md) · [Como avaliar](docs/portfolio/how-to-review.md)

</div>

---

## Sobre este portfólio

Este repositório reúne documentação técnica, diagramas, exemplos de payloads e workflows
demonstrativos relacionados a automações de atendimento e suporte.

O objetivo é apresentar como estruturar soluções de automação: receber eventos, normalizar
dados, controlar estado, aplicar regras de negócio, orquestrar serviços externos e tratar
resultados e falhas.

Os projetos de referência foram desenvolvidos em contexto empresarial privado. Por
confidencialidade e propriedade intelectual, os exports originais não são publicados.
Os arquivos JSON disponíveis aqui são **reconstruções demonstrativas e independentes**,
com dados sintéticos e integrações externas simuladas ou descritas conceitualmente.

## Projetos em destaque

### 01 · AMANDA — Atendimento inteligente

**Problema:** organizar a entrada de solicitações, identificar o contato, coletar dados
progressivamente e direcionar a conversa para a área adequada.

**Conceitos:** roteamento por setor, cadastro progressivo, tratamento de mensagens,
estado conversacional e separação de responsabilidades.

**Workflow original de referência:** 104 nós.

[Ver estudo do projeto](projects/01-amanda/README.md) ·
[Ver workflow demonstrativo](projects/01-amanda/workflow-demo/README.md)

### 02 · SARA — Service Desk inteligente

**Problema:** classificar solicitações técnicas, encaminhá-las para filas adequadas e
estruturar a abertura e o acompanhamento de chamados.

**Conceitos:** classificação, roteamento para múltiplas filas, integração conceitual com
GLPI e notificações operacionais.

**Workflow original de referência:** 119 nós.

[Ver estudo do projeto](projects/02-sara/README.md) ·
[Ver workflow demonstrativo](projects/02-sara/workflow-demo/README.md)

> Os números de nós referem-se aos workflows originais privados analisados como referência,
> não aos JSONs demonstrativos publicados neste repositório.

## Competências demonstradas

| Área | Conhecimentos apresentados |
|---|---|
| n8n | Workflows, nós, conexões, expressões, roteamento e organização de automações |
| Integrações | APIs REST, webhooks, autenticação conceitual e contratos de dados |
| Dados | JSON, modelagem de payloads, PostgreSQL e persistência de estado |
| Orquestração | Redis, agregação de mensagens, controle de contexto e fluxo entre etapas |
| IA aplicada | Agentes especializados, classificação, extração e processamento de mensagens |
| Multimodalidade | Padrões de tratamento para texto, áudio e imagem |
| Service Desk | Classificação de incidentes, filas de atendimento e integração conceitual com GLPI |
| Engenharia | Idempotência, observabilidade, tratamento de erros, segurança e documentação |

Consulte a [matriz de competências](docs/portfolio/skills-matrix.md) para localizar as
evidências técnicas. A tabela descreve temas documentados e demonstrados pelos artefatos;
não representa certificação nem comprova, por si só, execução em produção.

## Tecnologias e ferramentas

![n8n](https://img.shields.io/badge/n8n-EA4B71?logo=n8n&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=222)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?logo=openai&logoColor=white)
![GLPI](https://img.shields.io/badge/GLPI-2C3E50)
![REST API](https://img.shields.io/badge/REST-API-2563EB)
![Webhooks](https://img.shields.io/badge/Webhooks-events-0F766E)
![Docker](https://img.shields.io/badge/Docker-containers-2496ED?logo=docker&logoColor=white)

## Como explorar o repositório

1. Comece pela [visão geral da arquitetura](docs/architecture/overview.md).
2. Leia o estudo de caso [AMANDA](projects/01-amanda/README.md).
3. Leia o estudo de caso [SARA](projects/02-sara/README.md).
4. Explore os [padrões de integração](integrations/).
5. Consulte confiabilidade, observabilidade e segurança em `docs/`.
6. Use o [guia para avaliar o portfólio](docs/portfolio/how-to-review.md).

## Executar e validar os exemplos

Os workflows demonstrativos usam dados sintéticos e não conectam automaticamente a
WhatsApp, OpenAI, PostgreSQL, Redis ou GLPI. Não são deploys de produção.

### Requisitos

- Python 3.9 ou superior para validar os arquivos JSON.
- Uma instância de desenvolvimento do n8n para importar e executar os workflows.
- Nenhuma dependência Python externa é necessária para a validação.

### Validar os artefatos

Na raiz do repositório:

```bash
python3 scripts/validate_portfolio.py
```

Ou, se `make` estiver instalado:

```bash
make validate
```

A validação verifica a sintaxe dos JSONs, os campos essenciais dos nós e se as conexões
apontam para nós existentes. Ela não substitui a importação e execução no n8n.

### Importar no n8n

1. Abra uma instância de desenvolvimento do n8n.
2. Escolha importar workflow a partir de arquivo.
3. Importe `amanda-demo.json` ou `sara-demo.json` na pasta `workflow-demo` correspondente.
4. Confira os nós e conexões no editor.
5. Execute manualmente com os dados sintéticos configurados.
6. Leia o README dentro da pasta `workflow-demo`.

A compatibilidade de parâmetros pode variar entre versões do n8n; revise os nós no editor
da versão instalada antes de adaptar qualquer exemplo.

## Estrutura do repositório

```text
.
├── .github/workflows/       # validação automática dos JSONs
├── docs/
│   ├── architecture/        # visão, modelo de dados e decisões
│   ├── operations/          # confiabilidade e observabilidade
│   ├── portfolio/           # avaliação e matriz técnica
│   ├── reference/           # glossário
│   └── security/            # publicação segura
├── integrations/            # padrões de integração
├── projects/
│   ├── 01-amanda/           # estudo de caso + workflow demonstrativo
│   └── 02-sara/             # estudo de caso + workflow demonstrativo
├── scripts/                 # validação local
└── templates/               # exemplos de configuração e schemas
```

## Transparência e escopo

- Os workflows empresariais originais não estão neste repositório.
- Os workflows JSON publicados são demonstrações reconstruídas, com dados fictícios.
- Não são publicados tokens, credenciais, endpoints internos, dados de clientes ou prompts proprietários.
- Integrações externas são descritas como arquitetura ou simuladas nos exemplos; não estão configuradas para produção.
- Os diagramas descrevem o comportamento arquitetural de referência, não uma exportação literal dos fluxos privados.
- Resultados e métricas de produção não são declarados sem evidência pública que os sustente.

## Evolução planejada

- [ ] Adicionar testes de contrato para entradas e saídas dos workflows.
- [ ] Criar exemplos de tratamento centralizado de erros.
- [ ] Demonstrar idempotência e controle de concorrência.
- [ ] Adicionar testes de integração com serviços simulados.
- [ ] Versionar migrações SQL de demonstração.
- [ ] Incluir capturas de tela próprias do n8n, sem dados sensíveis.

## Contato

- **GitHub:** [@Sallesg82](https://github.com/Sallesg82)
- **Repositório:** [N8N-workflows](https://github.com/Sallesg82/N8N-workflows)

Adicione LinkedIn e e-mail profissional se desejar torná-los públicos. Evite publicar telefone
pessoal ou outros dados privados.

---

<div align="center">

**Portfólio técnico de automação com n8n**

</div>
