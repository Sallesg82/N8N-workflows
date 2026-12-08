# Adaptador de canal — WhatsApp e plataforma de atendimento

## Objetivo

Desacoplar o motor de atendimento dos detalhes específicos do provedor. A automação deve operar sobre um contrato interno estável, mesmo que o canal seja alterado.

## Contrato conceitual

Operações esperadas:

- `parseIncomingEvent(payload) → CanonicalMessage`
- `sendText(conversationId, text) → SendResult`
- `sendMedia(conversationId, mediaRef) → SendResult`
- `transferConversation(conversationId, queueCode) → TransferResult`
- `closeConversation(conversationId, reason) → CloseResult`

## Diagrama

```mermaid
flowchart TB
    CORE[Motor de atendimento] --> PORT[Contrato interno]
    PORT --> OFFICIAL[Adaptador Cloud API]
    PORT --> UNOFFICIAL[Adaptador provedor não oficial]
    PORT --> PLATFORM[Adaptador plataforma whitelabel]
    OFFICIAL --> WA[Canal WhatsApp]
    UNOFFICIAL --> WA
    PLATFORM --> WA
```

## Regras

- Nunca misturar credenciais de provedores diferentes.
- Padronizar erros e códigos de retorno.
- Preservar o identificador externo da mensagem para idempotência.
- Registrar o provedor/instância no contexto da conversa.
- Não assumir que todos os provedores suportam os mesmos recursos.
