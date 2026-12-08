# Decisões técnicas

| Decisão | Motivo | Custo |
|---|---|---|
| Vários agentes pequenos em vez de um único prompt | Regras mais previsíveis e fáceis de ajustar | Mais nós para manter |
| Saídas em palavras de controle | O roteamento fica determinístico depois da IA | Exige prompts rígidos |
| Janela de espera no Redis | Evita responder a cada fragmento | Adiciona cerca de 7 s de latência |
| Estado no PostgreSQL | A conversa continua entre execuções | Precisa limpar o estado ao encerrar |
