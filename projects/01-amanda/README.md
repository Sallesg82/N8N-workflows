# Projeto 01 — Atendimento e cadastro inteligente

## Visão executiva

Automação conversacional orientada a estado para receber contatos, completar dados cadastrais progressivamente e encaminhar o atendimento ao setor adequado.

**Complexidade observada no workflow de origem:** 104 nós, incluindo nós auxiliares e notas. Foram identificados cinco agentes de IA.

## Problema de negócio

Em operações com alto volume de mensagens, o atendimento inicial precisa identificar quem está falando, completar informações essenciais e direcionar a solicitação sem obrigar o usuário a repetir dados já fornecidos.

## Capacidades documentadas

- Identificação de contato e conversa.
- Entrada de texto e áudio.
- Preparação de áudio recebido e transcrição.
- Agrupamento de mensagens com Redis e janela de aproximadamente sete segundos.
- Consulta e atualização de dados no PostgreSQL.
- Coleta progressiva de nome, empresa e e-mail.
- Classificação entre Suporte, Financeiro e Comercial.
- Triagem adicional de suporte.
- Transferência e encerramento de atendimento por integração com a plataforma.

## Cadastro progressivo

O cadastro não precisa reiniciar quando um campo já existe. O sistema consulta os dados persistidos, identifica o que falta e solicita somente os campos pendentes.

| Campo | Responsabilidade |
|---|---|
| Nome | Identificação básica |
| Empresa | Contexto organizacional |
| E-mail | Canal complementar de contato |

Cada etapa deve validar a resposta antes de persistir. Campos inválidos devem gerar uma nova pergunta objetiva, sem avançar o estado.

## Agentes especializados

A referência possui cinco agentes com papéis de recepção, coleta de nome, coleta de empresa, coleta de e-mail e suporte. A documentação não reproduz prompts nem regras internas proprietárias.

| Papel | Entrada | Saída esperada |
|---|---|---|
| Recepcionista | Mensagem e contexto | Intenção/setor permitido |
| Coleta de nome | Resposta do contato | Nome validado |
| Coleta de empresa | Resposta do contato | Empresa validada |
| Coleta de e-mail | Resposta do contato | E-mail validado |
| Suporte | Solicitação e contexto | Classificação/descrição para encaminhamento |

## Fluxo

![Diagrama de atendimento e cadastro](diagrams/amanda-flow.mmd)

O arquivo Mermaid pode ser visualizado diretamente pelo GitHub. Consulte [explicação da arquitetura](architecture.md), [módulos](modules.md) e [decisões](technical-decisions.md).

## Demonstração

`workflow-demo/amanda-demo.json` é um exemplo didático importável que demonstra normalização e roteamento por setor usando dados sintéticos. Ele não implementa as integrações privadas nem reproduz o workflow original.

Payload e resultado esperados: [examples/sample-payload.json](examples/sample-payload.json) e [examples/expected-behavior.md](examples/expected-behavior.md).

## Limites conhecidos

A documentação descreve capacidades observadas nos exports analisados, mas não publica schema real, prompts, endpoint, nomes operacionais de filas, credenciais ou dados da empresa.
