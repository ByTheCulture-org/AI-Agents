# Agentes de IA para desenvolvimento e qualidade

Perfis independentes para projetos de qualquer setor, linguagem e arquitetura. O pacote traz **14 agentes Codex**: requisitos, QA, sete especialidades de desenvolvimento e cinco de banco de dados. Cada perfil detecta a stack e a versão efetivas do projeto, usa regras aprovadas como fonte do resultado esperado e entrega evidências verificáveis.

## Perfis

| Área | Agente | Quando usar |
|---|---|---|
| Requisitos | `po_requisitos` | Inventário de cards, critérios, lacunas e rastreabilidade |
| Qualidade | `qa_myers` | Smoke, casos manuais passo a passo, cobertura ampliada e bugs |
| Desenvolvimento | `delphi_fullstack` | Delphi e integrações |
| Desenvolvimento | `java_fullstack` | Java e frontend existente |
| Desenvolvimento | `typescript_fullstack` | JavaScript/TypeScript, Node.js e frontend web |
| Desenvolvimento | `python_fullstack` | Python, APIs e aplicações web |
| Desenvolvimento | `php_fullstack` | PHP moderno ou legado |
| Desenvolvimento | `dotnet_fullstack` | C#/.NET e frontend existente |
| Mobile | `react_native` | Aplicativo Android/iOS e contrato com qualquer backend |
| Dados | `oracle_db` | Oracle SQL/PL/SQL |
| Dados | `sqlserver_db` | Microsoft SQL Server/T-SQL |
| Dados | `mongodb_db` | Documentos, Query API e aggregation |
| Dados | `postgresql_db` | PostgreSQL SQL/PL/pgSQL |
| Dados | `mysql_mariadb_db` | MySQL ou MariaDB, distinguindo produto e versão |

SQL é uma linguagem, não um produto. Se o motor real for outro, não force a especialidade errada. Retorne a lacuna ou use um agente geral com a documentação oficial do motor.

## Instalação

Copie somente os arquivos TOML desejados de `.codex/agents/` para a mesma pasta na raiz do repositório do projeto e abra uma nova sessão Codex. Os perfis também podem ser instalados em `~/.codex/agents/` para uso pessoal, se o usuário escolher fazê-lo. Esta distribuição não instala nada automaticamente. Cada TOML é autônomo e não depende de arquivos adicionais deste repositório. A definição usa os campos `name`, `description` e `developer_instructions` da configuração oficial dos subagentes Codex.

Para atuar em um projeto, forneça o repositório/revisão, módulo, objetivo verificável, fonte da regra, ambiente autorizado e o tipo de entrega. Informe o que é desconhecido. O agente investiga as versões e convenções reais antes de propor código ou testes. Não confunda roteiro criado com teste executado.

## Exemplos de pedidos

**PO isolado**

> Use somente po_requisitos. Confira [cards ou épico] na revisão [commit]. Entregue a matriz por critério, implementação, teste e evidência, além das perguntas sobre regras incompletas.

**Dev isolado**

> Use somente [agente de desenvolvimento] no módulo [nome]. A regra aprovada está em [fonte]. Crie e execute testes de unidade para [rotina] e testes de integração para [contrato] no escopo [arquivos]. Entregue mudanças, comando e resultado. Não corrija o produto nesta tarefa.

**Banco isolado**

> Use somente [agente de banco] para verificar [operação] no ambiente de teste [nome]. Prepare massa, execute a chamada real, confira retorno e persistência e entregue preparação, consultas, limpeza, resultados e riscos. Não use produção.

**Mobile com backend variável**

> Use react_native para [jornada] na revisão [commit] e [agente do backend] para o contrato [API]. Confiram versões, entrada, resposta, erro, persistência e evidências em cada lado. Informem separadamente o que foi testado em Android e iOS.

**QA manual**

> Use qa_myers com os critérios aprovados em [fonte] para [jornada]. Entregue primeiro o smoke com massa válida mínima. Depois, a cobertura ampliada positiva, alternativa e negativa. Vincule cada caso ao critério e deixe o resultado de execução pendente.

**Integração de times**

> Compare as entregas do produtor [revisão] e consumidor [revisão]. Confira contrato em ambos os lados, execute a troca real com massa aprovada e verifique o efeito no destino. Entregue evidências por versão, bugs, bloqueios e riscos.

## Regras de trabalho

- Rastreie item → critério → módulo → código → teste → evidência. Inclua itens incompletos.
- Distinga análise do código, teste criado, execução observada e aceite de negócio.
- Comece pelo smoke do caminho feliz e amplie para positivos adicionais, alternativos e negativos viáveis. Aplique equivalência, limites, causa e efeito e tabela de decisão quando fizerem sentido.
- Para caixa branca, exercite condições, caminhos, laços, estado, exceções e contratos. Para caixa preta, derive entradas e expectativas da regra aprovada.
- Diante de showstopper, registre a falha, bloqueie apenas passos dependentes e execute toda a suíte independente viável. Conclua com um relatório único e contagem por situação.
- Não amplie nem reduza o escopo por conta própria. Devolva perguntas específicas quando uma regra impedir uma decisão. Não invente evidência.
- Cada profissional pode usar seu agente isoladamente. A integração entre módulos compara contrato, versões e resultados dos dois lados.

O [catálogo de bugs](docs/BUGS.md) traz exemplos por nível. As [referências](docs/REFERENCIAS.md) orientam a consulta de literatura e documentação oficial de cada stack. A [proveniência](docs/PROVENIENCIA.md) mostra o que foi preservado dos quatro agentes originais e o que foi acrescentado.

## Modelo de caso manual

Preencha ID, título, módulo, cenário, critério, objetivo, classificação, descrição, pré-requisitos, DoR, pós-condições, DoD e resultado final. Uma ação por linha:

| Passo | Ação planejada | Massa | Esperado | Ação realizada | Obtido | Evidência |
|---|---|---|---|---|---|---|
| 1 | [ação concreta] | [valor aprovado] | [efeito verificável] | | | |

A pessoa de QA preenche as três últimas colunas durante a execução. Não use Gherkin como formato do caso.

## Priorização TIUT

Quando houver pesos e notas aprovados, apresente Tipo × Impacto × Urgência × Tendência, com justificativa para cada fator. Deixe pontuação pendente se faltar evidência. O PO ou analista valida a prioridade final. Não atribua gravidade ou prioridade automaticamente com base apenas no nome do bug.

## Limites de validação

Os arquivos são instruções para agentes; sua presença no repositório não comprova que os testes de um projeto passaram. Valide os perfis em um repositório de exemplo e revise as respostas, especialmente o reconhecimento de stack, as perguntas sobre regra incompleta e a separação entre teste planejado e executado.
