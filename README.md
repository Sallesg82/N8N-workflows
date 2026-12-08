# Automações n8n: atendimento no WhatsApp com IA

Documentação de arquitetura de fluxos que desenvolvi em n8n para uma plataforma de atendimento whitelabel baseada em Whaticket, com suporte a WhatsApp oficial (Cloud API) e não oficial.

> **Sobre o código:** os fluxos pertencem à empresa para a qual foram desenvolvidos, por isso os arquivos exportados não estão aqui. Este repositório descreve a arquitetura e as decisões técnicas, sem prompts originais, credenciais, endpoints ou dados de clientes.

## Projetos

| Projeto | O que resolve | Porte |
|---|---|---|
| [Triagem e cadastro](docs/01-triagem-cadastro.md) | Cadastra o contato e encaminha para o setor certo | 104 nós, 5 agentes de IA |
| [Triagem com service desk](docs/02-triagem-service-desk.md) | Classifica o suporte em filas especializadas, abre chamado e avisa o plantão | 119 nós, 5 agentes de IA |

A contagem de nós inclui notas e utilitários de manutenção.

## Stack

n8n · OpenAI (GPT-4.1 Mini e transcrição de áudio) · PostgreSQL · Redis · API da plataforma de atendimento · GLPI · WAHA

## Leia também

- [Arquitetura comum](docs/arquitetura.md)
- [Decisões técnicas](docs/decisoes.md)
