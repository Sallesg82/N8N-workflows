# N8N Workflows — Arquiteturas de Atendimento Inteligente

[![n8n](https://img.shields.io/badge/automation-n8n-EA4B71)](https://n8n.io/)
[![AI](https://img.shields.io/badge/AI-agentes%20especializados-6C5CE7)](#)
[![Docs](https://img.shields.io/badge/docs-architecture-blue)](docs/architecture/overview.md)
[![Security](https://img.shields.io/badge/security-sanitized-success)](docs/security/security.md)

Portfólio técnico de arquiteturas de automação conversacional construídas com **n8n**, inteligência artificial, PostgreSQL, Redis e integrações externas.

Este repositório documenta duas soluções de referência:

| Projeto | Escopo | Complexidade observada nos workflows de origem |
|---|---|---:|
| [01 — Atendimento e cadastro inteligente](projects/01-amanda/README.md) | Recepção, cadastro progressivo e roteamento por setor | 104 nós |
| [02 — Triagem e service desk](projects/02-sara/README.md) | Triagem técnica, GLPI e notificações operacionais | 119 nós |

> **Importante — propriedade intelectual:** os workflows originais foram desenvolvidos para um ambiente empresarial privado e não são distribuídos aqui. Este repositório contém documentação arquitetural e exemplos demonstrativos reconstruídos de forma genérica. Não representa um export dos sistemas originais nem inclui prompts proprietários, credenciais, endpoints internos ou dados de clientes.

## O que este repositório demonstra

- Orquestração de agentes de IA com responsabilidades delimitadas.
- Processamento de mensagens de texto, áudio e imagem.
- Agrupamento temporal de mensagens com Redis.
- Persistência de contatos, estado de atendimento e contexto com PostgreSQL.
- Separação entre interpretação probabilística da IA e execução determinística no workflow.
- Integração conceitual com plataformas de atendimento, GLPI e serviços de mensageria.
- Desenho de fluxos resilientes, observáveis e preparados para evolução.

## Comece por aqui

1. [Visão geral da arquitetura](docs/architecture/overview.md)
2. [Projeto 01 — AMANDA: atendimento e cadastro](projects/01-amanda/README.md)
3. [Projeto 02 — SARA: triagem e service desk](projects/02-sara/README.md)
4. [Decisões de engenharia](docs/architecture/decisions.md)
5. [Segurança e publicação responsável](docs/security/security.md)
6. [Glossário](docs/reference/glossary.md)

## Estrutura

```text
.
├── docs/
│   ├── architecture/
│   ├── operations/
│   ├── reference/
│   └── security/
├── projects/
│   ├── 01-amanda/
│   │   ├── diagrams/
│   │   ├── examples/
│   │   └── workflow-demo/
│   └── 02-sara/
│       ├── diagrams/
│       ├── examples/
│       └── workflow-demo/
├── integrations/
├── templates/
└── .github/
```

## Status dos artefatos

| Artefato | Status | Observação |
|---|---|---|
| Documentação arquitetural | Publicável | Descreve padrões e responsabilidades sem reproduzir implementação privada |
| Diagramas Mermaid | Publicáveis | Representação funcional de alto nível |
| JSONs demonstrativos | Exemplos | Workflows mínimos, com dados sintéticos e sem credenciais |
| Workflows empresariais originais | Não incluídos | Permanecem privados |
| Configurações de produção | Não incluídas | Devem ser criadas no ambiente de destino |

## Executar os exemplos

Os JSONs em `workflow-demo/` são exemplos didáticos de estrutura n8n. Eles usam dados sintéticos e não chamam APIs externas. Importe-os em uma instância de desenvolvimento do n8n e revise os nós antes de adaptar.

1. Faça backup da instância de desenvolvimento.
2. Importe o JSON pelo editor do n8n.
3. Execute manualmente com os dados de exemplo documentados no projeto.
4. Não conecte credenciais reais sem configurar autenticação, validação e tratamento de erros.

Os exemplos não substituem os workflows privados e não são uma instalação pronta para produção.

## Princípios de engenharia

- **Contrato antes da integração:** padronizar entradas e saídas entre módulos.
- **Estado explícito:** persistir o que precisa sobreviver entre execuções.
- **Idempotência:** impedir efeitos duplicados em reentregas de eventos.
- **Menor privilégio:** credenciais específicas por integração e ambiente.
- **Falha observável:** registrar contexto técnico sem vazar dados pessoais ou segredos.
- **IA com limites:** modelos classificam e extraem; regras determinísticas autorizam ações.
- **Separação de canais:** lógica de negócio independente do provedor de WhatsApp.

## Roadmap sugerido

- [ ] Adicionar testes automatizados de contratos de payload.
- [ ] Implementar exemplo completo de adaptador de canal.
- [ ] Demonstrar idempotência e controle de concorrência com Redis.
- [ ] Incluir migrações SQL versionadas para um esquema de demonstração.
- [ ] Criar workflow de tratamento centralizado de falhas.
- [ ] Adicionar métricas de latência, taxa de transferência e falhas.

## Licença e uso

Consulte [LICENSE](LICENSE). Os exemplos são fornecidos para estudo e adaptação. Marcas e serviços de terceiros pertencem aos respectivos titulares.
