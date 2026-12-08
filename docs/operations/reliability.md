# Confiabilidade, concorrência e recuperação

## Riscos operacionais

| Risco | Sintoma | Controle recomendado |
|---|---|---|
| Webhook duplicado | Duas respostas ou tickets | Idempotência por `tenant_id + event_id` |
| Mensagens fora de ordem | Contexto incompleto | Timestamp do provedor e sequência por conversa |
| Execuções concorrentes | Duplo processamento | Lock/lease por conversa e verificação de versão |
| Serviço de IA indisponível | Atendimento parado | Retry limitado, timeout e fallback humano |
| Redis indisponível | Agrupamento falha | Política explícita: degradar ou colocar em fila |
| Banco indisponível | Estado não persiste | Falhar de forma segura; não confirmar operação |
| API externa instável | Transferência incerta | Retry com chave idempotente e reconciliação |
| Notificação repetida | Equipe recebe alertas duplicados | Registro de tentativas e deduplicação |

## Política de retry

- Retry apenas para falhas transitórias (429, 5xx, timeout).
- Backoff exponencial com jitter.
- Número máximo de tentativas.
- Não repetir automaticamente operações não idempotentes sem chave de deduplicação.
- Encaminhar falhas persistentes para fila de revisão/reprocessamento.

## Estados de execução sugeridos

`RECEIVED → VALIDATED → NORMALIZED → ENRICHED → CLASSIFIED → ACTION_PENDING → COMPLETED`

Estados alternativos:

- `WAITING_FOR_USER`
- `WAITING_FOR_EXTERNAL_SYSTEM`
- `RETRY_SCHEDULED`
- `FAILED_REVIEW_REQUIRED`
- `CANCELLED`

## Observabilidade

Registrar, sem conteúdo sensível:

- `execution_id`
- `event_id` pseudonimizado
- `tenant_id` interno
- tipo de mensagem
- módulo/etapa
- duração por etapa
- serviço externo e status HTTP
- tentativas e resultado final
- código de erro normalizado

Evite registrar tokens, conteúdo integral de mensagens, arquivos de mídia ou dados pessoais em logs comuns.
