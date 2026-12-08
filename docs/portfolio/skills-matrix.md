# Matriz de competências demonstradas

Esta matriz relaciona temas técnicos documentados a evidências navegáveis no repositório.
Ela descreve o escopo dos artefatos públicos, não certificações nem resultados de produção.

| Competência | Evidência | Como avaliar |
|---|---|---|
| Modelagem de workflows n8n | `projects/*/workflow-demo/` | Importar os JSONs em ambiente de desenvolvimento |
| Roteamento condicional | Workflows AMANDA e SARA | Inspecionar nós Switch e conexões |
| Integração por API e webhook | `integrations/` | Revisar contratos e padrões documentados |
| Persistência relacional | `integrations/postgresql.md`, `docs/architecture/data-model.md` | Avaliar modelo e responsabilidades |
| Estado temporário e agregação | `integrations/redis.md` | Avaliar estratégia descrita |
| Agentes e IA aplicada | `integrations/openai.md` e estudos de caso | Revisar limites e responsabilidades |
| Service Desk | `integrations/glpi.md`, projeto SARA | Seguir o fluxo de triagem documentado |
| Resiliência e observabilidade | `docs/operations/` | Avaliar recomendações de operação |
| Segurança | `docs/security/security.md`, `SECURITY.md` | Revisar práticas de publicação segura |

## Como apresentar estas competências em uma entrevista

- Explique o problema antes de descrever os nós.
- Mostre como os dados entram, são normalizados e seguem pelo workflow.
- Justifique onde usar regras determinísticas e onde IA pode ajudar.
- Explique como evitar duplicidade, lidar com falhas e proteger credenciais.
- Diferencie a experiência em projetos privados dos exemplos públicos reconstruídos.
