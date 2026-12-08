# Guia rápido para avaliar o portfólio

## Roteiro sugerido (10–15 minutos)

1. **Visão geral:** leia o README da raiz.
2. **Arquitetura:** consulte `docs/architecture/overview.md` e `docs/architecture/decisions.md`.
3. **AMANDA:** examine o estudo de caso, o diagrama Mermaid e o JSON demonstrativo.
4. **SARA:** examine o estudo de caso, o diagrama Mermaid e o JSON demonstrativo.
5. **Integrações:** escolha PostgreSQL, Redis, OpenAI ou GLPI em `integrations/`.
6. **Qualidade:** confira confiabilidade, observabilidade e segurança em `docs/operations/` e `docs/security/`.

## Perguntas técnicas que este material ajuda a discutir

- Como dividir um workflow grande em etapas com responsabilidades claras?
- Como tratar mensagens recebidas em partes e evitar processar fragmentos isolados?
- Que dados devem ser persistidos e quais podem ter retenção temporária?
- Como validar a saída de um agente antes de executar uma ação?
- Como desenhar idempotência e recuperação após falhas?
- Como proteger credenciais e evitar expor dados pessoais em logs?

## Limites importantes

Os exemplos publicados são reconstruções didáticas. Os fluxos privados de referência não
são distribuídos. Os artefatos públicos permitem avaliar a organização, os padrões e o
raciocínio técnico apresentados, mas não comprovam por si só execução em produção.
