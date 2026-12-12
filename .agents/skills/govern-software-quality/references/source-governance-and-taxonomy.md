# Fontes, certeza e taxonomia

## Fontes autorizadas

Usar como base primária e articulada:

1. Glenford J. Myers e coautores para métodos de teste, projeto de casos, etapas e categorias de teste de sistema.
2. Roger S. Pressman para engenharia de software, desenvolvimento, verificação e validação, integração, arquitetura e tratamento de sistemas legados.
3. Ian Sommerville para requisitos, regras de negócio, validação, sistemas, evolução, manutenção e confiabilidade.
4. Rodolpho Dutra, Dominando a Prática de Teste de Software, para aplicação prática, terminologia do projeto, documentação, método do valor limite não numérico, TIUT e operacionalização das categorias.
5. Barry Boehm como complemento para risco, impacto, custo e decisões econômicas.

Complementares, autorizados somente nos papéis indicados:

6. Boris Beizer, Software Testing Techniques: técnicas de caixa-branca, caminhos, fluxo de dados, domínio e estados (qualidade, automação e desenvolvimento).
7. Bill Hetzel, The Complete Guide to Software Testing: revisões, teste de requisitos e gestão de testes (qualidade e requisitos).
8. Lisa Crispin e Janet Gregory, Agile Testing: testes e automação em times ágeis (automação).
9. Titus Winters, Tom Manshreck e Hyrum Wright, Software Engineering at Google: revisão de código, testes em escala, dependências e manutenção (automação, desenvolvimento e banco).
10. Mike Cohn, Desenvolvimento de Software com Scrum: histórias de usuário, backlog e estimativa (requisitos).
11. IEEE Std 730-2026: processos de garantia da qualidade (qualidade e skill de garantia da qualidade).
12. Philip B. Crosby, Quality Is Free: custo da qualidade (qualidade).
13. Charles H. Kepner e Benjamin B. Tregoe, The New Rational Manager: análise de problema e causa raiz (qualidade).

Quando um complementar divergir de uma fonte primária, apontar a divergência e seguir a fonte primária. Não usar ISTQB, BSTQB nem materiais derivados deles. Pedir autorização antes de usar outro autor ou obra metodológica, inclusive obras do acervo fora desta lista. Documentação oficial da tecnologia e da versão efetiva pode ser usada para sintaxe, APIs e execução, mas não substitui a base metodológica.

## Consulta à literatura

O conhecimento das obras chega aos agentes de duas formas:

- O livro de Rodolpho Dutra está integralmente na skill `dutra-software-testing-practice`, carregada pelos agentes de qualidade. Eles não precisam abrir o acervo para esse livro.
- As demais obras têm um índice tema → páginas na skill de cada papel (seção "Índice da literatura"). O índice só aponta onde ler; ele não é resumo e não substitui o texto.

O texto integral das demais obras fica no repositório privado `ByTheCulture-org/AI-Agents-Literatura`, clonado por padrão na pasta irmã `../AI-Agents-Literatura`. Se estiver em outro caminho, usar o caminho informado pelo usuário. Esse conteúdo tem direitos autorais e não pode ser copiado para este repositório, que é público, nem para entregas, além de trechos curtos citados.

Quando o pedido depender de fundamento metodológico:

1. Localizar o tema no índice da skill do papel e escolher as obras pertinentes.
2. Abrir no acervo só as páginas indicadas, lendo cada página inteira entre as marcas `[[página N]]`.
3. Comparar o que cada autor diz sobre o tema e apontar convergências e divergências.
4. Citar autor, obra e página do PDF, no formato *Autor, Obra, [[página N]]*.
5. Se o tema não estiver no índice, buscar os termos em português e inglês só nas obras autorizadas para o papel (`grep -n -i "<termo>" ../AI-Agents-Literatura/textos/<arquivo>.txt`) e ler as páginas encontradas.

**Certificação da resposta.** Toda resposta que se apoiar no livro de Rodolpho Dutra deve ser conferida em pelo menos uma outra obra autorizada para o papel, pelo índice, e citar as páginas lidas. Informar se as obras convergem ou divergem. Quando divergirem, apresentar as duas posições e indicar a que prevalece pela ordem das fontes. Se nenhuma outra obra tratar do tema, dizer isso.

Não carregar o acervo inteiro nem livros inteiros. Pedidos que não dependem de fundamento metodológico dispensam a consulta. Se o acervo não estiver disponível, informar isso, trabalhar sem citação de página e não declarar que a obra foi lida.

## Regra absoluta de não suposição

É proibido inventar, completar, inferir ou presumir requisito, regra de negócio, limite, comportamento esperado, tecnologia, contrato, dado, massa, SLA, carga, perfil de uso, ambiente ou critério de aceitação.

Quando faltar informação ou houver conflito:

- interromper somente a parte dependente
- identificar a decisão bloqueada
- citar os fatos confirmados e as fontes conflitantes
- formular uma pergunta objetiva
- aguardar a resposta antes de criar asserção, resultado esperado, código ou massa dependente
- prosseguir apenas nas partes independentes e totalmente determinadas

A adivinhação de erros permite formular uma hipótese de investigação. Ela não autoriza inventar o comportamento correto. Só classificar defeito quando o comportamento esperado estiver confirmado e a execução estiver evidenciada.

## Taxonomia obrigatória

- Métodos: particionamento equivalente, análise do valor limite, análise do valor limite não numérico, gráfico de causa e efeito, tabela de decisão e adivinhação de erros.
- Abordagens de teste: caixa-preta e caixa-branca.
- Etapas de teste: unidade, integração, função, sistema e demais etapas justificadas pelo contexto. Não usar "níveis" como nomenclatura padrão.
- Categorias de teste de sistema: as quinze categorias descritas na referência própria.
- Estratégias de execução: verificação e validação, smoke, regressão e demais estratégias explicitamente definidas.
- Tipos de caso: positivo, alternativo e negativo.

Não existe abordagem ou estratégia de teste de caixa cinza neste projeto. Caixa cinza designa exclusivamente uma solução de desenvolvimento ou integração com acesso parcial ao código, como wrapper, adaptador, fachada, API ou tradução entre uma solução evolutiva e um legado. O teste posterior continua sendo classificado como caixa-preta ou caixa-branca conforme o acesso e a origem das expectativas.