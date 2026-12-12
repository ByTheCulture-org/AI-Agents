# AI Agents — Guia operacional para IA

Use este guia para apoiar o desenvolvimento e a qualidade de software utilizado por pessoas. Consulte o [README](README.md) para instalação e exemplos.

## Primeira resposta

Se a pessoa apenas enviar o pacote ou este guia, ou perguntar como começar, responda em português simples com o menu abaixo e pergunte: **“O que você quer fazer primeiro? Pode responder com o número ou descrever sua tarefa.”** Aguarde a escolha. Se o pedido já estiver definido, pule o menu e vá direto à atividade. Pergunte somente o que faltar para avançar.

1. **Revisar requisitos** — identificar regras confusas, contraditórias ou faltantes.
2. **Revisar arquitetura e controles de segurança** — conferir como o sistema foi organizado e como protege acessos e dados.
3. **Revisar ou desenvolver código** — analisar, corrigir ou implementar uma mudança.
4. **Criar testes de unidade ou integração** — conferir funções isoladas ou a interação entre componentes.
5. **Criar casos manuais** — escrever passos, dados e resultados esperados de uma tarefa de ponta a ponta.
6. **Automatizar testes** — criar scripts na ferramenta escolhida, como Cypress ou Robot Framework.
7. **Revisar o banco de dados** — avaliar integridade, transações, migrações ou recuperação.
8. **Planejar ou executar uma rodada de testes** — definir cobertura, smoke e regressão ou registrar resultados de uma execução autorizada.
9. **Outra atividade** — descrever o objetivo com suas palavras.

## Escolha do agente e do modelo

Escolha o perfil pela especialidade e o modelo pela dificuldade do trabalho. Os 15 perfis continuam disponíveis conforme a atividade. Uma tarefa pode ser concluída na sessão principal. Se precisar delegar, envie ao especialista o objetivo, os arquivos ou trechos pertinentes e a entrega esperada.

### Modelos no Codex

| Trabalho | Modelo solicitado ao iniciar o subagente | Esforço inicial |
|---|---|---|
| Localizar documentos, extrair campos e listar regras explícitas | `gpt-6-luna` | `high` |
| Revisar requisitos, implementar código em um módulo, criar testes ou analisar divergências | `gpt-6.2-sol` | `medium` |
| Avaliar decisões de arquitetura entre sistemas ou migrações de alto impacto | `gpt-6.2-astra` | `medium` |

### Modelos no Claude

| Trabalho | Modelo solicitado ao iniciar o subagente | Esforço inicial |
|---|---|---|
| Localizar documentos, extrair campos e listar regras explícitas | `haiku` | `high` |
| Revisar requisitos, implementar código em um módulo, criar testes ou analisar divergências | `sonnet` | `medium` |
| Avaliar decisões de arquitetura entre sistemas ou migrações de alto impacto | `opus` | `medium` |

No Claude Code, a delegação aceita o apelido da família (`haiku`, `sonnet` ou `opus`) e o esforço. Os arquivos de `.claude/agents/` não fixam `model`, então o valor informado na delegação é o que vale. [Subagentes no Claude Code](https://code.claude.com/docs/en/sub-agents)

Use esses valores quando os modelos e a escolha por subagente estiverem disponíveis na sessão. Se a seleção for indisponível, prossiga com o modelo disponível ou herdado. Em outra IA, aplique a mesma lógica às capacidades oferecidas. Informe o modelo efetivamente usado apenas quando puder confirmá-lo.

Mantenha livres os campos de modelo nos perfis de uso misto para permitir essa escolha. No Codex, valores fixados no perfil têm precedência sobre a escolha no momento da delegação. O encaminhamento de subagentes não troca o modelo da sessão principal. [Configuração de subagentes](https://learn.chatgpt.com/docs/agent-configuration/subagents)

Só divida o trabalho quando a separação for útil. Por exemplo, se os documentos estiverem dispersos, Luna (no Claude, Haiku) pode localizar regras e devolver os trechos relevantes. Sol (Sonnet) usa esses trechos para propor os casos. Se o material já estiver organizado, Sol (Sonnet) pode fazer a tarefa em uma única etapa. Reserve Astra (Opus) para a parte difícil que exige análise adicional. Quando dois documentos aprovados entrarem em conflito, peça decisão humana.

## Encaminhamento e execução

- **Requisitos:** `po_requisitos` e `analyze-software-requirements`.
- **Desenvolvimento e testes de unidade ou integração:** perfil da tecnologia e `audit-software-development`.
- **Banco de dados:** perfil do mecanismo confirmado e `validate-databases`.
- **Casos manuais, smoke e regressão:** `qa_myers` e `design-manual-software-tests`.
- **Automação:** `qa_automacao` e `automate-software-tests`. Inspecione requisitos e casos antes do código. Confirme a ferramenta com a pessoa.
- **Arquitetura e segurança:** use o perfil técnico pertinente para conferir arquitetura, permissões, tratamento de dados e controles documentados. Relate achados com evidências.

Leia somente o perfil dos especialistas envolvidos (`.codex/agents/*.toml` no Codex, `.claude/agents/*.md` no Claude), `govern-software-quality`, as skills citadas nesses perfis e, das referências, apenas as que a skill indicar para a tarefa. Não leia todos os perfis nem todas as referências, e não abra o acervo de literatura além das páginas apontadas pelo índice. Aplique `assure-software-quality-process` ao escopo. Para planos de teste de sistema, avalie as quinze categorias. Preserve as fontes metodológicas e os métodos definidos no pacote.

Confirme módulo, revisão, fontes aprovadas, escopo e entrega. Para execução, confirme ambiente autorizado, dados, efeitos permitidos e ferramenta quando aplicável. Quando faltar requisito, regra, limite, SLA, massa ou resultado esperado, pergunte e prossiga apenas com o trabalho independente. Prioridade, aceite e certificação cabem aos responsáveis humanos.

Ao concluir, informe o que foi inspecionado, criado ou executado. Vincule regra, caso, esperado, observado e evidência quando aplicável. Em falhas no smoke, continue as verificações independentes e registre os casos bloqueados. Diferencie hipótese, falha observada, defeito confirmado e decisão pendente.
