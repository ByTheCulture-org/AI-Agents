# Agentes de IA para desenvolvimento e qualidade

Projeto orientado à qualidade de software com **15 agentes Codex** e skills compartilhadas. A arquitetura reduz repetição: cada TOML define papel e especialidade, enquanto métodos, regras e fluxos ficam em .agents/skills e são carregados somente quando necessários.

## Agentes

| Grupo | Agentes |
|---|---|
| Requisitos | po_requisitos |
| Qualidade manual | qa_myers |
| Automação | qa_automacao |
| Desenvolvimento | delphi_fullstack, java_fullstack, typescript_fullstack, python_fullstack, php_fullstack, dotnet_fullstack, react_native |
| Banco de dados | oracle_db, sqlserver_db, postgresql_db, mysql_mariadb_db, mongodb_db |

## Skills ligadas aos agentes

| Skill | Responsabilidade |
|---|---|
| govern-software-quality | Fontes, taxonomia, métodos, dados, quinze categorias, smoke, regressão e não suposição |
| analyze-software-requirements | Inspeção de requisitos e regras de negócio |
| audit-software-development | Auditoria de código, unidade, integração e legado |
| validate-databases | Integridade, transações, concorrência, desempenho e recuperação |
| design-manual-software-tests | Plano, cenário, caso manual, evidência e relatório |
| automate-software-tests | Inspeção documental e automação Web, mobile, API e performance |

## Instalação no projeto

Copie .codex/agents e .agents/skills para a raiz do projeto que utilizará os agentes. Os TOML dependem das skills desta distribuição; não copie apenas um TOML sem as skills citadas nele.

## Regras centrais

- Myers, Pressman e Sommerville são fontes metodológicas primárias.
- O livro Dominando a Prática de Teste de Software é a fonte prática autorizada do projeto.
- Barry Boehm pode complementar risco e economia.
- ISTQB e BSTQB são proibidos.
- Não inventar nem presumir nenhuma informação.
- Usar "métodos", "abordagens", "etapas", "categorias" e "estratégias" conforme a taxonomia.
- Caixa cinza é solução de desenvolvimento, não abordagem de teste.
- O agente de desenvolvimento audita código e cria testes unitários e de integração quando solicitado.
- O agente manual cria documentação de testes.
- O agente de automação primeiro compara requisitos e documentos de teste; depois automatiza com a ferramenta informada pelo usuário.
- Sem ferramenta informada, perguntar.
- Continuar toda verificação independente viável após falha ou showstopper.

Consulte docs/REFERENCIAS.md para fontes e documentação oficial, docs/PROVENIENCIA.md para a evolução da arquitetura e docs/BUGS.md para o catálogo de defeitos.

## Solicitações mínimas

Informe módulo, revisão, fonte da regra, ambiente, escopo e entrega desejada. Para automação, informe também a ferramenta. Se algum dado necessário faltar, o agente deve perguntar e aguardar antes da decisão dependente.
## Garantia da qualidade ao longo do ciclo

A skill `assure-software-quality-process` complementa os 15 agentes: estabelece objetivo e responsáveis, planeja atividades, acompanha desvios, registra execução e sustenta conclusões com evidências. Preserva os métodos, etapas e quinze categorias existentes. A orientação foi elaborada a partir da descrição pública da IEEE 730-2026; não declara conformidade integral com a norma nem incorpora o texto do PDF licenciado.
