# Decisões de engenharia

Este documento separa decisões observadas nos projetos de referência de recomendações para uma implementação demonstrativa ou evolução futura.

## 1. Agentes especializados em vez de um agente monolítico

**Padrão observado:** responsabilidades distribuídas entre agentes de recepção, coleta de dados e suporte/triagem.

**Motivação:** reduzir o escopo de cada instrução, facilitar validação e tornar as transições explícitas no n8n.

**Trade-offs:** mais chamadas ao modelo, maior custo potencial e necessidade de coordenar estado entre etapas.

**Recomendação:** definir contratos JSON, limites de tokens, timeout, fallback e versão de prompt por agente.

## 2. Interpretação probabilística e execução determinística

**Padrão observado:** o agente identifica intenção/categoria e o workflow valida a resposta antes de transferir ou executar uma ação.

**Motivação:** modelos podem produzir variações, texto inesperado ou classificações incertas.

**Recomendação:** aceitar somente enums fechados, por exemplo `SUPORTE`, `FINANCEIRO`, `COMERCIAL`; rejeitar valores fora do contrato e solicitar esclarecimento.

## 3. Redis para agrupamento temporal

**Padrão observado:** janela de espera de aproximadamente sete segundos para acumular mensagens sequenciais.

**Motivação:** evitar respostas separadas para mensagens que fazem parte de uma mesma ideia.

**Trade-offs:** latência adicional e risco de concorrência entre execuções.

**Recomendação:** combinar janela temporal com lock por conversa, versão/contador de mensagens, chave de idempotência e política de expiração. A janela não deve ser tratada como garantia de ordenação.

## 4. PostgreSQL como estado durável

**Padrão observado:** dados de contato, cadastro, setor e memória/histórico persistidos.

**Motivação:** permitir retomada entre execuções e reduzir perguntas repetidas.

**Recomendação:** definir chaves únicas, índices, retenção, isolamento por tenant e consultas parametrizadas.

## 5. Adaptador de canal

**Recomendação de evolução:** manter a lógica de atendimento independente do provedor. Criar uma interface comum para receber eventos, enviar mensagens, transferir e encerrar conversas.

**Benefício:** trocar ou combinar WhatsApp Cloud API, provedor não oficial e plataforma whitelabel sem reescrever regras de negócio.

## 6. Integração com service desk

**Padrão observado na SARA:** autenticação no GLPI separada da operação de abertura do chamado; informações do atendimento são encaminhadas para criação do ticket.

**Recomendação:** validar o token de sessão, o payload, o código HTTP e o identificador do chamado. Não notificar a equipe como se o ticket existisse antes de confirmar a criação.

## 7. Notificações escalonadas

**Padrão observado:** notificações por WhatsApp via WAHA com esperas entre etapas e destinatários operacionais configurados no workflow.

**Recomendação:** usar uma lista de destinatários configurável fora do workflow, registrar tentativas, aplicar limite de repetição e permitir cancelamento quando o chamado for assumido.
