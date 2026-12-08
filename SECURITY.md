# Política de segurança

## Escopo

Este repositório é público e contém documentação e exemplos genéricos. Não publique exports de produção, credenciais, tokens, dados pessoais, nomes de clientes, URLs internas ou prompts proprietários.

## Antes de publicar

- Revise todos os arquivos e o histórico Git.
- Execute um scanner de segredos (por exemplo, Gitleaks ou TruffleHog).
- Use credenciais armazenadas no cofre de credenciais do n8n.
- Remova dados pessoais dos exemplos e screenshots.
- Use endpoints fictícios ou variáveis de ambiente nos exemplos.
- Não considere `.gitignore` suficiente para remover um segredo já commitado.

## Se um segredo for exposto

1. Revogue ou rotacione imediatamente a credencial no sistema emissor.
2. Avalie logs de uso e possíveis acessos indevidos.
3. Remova o segredo do repositório e do histórico, quando aplicável.
4. Registre o incidente e revise o processo de publicação.

**Atenção:** os exports de origem analisados durante a preparação deste material continham tokens Bearer diretamente em parâmetros de requisições HTTP. Trate esses tokens como potencialmente comprometidos e rotacione-os antes de qualquer compartilhamento dos exports originais.

## Boas práticas

- Privilégio mínimo e credenciais separadas por ambiente.
- HTTPS e validação de assinatura/autenticidade dos webhooks.
- Parametrização de SQL; nunca concatenar conteúdo do usuário em comandos.
- Mascaramento de telefone, e-mail e identificadores em logs.
- Política de retenção e exclusão de histórico/memória.
- Limites de tamanho, tipo e frequência para arquivos recebidos.
- Proteção contra replay, duplicidade e concorrência.
- Revisão humana para ações sensíveis ou irreversíveis.

Para reportar uma vulnerabilidade, não publique detalhes exploráveis em uma issue pública. Entre em contato com o mantenedor por um canal privado.
