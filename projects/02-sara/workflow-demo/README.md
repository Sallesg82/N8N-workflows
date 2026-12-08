# Workflow demonstrativo — SARA-inspired

Exemplo mínimo importável para demonstrar validação e roteamento entre cinco categorias técnicas. Não replica os 119 nós do workflow empresarial.

## Importação e execução

1. Importe `sara-demo.json` em uma instância de desenvolvimento.
2. Abra `Synthetic Ticket Request`.
3. Altere `technical_category` para `COMPUTADOR`, `INFRAESTRUTURA`, `FIREWALL`, `BITDEFENDER` ou `COVEBACKUP`.
4. Execute manualmente e observe a saída correspondente.

O exemplo não autentica no GLPI, não cria tickets e não envia mensagens WAHA. Essas integrações são documentadas como arquitetura, sem credenciais ou endpoints.


## Validação e limites

Este arquivo é um workflow demonstrativo reconstruído para portfólio. Ele usa dados
sintéticos e não configura credenciais nem chama serviços externos. Importe em uma
instância de desenvolvimento do n8n e confira a compatibilidade dos nós na versão
instalada antes de executar. A validação automatizada verifica JSON, campos essenciais
e referências entre nós; ela não substitui a execução dentro do n8n.
