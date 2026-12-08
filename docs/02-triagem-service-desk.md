# Triagem com service desk

## Problema
Levar o chamado direto à equipe especializada e registrá-lo sem digitação manual.

## Como funciona
Parte da mesma base de [triagem e cadastro](01-triagem-cadastro.md) e acrescenta:

```mermaid
flowchart LR
    A[Agente de suporte] --> B{Fila especializada}
    B --> C[Estação de trabalho]
    B --> D[Infraestrutura]
    B --> E[Segurança]
    B --> F[Backup]
    C & D & E & F --> G[Transferência na plataforma]
    G --> H[Abertura de chamado no GLPI]
```

- Classificação do suporte em cinco filas especializadas (firewall e antivírus aparecem agrupados em "Segurança" no diagrama).
- Abertura automática de chamado no GLPI, com autenticação por sessão, dados do cliente, número do ticket e descrição.
- Notificação escalonada da equipe de plantão aos sábados, com intervalos entre os envios.
- Tratamento de legenda de imagem como entrada de texto.
