# Triagem e cadastro

## Problema
Receber o cliente, identificar quem ele é e encaminhar o pedido sem depender de um atendente para a triagem.

## Como funciona
1. Verifica se o contato já existe.
2. Se faltar algum dado, pede nome, empresa e e-mail, um por vez. Cada etapa tem um agente próprio, com memória isolada.
3. Sincroniza o cadastro com a base de contatos da plataforma.
4. O agente recepcionista classifica o pedido em Suporte, Financeiro ou Comercial.
5. No suporte, um segundo agente confirma que o cliente descreveu o problema antes de transferir.
6. Depois da transferência, consulta o ticket; se ninguém o assumiu, aplica um encaminhamento alternativo.

## Pontos de profundidade
- Cada agente tem uma única responsabilidade e responde com palavras de controle, que o fluxo usa para decidir o próximo passo.
- O cadastro é retomável: o fluxo pergunta apenas o que ainda falta.
- O setor da conversa fica persistido, então a mensagem seguinte não é reclassificada.
