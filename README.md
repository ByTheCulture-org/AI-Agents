# AI Agents — Guia de desenvolvimento e qualidade de software

**By The Culture · Guia de leitura**

AI Agents reúne perfis de IA para analisar requisitos, desenvolver, revisar e testar software destinado a pessoas. A equipe usa os agentes para produzir artefatos, executar verificações autorizadas e reunir evidências. As decisões sobre regras de negócio, prioridade, aceite e certificação cabem aos responsáveis humanos.

Revisão de referência dos agentes — [`f87cb086c2f0a26a945cad513bcc5d3d9df3f0ed`](https://github.com/ByTheCulture-org/AI-Agents/commit/f87cb086c2f0a26a945cad513bcc5d3d9df3f0ed).

## Arquitetura do conhecimento compartilhado

```mermaid
flowchart TB
    A["Base comum de engenharia de software"]
    A --> B["Requisitos e regras de negócio<br/>(1 agente)"]
    A --> C["Projeto e desenvolvimento<br/>(7 agentes)"]
    A --> D["Banco de dados<br/>(5 agentes)"]
    A --> E["Qualidade e testes<br/>(2 agentes)"]
    B --> F["15 agentes especializados"]
    C --> F
    D --> F
    E --> F
    F --- G["8 skills compartilhadas<br/>Referências e índice da literatura conforme a tarefa"]
```

Cada perfil define uma especialidade e utiliza a governança comum, a skill da área e as referências pertinentes à tarefa. A skill de garantia da qualidade acompanha escopo, desvios, evidências e decisões ao longo do ciclo.

## Como usar em um projeto

1. Copie `.codex/agents/` e `.agents/skills/` para a raiz do projeto de destino, preservando as pastas `references/`.

   Para os agentes citarem as obras por página, clone também o repositório privado [AI-Agents-Literatura](https://github.com/ByTheCulture-org/AI-Agents-Literatura) na pasta ao lado do projeto (`../AI-Agents-Literatura`). Quem não tiver acesso usa os agentes normalmente, sem citação de página.

2. Abra o projeto no Codex e indique agente, módulo, revisão, fontes aprovadas, ambiente e entrega. Para automação, informe a ferramenta.

3. Diga se o pedido é de inspeção, elaboração, implementação ou execução. Confirme o ambiente e os efeitos autorizados.

4. Ao receber o resultado, confira o vínculo entre regra aprovada, caso, resultado observado e evidência.

## Como usar com o Claude Code

1. Copie `.claude/agents/`, `.claude/skills/`, `CLAUDE.md` e `AI-GUIDE.md` para a raiz do projeto de destino, preservando as pastas `references/`. Se o projeto já tiver `CLAUDE.md`, integre as instruções em vez de substituir.

   Para a consulta às obras, clone o [AI-Agents-Literatura](https://github.com/ByTheCulture-org/AI-Agents-Literatura) em `../AI-Agents-Literatura` e abra o Claude Code com `claude --add-dir ../AI-Agents-Literatura`, para que os agentes possam ler essa pasta.

2. Abra o projeto no Claude Code. Os 15 especialistas aparecem como subagentes (`/agents`) e cada um já carrega a governança comum, a skill da área e a de garantia da qualidade.

3. Peça a atividade como no Codex: indique agente, módulo, revisão, fontes aprovadas, ambiente e entrega. A sessão principal escolhe o modelo do subagente (Haiku, Sonnet ou Opus) pela tabela do [guia operacional](AI-GUIDE.md).

4. Para usar as skills no Claude.ai, compacte cada pasta de `.claude/skills/` em um `.zip` e envie na área de Skills das configurações do Claude.ai.

**Manutenção.** Os perfis continuam definidos em `.codex/agents/*.toml` e as skills em `.agents/skills/`. A camada `.claude/` é gerada por `python3 scripts/sync_claude.py` (Python 3.11 ou superior, sem dependências). Rode `python3 scripts/sync_claude.py --check` antes de publicar para confirmar que as duas versões estão iguais.

## Agentes e exemplos de pedidos

| Agente | Exemplo de pedido |
|---|---|
| `po_requisitos` | Compare a regra de cancelamento com o contrato e registre conflitos e critérios verificáveis. |
| `qa_myers` | Projete o smoke de reservas e casos manuais com massa, passos e esperados. |
| `qa_automacao` | Inspecione os casos aprovados e implemente a suíte Playwright na versão confirmada. |
| `delphi_fullstack` | Revise a importação Delphi e as conversões do adaptador legado. |
| `java_fullstack` | Audite transações do serviço Java e escreva os testes de integração solicitados. |
| `typescript_fullstack` | Compare a validação TypeScript do formulário com o contrato da API. |
| `python_fullstack` | Revise processamento de lotes e cubra os reenvios previstos no contrato. |
| `php_fullstack` | Inspecione as validações PHP do cadastro e o efeito na persistência. |
| `dotnet_fullstack` | Revise a fronteira transacional do serviço .NET e teste o rollback previsto. |
| `react_native` | Compare estados da tela mobile com as respostas do backend. |
| `oracle_db` | Revise constraints, PL/SQL e transações da gravação. |
| `sqlserver_db` | Inspecione a procedure e o isolamento de atualizações concorrentes. |
| `postgresql_db` | Revise a migração e verifique integridade e rollback. |
| `mysql_mariadb_db` | Confira chaves, collation e preservação dos dados. |
| `mongodb_db` | Revise índices e consistência das gravações conforme a regra de unicidade. |

## As oito skills

- `govern-software-quality` — fontes, taxonomia, métodos, categorias e regra de não suposição.

- `analyze-software-requirements` — requisitos, contratos, dados, estados e objetivos.

- `audit-software-development` — código, unidade, integração e legado.

- `validate-databases` — integridade, transações, concorrência e recuperação.

- `design-manual-software-tests` — plano, cenário, casos manuais e evidências.

- `automate-software-tests` — inspeção documental e automação na ferramenta confirmada.

- `assure-software-quality-process` — acompanhamento da qualidade e registro de decisões.

- `dutra-software-testing-practice` — texto integral do livro *Dominando a Prática de Testes de Software*, carregado pelos dois agentes de qualidade.

## Métodos e regras de QA

Use requisitos e contratos aprovados para estabelecer os resultados esperados. Se faltar um critério, limite, dado, ambiente ou SLA, formule a pergunta e avance nas verificações independentes. A taxonomia distingue métodos, abordagens, etapas, categorias e estratégias. Caixa-preta e caixa-branca são abordagens. Unidade, integração, função e sistema são etapas. Caixa cinza, no projeto, designa uma solução de integração ou desenvolvimento com acesso parcial ao código.

- **Particionamento equivalente (PE).** Separe classes válidas e inválidas e escolha representantes de cada comportamento.

- **Análise do valor limite (AVL) numérico.** Confirme extremos, inclusividade e menor passo. Para inteiros de 18 a 65 inclusive, um exemplo é 17, 18, 19, 40, 64, 65 e 66.

- **AVL não numérico.** Use classes de equivalência e dados reais de frequência, quando disponíveis. Considere vazio, nulo, espaços, formatos e caracteres conforme o domínio.

- **Causa e efeito e tabela de decisão.** Relacione condições e efeitos, verifique combinações e encaminhe lacunas para decisão.

- **Adivinhação de erros.** Use histórico e evidências para investigar hipóteses. Vincule o esperado à regra aprovada.

## Quinze categorias de teste de sistema

1. Implementação das funcionalidades

2. Performance ou desempenho

3. Carga ou volume

4. Stress

5. Armazenamento

6. Instalação

7. Configuração

8. Compatibilidade e conversão

9. Manutenção e suporte

10. Confiabilidade

11. Recuperação

12. Procedimentos

13. Segurança

14. Usabilidade

15. Documentação

Para cada categoria, registre objetivo, fonte, aplicabilidade, risco, método, ambiente, dados, evidência e responsável. Compare desempenho a metas aprovadas. Para carga, considere concorrência e volume acumulado. Automatize stress em ambiente controlado e autorizado, observando degradação, efeitos sobre transações, alertas e recuperação.

## Da inspeção à regressão

1. **Inspecione** requisitos, critérios, casos, dados e esperados antes de automatizar. Diferencie incoerência documental de falha observada no produto.

2. **Execute o smoke** de ponta a ponta após a liberação e no início da regressão, quando aplicável. Registre o último passo válido e continue os casos independentes.

3. **Documente os testes manuais** com pré-condições, massa, passos, esperados, pós-condições e limpeza. Para automação, confirme ferramenta e versão, ligue cada asserção à regra e mantenha dados reproduzíveis.

4. **Reteste as correções** e retome casos bloqueados. Execute a regressão impactada e amplie a cobertura conforme as dependências.

**Rastreabilidade** — fonte aprovada → regra → risco → método → cenário → caso → dado e passo → esperado → observado → evidência.

## Evidências, prioridades e certificação

Registre revisão, ambiente, data, passo, esperado, observado e evidência. Consolide cada caso como aprovado, reprovado, bloqueado ou não executado. Um defeito requer discrepância observada e esperado sustentado por fonte aprovada.

**GUT/Tilt.** A revisão consultada não documenta escala, cálculo ou tratamento de empates para GUT, nem uma definição operacional de Tilt. Use a definição aprovada do projeto quando fornecida. Até lá, registre impacto, evidência e a decisão pendente.

**Certificação de plataforma.** Confirme programa, autoridade, critérios, revisão e evidências exigidas. Relacione cada critério à verificação, ao desvio e ao parecer formal. A documentação do pacote não comprova certificação ou conformidade.

## Referências

- Myers, Sandler e Badgett, *The Art of Software Testing*. Métodos, casos e categorias de sistema. [Wiley](https://onlinelibrary.wiley.com/book/10.1002/9781119202486)

- Pressman e Maxim, *Software Engineering: A Practitioner's Approach*. Engenharia, arquitetura, revisões e integração. [McGraw Hill](https://www.mheducation.com/highered/product/Software-Engineering-A-Practitioners-Approach-Pressman.html)

- Sommerville, *Software Engineering*. Requisitos, validação, manutenção e confiabilidade. [Pearson](https://www.pearson.com/en-us/subject-catalog/p/software-engineering-theory-and-practice/P200000003258/9780137503148)

- Boehm, *A Spiral Model of Software Development and Enhancement*. Complemento para decisões orientadas a risco. [IEEE Computer](https://doi.org/10.1109/2.59)

- Rodolpho Dutra, *Dominando a Prática de Teste de Software*. Referência própria para aplicação prática, terminologia, documentação, AVL não numérico e TIUT. [Fontes do projeto](https://github.com/ByTheCulture-org/AI-Agents/blob/f87cb086c2f0a26a945cad513bcc5d3d9df3f0ed/docs/REFERENCIAS.md)

- IEEE 730-2026. A descrição pública orienta a skill de garantia da qualidade. [IEEE Standards Association](https://standards.ieee.org/ieee/730/10854/)

Complementares autorizados por papel: Beizer, Hetzel, Crispin e Gregory, *Software Engineering at Google*, Cohn, Crosby e Kepner e Tregoe. A lista completa, com o papel de cada obra, está em [fontes de conhecimento](docs/REFERENCIAS.md).

**Literatura nos agentes.** O livro de Rodolpho Dutra vai inteiro na skill dos agentes de qualidade. As demais obras têm, na skill de cada papel, um índice tema → páginas: o agente abre só as páginas do tema no repositório privado [AI-Agents-Literatura](https://github.com/ByTheCulture-org/AI-Agents-Literatura), que guarda o texto integral fora deste repositório público por direitos autorais. O índice é gerado por `python3 scripts/build_literature_index.py ../AI-Agents-Literatura`, seguido de `python3 scripts/sync_claude.py`. As obras que faltam no acervo estão em [lacunas da literatura](docs/LACUNAS-LITERATURA.md).

O projeto exclui ISTQB, BSTQB e derivados da base metodológica. Consulte a documentação oficial da versão confirmada para sintaxe, APIs e execução. Ao pedir uma atividade à IA, forneça os perfis, as skills e as fontes aprovadas do produto. Consulte também [a proveniência do projeto](docs/PROVENIENCIA.md) e [o catálogo de exemplos de defeitos](docs/BUGS.md).

## Como o Codex escolhe o modelo

O especialista é escolhido pela área. O modelo é escolhido pela dificuldade da tarefa. O [guia operacional para IA](AI-GUIDE.md) inclui o menu inicial, os critérios de escolha e exemplos. Se você abrir o repositório diretamente no Codex, o `AGENTS.md` aponta para esse fluxo. No Claude Code, o `CLAUDE.md` faz o mesmo papel. Para instalar em outro projeto, leve também o guia e integre as instruções do `AGENTS.md` às orientações já existentes.
