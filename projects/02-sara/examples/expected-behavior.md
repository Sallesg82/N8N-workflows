# Comportamento esperado — exemplo sintético

1. O evento é validado e normalizado.
2. O estado do contato e da conversa é recuperado.
3. A solicitação é classificada como suporte.
4. A triagem técnica retorna uma categoria permitida.
5. O workflow demonstrativo representa a decisão de fila.
6. Em uma implementação real, o módulo GLPI autenticaria e criaria o chamado.
7. Após confirmação do ticket, o módulo de notificação iniciaria o ciclo configurado.

O JSON demonstrativo não chama GLPI, WAHA ou qualquer endpoint externo.
