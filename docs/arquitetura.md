# Arquitetura comum

```mermaid
flowchart TD
    A[Webhook da plataforma] --> B{Tipo de mensagem}
    B -->|Texto| D[Padronização]
    B -->|Áudio| C[Download, descriptografia e transcrição] --> D
    D --> E[Redis: agrupa mensagens em uma janela de 7 s]
    E --> F{Contato cadastrado?}
    F -->|Não| G[Coleta de nome, empresa e e-mail]
    G --> H
    F -->|Sim| H{Já está em um setor?}
    H -->|Não| I[Agente recepcionista]
    H -->|Sim| J[Roteamento por setor]
    I --> J
    J --> K[Transferência para atendimento humano]
```

## Camadas

**Entrada.** Um webhook recebe os eventos da plataforma. Texto simples, texto estendido e áudio são convertidos para um mesmo campo antes de seguir.

**Áudio.** A mídia criptografada do WhatsApp é baixada e descriptografada em um nó de código (derivação de chaves com HKDF-SHA256), convertida em OGG e transcrita.

**Agrupamento.** Quem usa WhatsApp costuma mandar várias mensagens curtas. Elas são acumuladas no Redis e entregues à IA como um texto só.

**Estado.** O PostgreSQL guarda o cadastro do contato, o setor atual da conversa e o histórico usado como memória dos agentes.

**Saída.** As respostas e transferências passam pela API da plataforma, que atende os canais oficial e não oficial.
