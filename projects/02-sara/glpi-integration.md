# SARA — integração GLPI

## Objetivo

Transformar uma solicitação triada em um chamado rastreável no sistema de service desk.

## Sequência funcional

1. Validar os dados mínimos da solicitação.
2. Obter token de sessão conforme a API configurada.
3. Verificar se a autenticação foi bem-sucedida.
4. Montar o payload com solicitante, categoria, descrição e demais campos necessários.
5. Enviar a operação de criação.
6. Validar status e corpo da resposta.
7. Persistir o ID externo e a relação com a conversa.
8. Somente então liberar a notificação.

## Falhas a tratar

- Credencial inválida ou expirada.
- Permissão insuficiente.
- Categoria ou entidade inexistente.
- Payload inválido.
- Timeout com resultado incerto.
- Ticket criado, mas resposta perdida.

Em timeout com resultado incerto, pesquisar/reconciliar antes de repetir a criação para evitar tickets duplicados. Nunca registrar tokens de sessão em logs.
