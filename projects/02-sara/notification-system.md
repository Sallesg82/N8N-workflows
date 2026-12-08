# SARA — notificações e escalonamento

## Padrão observado

O workflow de referência contém integração WAHA, nós de espera e notificações direcionadas a responsáveis operacionais. A documentação de origem também descreve um mecanismo de escalonamento para plantão em sábado.

## Fluxo recomendado

```mermaid
stateDiagram-v2
    [*] --> TicketConfirmado
    TicketConfirmado --> NotificacaoInicial
    NotificacaoInicial --> Aguardando
    Aguardando --> VerificarResponsavel
    VerificarResponsavel --> Encerrado: Assumido ou resolvido
    VerificarResponsavel --> Escalonar: Continua pendente
    Escalonar --> Aguardando
    Encerrado --> [*]
```

## Controles

- Destinatários configurados fora do workflow.
- Horários e intervalos configuráveis.
- Limite máximo de tentativas.
- Chave de deduplicação por ticket e etapa.
- Cancelamento ao assumir/resolver.
- Registro de sucesso/falha sem expor dados sensíveis.
- Política específica para calendário e plantão, validada com a operação.
