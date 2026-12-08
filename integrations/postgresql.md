# PostgreSQL — estado durável

## Papel no padrão

Armazenar dados que precisam sobreviver a uma execução do n8n: cadastro, setor, contexto de atendimento e referências de tickets.

## Recomendações

- Modelar tenant e conversa explicitamente.
- Criar constraints e índices para chaves de consulta.
- Parametrizar todas as queries.
- Usar transações quando múltiplas alterações precisam ser atômicas.
- Separar dados operacionais de telemetria.
- Definir retenção e processo de exclusão.
- Não usar telefone puro como única chave global em ambiente multi-tenant.
