# Projeto 02 — Triagem técnica e service desk

## Visão executiva

Evolução da arquitetura de recepção e cadastro para um processo de triagem técnica, abertura de chamados e acionamento de equipes.

**Complexidade observada no workflow de origem:** 119 nós, incluindo nós auxiliares e notas. Foram identificados cinco agentes de IA.

## Capacidades documentadas

- Reaproveitamento da recepção e cadastro progressivo.
- Entrada multimodal com texto, áudio e tratamento de imagem.
- Agrupamento temporal de mensagens com Redis.
- Persistência de estado e contexto em PostgreSQL.
- Classificação inicial entre Suporte, Financeiro e Comercial.
- Triagem técnica em cinco categorias.
- Integração com GLPI para autenticação e abertura de chamados.
- Notificações operacionais via WAHA, com esperas e verificações entre etapas.

## Filas técnicas identificadas

1. Atendimento ao meu computador
2. Infraestrutura
3. Firewall
4. BitDefender
5. CoveBackup

As categorias são apresentadas como destinos de triagem, não como descrição exaustiva de critérios internos.

## GLPI e notificações

A integração de referência separa obtenção de token de sessão e criação do chamado. A notificação da equipe é um processo posterior, condicionado ao retorno da integração. Os nós WAHA identificados indicam notificações para responsáveis operacionais e esperas entre etapas; nomes e números internos não são publicados.

## Fluxo

Consulte [diagrama detalhado](diagrams/sara-flow.mmd), [arquitetura](architecture.md), [módulos](modules.md), [integração GLPI](glpi-integration.md) e [notificações](notification-system.md).

## Demonstração

`workflow-demo/sara-demo.json` é um exemplo didático de classificação técnica com dados sintéticos. Não contém integração real com GLPI ou WAHA.

## Limites

Não são publicados prompts, URLs, credenciais, nomes de usuários internos, filas privadas, payloads reais ou exports empresariais.
