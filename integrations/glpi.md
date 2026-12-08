# GLPI — abertura de chamados

## Papel na referência SARA

A arquitetura documentada separa a autenticação (obtenção de token de sessão) da operação de criação do chamado.

## Sequência recomendada

```mermaid
sequenceDiagram
    participant N as n8n
    participant G as GLPI
    participant D as Banco de estado
    N->>G: Solicitar autenticação
    G-->>N: Token de sessão
    N->>N: Validar campos e fila
    N->>G: Criar chamado
    G-->>N: ID e status do chamado
    N->>D: Persistir referência externa
    N-->>N: Liberar notificação da equipe
```

## Validações

- Confirmar autenticação antes da criação.
- Validar categoria, entidade, solicitante e descrição.
- Confirmar código HTTP e estrutura da resposta.
- Persistir o identificador do ticket.
- Não disparar notificação de sucesso antes da confirmação.
- Encerrar sessão conforme a política da API utilizada.
