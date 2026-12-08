# Comportamento esperado — exemplo sintético

1. O evento é normalizado e associado à conversa demonstrativa.
2. O sistema consulta o perfil.
3. Como os campos cadastrais estão vazios, solicita o primeiro campo pendente.
4. Após cada resposta, valida e persiste o campo.
5. Quando o perfil está completo, classifica a intenção.
6. A categoria `SUPORTE` é validada pelo motor de decisão.
7. O adaptador demonstrativo representa a transferência sem chamar serviço real.

Este roteiro descreve comportamento esperado de uma arquitetura de referência, não uma garantia de execução dos workflows empresariais originais.
