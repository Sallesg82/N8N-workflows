# Observabilidade

## Métricas recomendadas

| Métrica | Finalidade |
|---|---|
| `webhook_received_total` | Volume de eventos recebidos |
| `workflow_completed_total` | Execuções concluídas |
| `workflow_failed_total` | Falhas por etapa |
| `message_buffer_wait_seconds` | Tempo de agrupamento |
| `ai_request_duration_seconds` | Latência dos modelos |
| `ai_fallback_total` | Frequência de fallback |
| `external_api_error_total` | Falhas em integrações |
| `ticket_creation_duration_seconds` | Tempo de abertura no service desk |
| `notification_attempt_total` | Tentativas de notificação |

## Correlação

Propague um `correlation_id` desde o webhook até os adaptadores externos. Não utilize telefone ou e-mail como identificador de observabilidade.

## Painéis

Um painel operacional deve permitir responder:
- Quantas conversas estão aguardando usuário?
- Quais execuções falharam e em qual módulo?
- Qual integração apresenta maior latência?
- Quantos tickets foram criados com confirmação?
- Quantas notificações foram enviadas/retentadas?
