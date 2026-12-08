# SARA — módulos e responsabilidades

| Módulo | Responsabilidade | Controle importante |
|---|---|---|
| Entrada | Receber webhook | Autenticidade e idempotência |
| Normalização multimodal | Padronizar texto, áudio e imagem | MIME, tamanho e integridade |
| Redis | Agrupar mensagens | Concorrência e TTL |
| PostgreSQL | Recuperar cadastro/estado | Isolamento por tenant |
| Recepção | Classificar área geral | Enum validado |
| Triagem técnica | Identificar fila | Lista fechada de categorias |
| GLPI Request Token | Autenticar | Expiração e segurança do token |
| Criar chamado | Enviar dados do ticket | Confirmar ID e resposta |
| WAHA | Enviar notificações | Deduplicação e limite de tentativas |
| Verificação | Consultar estado do atendimento | Parar escalonamento quando assumido |

## Categorias técnicas

| Categoria | Exemplos ilustrativos |
|---|---|
| Atendimento ao meu computador | Lentidão, sistema operacional, aplicações e hardware |
| Infraestrutura | Rede, conectividade, servidor e VPN |
| Firewall | Regras, portas e bloqueios |
| BitDefender | Antivírus, detecção e ameaças |
| CoveBackup | Backup, restauração e recuperação |

Os exemplos são explicativos e não substituem a taxonomia operacional da organização.
