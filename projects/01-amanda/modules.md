# AMANDA — módulos e responsabilidades

| Módulo | Responsabilidade | Entrada | Saída/efeito |
|---|---|---|---|
| Webhook | Receber evento | Payload do provedor | Evento disponível no workflow |
| Identificação | Associar contato e conversa | IDs do provedor | Contexto da execução |
| Normalização | Uniformizar mensagem | Texto/áudio | Envelope canônico |
| Mídia e transcrição | Preparar áudio | Referência de mídia | Texto transcrito |
| Buffer Redis | Agrupar mensagens | Envelope | Mensagem composta |
| Cadastro PostgreSQL | Ler/gravar perfil | Identificador e campos | Perfil atualizado |
| Agentes de coleta | Solicitar/validar campos | Campo pendente | Valor candidato |
| Recepcionista | Identificar intenção | Mensagem e contexto | Categoria candidata |
| Suporte | Refinar solicitação | Contexto de suporte | Classificação/descrição |
| Motor de decisão | Validar categoria | Saída do agente | Rota permitida |
| Adaptador | Transferir/encerrar | Conversa e ação | Resultado da plataforma |

## Contrato recomendado entre agentes e workflow

```json
{
  "status": "classified",
  "category": "SUPORTE",
  "confidence": 0.88,
  "needs_clarification": false
}
```

O workflow deve rejeitar categorias fora da lista permitida e tratar `confidence` como sinal auxiliar, não como autorização isolada.
