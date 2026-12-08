# Modelo lógico de dados

O modelo abaixo é conceitual e não reproduz o esquema privado dos sistemas de origem.

## Entidades

- `tenant`: organização/instância que utiliza a automação.
- `contact`: identidade externa do contato, associada a um tenant.
- `conversation`: atendimento em andamento ou encerrado.
- `message`: evento de mensagem normalizado.
- `contact_profile`: campos coletados e status de qualificação.
- `conversation_state`: etapa atual, setor e estado do roteamento.
- `agent_session`: referência de memória/contexto de agente.
- `ticket`: referência a solicitação externa, como GLPI.
- `notification_attempt`: histórico de tentativas de notificação.

## Relações conceituais

```mermaid
erDiagram
    TENANT ||--o{ CONTACT : owns
    CONTACT ||--o{ CONVERSATION : starts
    CONVERSATION ||--o{ MESSAGE : contains
    CONTACT ||--o| CONTACT_PROFILE : has
    CONVERSATION ||--|| CONVERSATION_STATE : tracks
    CONVERSATION ||--o{ AGENT_SESSION : uses
    CONVERSATION ||--o{ TICKET : may_create
    TICKET ||--o{ NOTIFICATION_ATTEMPT : triggers
```

## Regras de integridade recomendadas

- Unicidade de contato por tenant e identificador externo.
- Unicidade de evento recebido para deduplicação.
- Chaves estrangeiras entre conversa, contato e tenant.
- Estado de conversa atualizado por transição válida.
- Dados pessoais separados de logs técnicos sempre que possível.
- Retenção configurável para mensagens e memória.
- Índices em `tenant_id`, `conversation_id`, `contact_id`, `created_at` e `status`.

## Exemplo SQL ilustrativo

O exemplo cria apenas uma tabela de idempotência. Adapte tipos, índices e política de retenção ao banco real.

```sql
CREATE TABLE IF NOT EXISTS processed_events (
    tenant_id       TEXT NOT NULL,
    event_id        TEXT NOT NULL,
    processed_at    TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    outcome         TEXT NOT NULL,
    PRIMARY KEY (tenant_id, event_id)
);
```

Para registrar um evento de forma idempotente:

```sql
INSERT INTO processed_events (tenant_id, event_id, outcome)
VALUES ($1, $2, 'accepted')
ON CONFLICT (tenant_id, event_id) DO NOTHING;
```

Use parâmetros do driver/nó PostgreSQL do n8n. Não concatene conteúdo de mensagem em SQL.
