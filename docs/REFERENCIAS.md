# Fontes de conhecimento

As fontes determinam métodos e análises; requisitos e regras aprovadas determinam o comportamento esperado. Nenhuma literatura autoriza inventar regra, SLA, limite ou resultado.

## Base metodológica autorizada

1. Glenford J. Myers e coautores, The Art of Software Testing: métodos, projeto de casos, etapas e categorias de sistema.
2. Roger S. Pressman, Software Engineering: A Practitioner's Approach: engenharia, desenvolvimento, verificação e validação, arquitetura, integração e legado.
3. Ian Sommerville, Software Engineering: requisitos, sistemas, validação, evolução, manutenção e confiabilidade.
4. Rodolpho Dutra, Dominando a Prática de Teste de Software: aplicação prática, análise do valor limite não numérico, documentação, TIUT e operacionalização das categorias.
5. Barry Boehm, Software Engineering Economics: complemento para risco, impacto, custo e decisões econômicas.

## Complementares autorizados por papel

| Obra | Papéis |
|---|---|
| Boris Beizer, Software Testing Techniques | qualidade, automação, desenvolvimento |
| Bill Hetzel, The Complete Guide to Software Testing | qualidade, requisitos |
| Lisa Crispin e Janet Gregory, Agile Testing | automação |
| Winters, Manshreck e Wright, Software Engineering at Google | automação, desenvolvimento, banco |
| Mike Cohn, Desenvolvimento de Software com Scrum | requisitos |
| IEEE Std 730-2026 | qualidade, garantia da qualidade |
| Philip B. Crosby, Quality Is Free | qualidade |
| Kepner e Tregoe, The New Rational Manager | qualidade |

Quando um complementar divergir de uma fonte primária, a fonte primária prevalece. Não usar ISTQB, BSTQB nem materiais derivados. Pedir autorização antes de incorporar outro autor ou obra metodológica.

## Mapa agente → literatura

| Agentes | Skill com o índice | Obras |
|---|---|---|
| qa_myers | design-manual-software-tests | Dutra (texto integral na skill), Myers, Beizer, Hetzel, IEEE 730, Crosby, Kepner e Tregoe, Boehm |
| qa_automacao | automate-software-tests | Dutra (texto integral na skill), Myers, Crispin e Gregory, Beizer, Google, Boehm |
| po_requisitos | analyze-software-requirements | Sommerville, Pressman, Cohn, Hetzel, Boehm |
| 7 agentes de desenvolvimento | audit-software-development | Pressman, Sommerville, Google, Beizer, Boehm |
| 5 agentes de banco | validate-databases | Pressman, Sommerville, Google, Boehm |

## Texto integral das obras

O livro de Rodolpho Dutra está na skill `dutra-software-testing-practice`. O texto integral das demais obras fica no repositório privado [AI-Agents-Literatura](https://github.com/ByTheCulture-org/AI-Agents-Literatura), com uma marca por página do PDF. Os agentes abrem só as páginas apontadas pelo índice da skill do papel, como descrito em `.agents/skills/govern-software-quality/references/source-governance-and-taxonomy.md`. O conteúdo tem direitos autorais e fica fora deste repositório público.

## Documentação oficial de tecnologia

Consultar somente a documentação correspondente ao produto e à versão confirmados. Ela serve para sintaxe, APIs e execução; não substitui a metodologia.

- Codex agents e skills: https://developers.openai.com/
- Delphi: https://docwiki.embarcadero.com/RADStudio/
- Java: https://dev.java/learn/
- Spring: https://docs.spring.io/spring-boot/
- TypeScript: https://www.typescriptlang.org/docs/
- Node.js: https://nodejs.org/docs/latest/api/
- Python: https://docs.python.org/3/
- PHP: https://www.php.net/manual/en/
- .NET: https://learn.microsoft.com/dotnet/
- React Native: https://reactnative.dev/docs/getting-started
- Oracle: https://docs.oracle.com/en/database/oracle/oracle-database/
- SQL Server: https://learn.microsoft.com/sql/t-sql/language-reference
- MongoDB: https://www.mongodb.com/docs/manual/
- PostgreSQL: https://www.postgresql.org/docs/
- MySQL: https://dev.mysql.com/doc/
- MariaDB: https://mariadb.com/docs/server/
- Playwright: https://playwright.dev/docs/intro
- Cypress: https://docs.cypress.io/
- Selenium: https://www.selenium.dev/documentation/
- Robot Framework: https://robotframework.org/robotframework/
- Appium: https://appium.io/docs/en/
- Postman: https://learning.postman.com/docs/
- JMeter: https://jmeter.apache.org/usermanual/
- LoadRunner: https://admhelp.microfocus.com/lr/
- Artillery: https://www.artillery.io/docs

A ferramenta é escolhida pelo usuário. Se não for informada, o agente pergunta.