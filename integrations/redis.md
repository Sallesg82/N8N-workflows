# Redis — agrupamento e coordenação

## Papel no padrão

A referência utiliza Redis para acumular mensagens recebidas em uma janela temporal de aproximadamente sete segundos. Isso reduz respostas fragmentadas quando a pessoa envia várias mensagens curtas em sequência.

## Chave conceitual

`buffer:{tenant_id}:{conversation_id}`

## Cuidados

- Definir TTL para chaves temporárias.
- Usar operações atômicas ou Lua quando necessário.
- Controlar concorrência com lock/lease e token de proprietário.
- Evitar perda de mensagens em corrida entre leitura e limpeza.
- Distinguir buffer temporário de histórico durável.
- Monitorar tamanho do buffer e idade da mensagem mais antiga.

A janela de sete segundos é um comportamento observado na referência, não uma recomendação universal.
