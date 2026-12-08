# Workflow demonstrativo — AMANDA-inspired

Este arquivo JSON é um exemplo mínimo importável para demonstrar o conceito de classificação e roteamento. Ele não replica os 104 nós do workflow empresarial.

## Importação

No n8n, use Import from File e selecione `amanda-demo.json`. O workflow inicia desativado e utiliza Manual Trigger.

## Execução

1. Abra o nó `Synthetic Input`.
2. Altere `department` para `SUPORTE`, `FINANCEIRO` ou `COMERCIAL`.
3. Execute o workflow.
4. Observe qual nó `Demo Output` recebe o item.

Não existem credenciais nem chamadas externas. O cadastro progressivo, Redis, PostgreSQL, agentes e APIs são explicados na documentação e não estão implementados neste exemplo.


## Validação e limites

Este arquivo é um workflow demonstrativo reconstruído para portfólio. Ele usa dados
sintéticos e não configura credenciais nem chama serviços externos. Importe em uma
instância de desenvolvimento do n8n e confira a compatibilidade dos nós na versão
instalada antes de executar. A validação automatizada verifica JSON, campos essenciais
e referências entre nós; ela não substitui a execução dentro do n8n.
