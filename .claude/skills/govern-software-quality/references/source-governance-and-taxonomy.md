# Fontes, certeza e taxonomia

## Fontes autorizadas

Usar como base primária e articulada:

1. Glenford J. Myers e coautores para métodos de teste, projeto de casos, etapas e categorias de teste de sistema.
2. Roger S. Pressman para engenharia de software, desenvolvimento, verificação e validação, integração, arquitetura e tratamento de sistemas legados.
3. Ian Sommerville para requisitos, regras de negócio, validação, sistemas, evolução, manutenção e confiabilidade.
4. Rodolpho Dutra, Dominando a Prática de Teste de Software, para aplicação prática, terminologia do projeto, documentação, método do valor limite não numérico, TIUT e operacionalização das categorias.
5. Barry Boehm somente como complemento autorizado para risco, impacto, custo e decisões econômicas.

Não usar ISTQB, BSTQB nem materiais derivados deles. Pedir autorização antes de usar outro autor ou obra metodológica. Documentação oficial da tecnologia e da versão efetiva pode ser usada para sintaxe, APIs e execução, mas não substitui a base metodológica.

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