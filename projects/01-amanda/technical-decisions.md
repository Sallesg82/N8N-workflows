# AMANDA — decisões técnicas

## Por que cinco agentes?

A divisão observada separa recepção, coleta de cada campo cadastral e suporte. Isso permite instruções focadas e transições controladas pelo n8n. O custo é maior coordenação e mais chamadas de modelo.

## Por que cadastro progressivo?

Evita pedir novamente informações já registradas e permite continuar de onde o contato parou. A contrapartida é exigir um estado de cadastro explícito e validação de cada campo.

## Por que Redis?

A janela temporal ajuda a consolidar mensagens sequenciais. É necessário complementar o buffer com idempotência e controle de concorrência para evitar perda ou processamento duplicado.

## Por que PostgreSQL?

O banco mantém o estado durável que não pode depender da memória de uma única execução.

## Por que validar a classificação?

A IA interpreta linguagem natural, mas a transferência é uma operação de negócio. Um conjunto fechado de destinos torna a ação auditável e previsível.
