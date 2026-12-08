# Segurança e publicação responsável

## Classificação da informação

| Classe | Exemplos | Publicação |
|---|---|---|
| Pública | Diagramas genéricos, exemplos sintéticos, decisões abstratas | Permitida |
| Interna | Configuração de ambiente, arquitetura operacional detalhada | Somente com autorização |
| Confidencial | Prompts proprietários, endpoints privados, filas e IDs reais | Não publicar |
| Segredo | Tokens, senhas, cookies, chaves privadas | Nunca publicar |

## Gestão de credenciais

- Use o Credential Store do n8n ou um secret manager.
- Separe credenciais por ambiente e integração.
- Nunca inclua tokens em parâmetros fixos de nós HTTP.
- Restrinja escopo, validade e permissões das credenciais.
- Rotacione imediatamente qualquer segredo exposto.
- Não confie apenas em remoção do arquivo: o segredo pode permanecer no histórico Git.

## Webhooks

- Verifique assinatura ou mecanismo de autenticação do provedor.
- Rejeite payloads inválidos.
- Aplique limites de tamanho e taxa.
- Implemente idempotência e proteção contra replay.
- Não aceite `tenant_id` ou identidade de contato sem validar sua origem.

## Dados e SQL

- Use queries parametrizadas.
- Valide e normalize e-mail, telefone e campos de cadastro.
- Defina retenção, exclusão e controle de acesso.
- Isole os dados por tenant.
- Mascarar identificadores em logs e ferramentas de observabilidade.

## IA segura

- Trate conteúdo recebido como dado não confiável, não como instrução de sistema.
- Não permita que o modelo escolha livremente endpoints, IDs de fila ou operações.
- Valide a saída contra schemas e enums.
- Exija confirmação humana para operações sensíveis.
- Minimize os dados pessoais enviados ao provedor de IA.
- Documente limites, fallback e comportamento quando a confiança for baixa.

## Checklist pré-publicação

- [ ] Nenhum JSON original empresarial incluído.
- [ ] Nenhum token, senha, cookie ou chave.
- [ ] Nenhum endpoint interno ou hostname privado.
- [ ] Nenhum telefone, e-mail, nome ou ID real.
- [ ] Nenhum prompt proprietário.
- [ ] Histórico Git revisado e scanner de segredos executado.
- [ ] Screenshots anonimizados.
- [ ] Autorização para publicar todo conteúdo de terceiros.
