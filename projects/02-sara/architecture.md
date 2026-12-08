# SARA — arquitetura funcional

## Jornada de atendimento

1. Receber e validar o evento.
2. Identificar contato e conversa.
3. Normalizar texto ou conteúdo multimodal.
4. Agrupar mensagens próximas.
5. Recuperar cadastro e estado.
6. Executar recepção e classificação geral.
7. Se a intenção for suporte, realizar triagem técnica.
8. Validar a categoria técnica em lista fechada.
9. Preparar os dados e autenticar no GLPI.
10. Criar chamado e confirmar o identificador.
11. Acionar notificação operacional via adaptador.
12. Aguardar e verificar se a solicitação foi assumida, escalando conforme configuração.

## Diagrama de componentes

```mermaid
flowchart TB
    IN[Webhook / plataforma] --> NORM[Normalização multimodal]
    NORM --> BUF[(Redis)]
    BUF --> STATE[(PostgreSQL)]
    STATE --> RECP[Recepção e cadastro]
    RECP --> INTENT{Intenção}
    INTENT -->|Financeiro/Comercial| HUMAN[Transferência para setor]
    INTENT -->|Suporte| TRIAGE[Agente de triagem técnica]
    TRIAGE --> ENUM{Fila técnica válida?}
    ENUM -->|Não| CLARIFY[Solicitar esclarecimento]
    CLARIFY --> TRIAGE
    ENUM -->|Sim| GLPIAUTH[Autenticar no GLPI]
    GLPIAUTH --> CREATE[Criar chamado]
    CREATE --> CONFIRM{Chamado confirmado?}
    CONFIRM -->|Não| ERROR[Tratamento de falha / revisão]
    CONFIRM -->|Sim| PERSIST[Persistir referência]
    PERSIST --> NOTIFY[Notificações via WAHA]
    NOTIFY --> VERIFY[Aguardar e verificar status]
    VERIFY --> ESC{Ainda pendente?}
    ESC -->|Sim| NEXT[Próxima etapa de notificação]
    NEXT --> VERIFY
    ESC -->|Não| END([Concluir])
```

## Triagem técnica

A referência documenta cinco destinos: computador, infraestrutura, firewall, BitDefender e CoveBackup. Uma implementação robusta deve converter a resposta do agente em enum validado e manter um caminho de esclarecimento quando não houver confiança suficiente.

## GLPI

A autenticação e a criação de chamado são operações distintas. A notificação operacional deve depender de confirmação de criação, não apenas de uma tentativa HTTP.

## Notificações

Esperas e verificações evitam que o fluxo notifique repetidamente depois que a equipe já assumiu o ticket. Cada envio deve ser registrado e deduplicado.
