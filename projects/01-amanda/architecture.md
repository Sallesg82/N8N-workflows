# AMANDA — arquitetura funcional

## Jornada principal

1. A plataforma encaminha o evento ao webhook do n8n.
2. O fluxo identifica contato e conversa.
3. A mensagem é normalizada conforme seu tipo.
4. Áudio passa por preparação de mídia e transcrição antes da interpretação textual.
5. Redis agrupa mensagens próximas em uma janela temporal.
6. PostgreSQL fornece o estado cadastral e de atendimento.
7. O cadastro progressivo coleta apenas informações ausentes.
8. A recepcionista classifica a intenção.
9. O fluxo valida a classificação e encaminha para a área correspondente.
10. A integração executa transferência ou encerramento.

## Diagrama de componentes

```mermaid
flowchart TB
    subgraph Entrada
      WH[Webhook da plataforma]
      ID[Identificação de contato e conversa]
      TYPE{Tipo de mensagem?}
      TXT[Texto normalizado]
      AUD[Download e preparação do áudio]
      TR[Transcrição]
    end
    subgraph Coordenação
      BUF[(Redis: buffer temporal)]
      WAIT[Janela aproximada de 7 s]
    end
    subgraph Estado
      DB[(PostgreSQL)]
      PROFILE[Perfil cadastral]
      CONV[Estado da conversa]
    end
    subgraph Inteligência
      REG[Agentes de coleta]
      RECP[Agente recepcionista]
      SUP[Agente de suporte]
    end
    subgraph Execução
      VALID[Validação de saída]
      ROUTE{Setor permitido?}
      API[Adaptador da plataforma]
    end
    WH --> ID --> TYPE
    TYPE -->|Texto| TXT
    TYPE -->|Áudio| AUD --> TR
    TXT --> BUF
    TR --> BUF
    BUF --> WAIT --> DB
    DB --> PROFILE
    DB --> CONV
    PROFILE --> REG
    REG --> DB
    CONV --> RECP
    RECP --> VALID --> ROUTE
    ROUTE -->|Suporte| SUP --> API
    ROUTE -->|Financeiro| API
    ROUTE -->|Comercial| API
```

## Cadastro e retomada

A etapa de cadastro é uma máquina de estados. Exemplo conceitual:

`IDENTIFIED → COLLECT_NAME → COLLECT_COMPANY → COLLECT_EMAIL → QUALIFIED`

Se um campo já estiver preenchido e validado, a máquina avança sem perguntar novamente. O estado deve ser persistido para permitir retomada em outra execução.

## Tratamento de áudio

O export de referência apresenta preparação de mídia criptografada, conversão para arquivo de áudio e transcrição. Como os detalhes criptográficos dependem do protocolo do canal, esta documentação não fornece código de descriptografia nem parâmetros operacionais.

## Separação de responsabilidades

O agente propõe uma interpretação; o workflow valida a saída e executa a operação. Uma classificação desconhecida deve ir para esclarecimento ou atendimento humano, nunca para um destino arbitrário.
