# Visão geral da arquitetura

## Objetivo

A arquitetura organiza uma jornada de atendimento conversacional desde o recebimento de uma mensagem até a resposta, transferência ou abertura de uma solicitação técnica. O n8n atua como orquestrador: conecta eventos, serviços, persistência e decisões.

A visão abaixo consolida capacidades identificadas nos projetos de referência. Ela não afirma que todos os componentes executam em uma sequência única em todos os eventos.

## Camadas

1. **Canais:** WhatsApp oficial, integrações não oficiais e plataforma de atendimento.
2. **Entrada:** webhook, validação do evento, identificação de contato e conversa.
3. **Normalização multimodal:** texto, áudio e imagem convertidos para um envelope comum.
4. **Coordenação:** Redis para acumular mensagens, controlar janelas e reduzir respostas fragmentadas.
5. **Estado:** PostgreSQL para cadastro, setor, histórico e referências de atendimento.
6. **Inteligência:** agentes especializados para cadastro, recepção e triagem.
7. **Decisão:** IF/Switch e validações determinísticas para transformar classificação em ação.
8. **Execução:** resposta, transferência, encerramento, GLPI e notificações.

## Diagrama de contexto

```mermaid
flowchart LR
    U[Pessoa usuária] --> CH[Canal WhatsApp]
    CH --> CP[Plataforma de atendimento]
    CP -->|Webhook| N8N[n8n Orchestrator]
    N8N <--> R[(Redis)]
    N8N <--> DB[(PostgreSQL)]
    N8N <--> AI[Serviços de IA]
    N8N --> API[Adaptador da plataforma]
    API --> CP
    N8N --> SD[Service Desk / GLPI]
    N8N --> NT[Notificações operacionais]
    CP --> U
```

## Envelope canônico de mensagem

Uma camada de normalização reduz o acoplamento entre o provedor do canal e a lógica de negócio.

```json
{
  "event_id": "evt_demo_0001",
  "tenant_id": "tenant_demo",
  "conversation_id": "conv_demo_0001",
  "contact": {
    "external_id": "contact_demo_0001",
    "phone_e164": "+5500000000000"
  },
  "message": {
    "id": "msg_demo_0001",
    "type": "text",
    "text": "Preciso de ajuda com meu computador",
    "media": null,
    "received_at": "2026-01-01T12:00:00Z"
  },
  "channel": {
    "provider": "demo-adapter",
    "instance": "sandbox"
  }
}
```

Os identificadores e o telefone acima são fictícios. Em produção, valide o formato, a origem e o vínculo entre tenant, contato e conversa.

## Fluxo de processamento recomendado

1. Validar origem, assinatura e estrutura do webhook.
2. Registrar/consultar uma chave de idempotência baseada no evento.
3. Normalizar o conteúdo e identificar o tipo de mídia.
4. Se aplicável, preparar e transcrever a mídia.
5. Agrupar mensagens próximas do mesmo contato/conversa.
6. Carregar estado e dados de cadastro.
7. Solicitar classificação ou extração ao agente apropriado.
8. Validar a saída contra um conjunto fechado de valores permitidos.
9. Executar a ação por um adaptador.
10. Persistir resultado, métricas e estado final.

## Responsabilidades e limites

| Componente | Deve fazer | Não deve fazer |
|---|---|---|
| Adaptador de canal | Traduzir eventos e operações do provedor | Conter regras de negócio do atendimento |
| n8n | Orquestrar módulos e decisões | Armazenar segredos em campos de texto |
| Redis | Estado temporário, janela e coordenação | Ser a fonte definitiva do cadastro |
| PostgreSQL | Estado durável e histórico | Receber SQL concatenado com entrada do usuário |
| Agente IA | Interpretar linguagem e extrair campos | Executar ações externas sem validação |
| Motor de decisão | Validar e autorizar transições | Confiar cegamente em texto livre do modelo |
| Integração externa | Executar operação e devolver resultado | Ocultar falhas ou respostas ambíguas |

## Observação sobre o processamento de mídia

A referência técnica de origem descreve preparação de áudio criptografado antes da transcrição, incluindo derivação de chave, verificação de integridade e descriptografia. Os detalhes de implementação criptográfica dependem do protocolo e do provedor; não devem ser copiados de forma genérica sem validar a especificação oficial do canal.

A SARA também contempla tratamento de imagem e uso de legenda como contexto textual. O tratamento concreto de mídia deve validar MIME type, tamanho, origem e conteúdo.
