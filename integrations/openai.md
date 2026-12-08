# Integração com serviços de IA

## Usos identificados como padrão arquitetural

- Classificação de intenção e setor.
- Coleta/extracção de campos de cadastro.
- Triagem de suporte.
- Transcrição de áudio.

## Contrato recomendado para classificação

```json
{
  "category": "SUPORTE",
  "confidence": 0.91,
  "needs_clarification": false,
  "reason_code": "TECHNICAL_ISSUE"
}
```

O contrato é ilustrativo. O workflow deve validar o JSON, o enum e a faixa de confiança antes de executar uma transferência.

## Controles

- Timeout e limite de tentativas.
- Versionamento de prompts.
- Minimização de dados enviados.
- Fallback para atendimento humano.
- Avaliação periódica com conjunto de testes.
- Proteção contra prompt injection em conteúdo do usuário.
- Não permitir que a saída do modelo defina URL, credencial ou operação arbitrária.
