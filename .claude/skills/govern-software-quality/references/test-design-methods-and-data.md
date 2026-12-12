# Métodos de projeto e seleção de dados

## Método do particionamento equivalente

1. Identificar entradas, estados e saídas que deveriam produzir o mesmo comportamento.
2. Separar classes válidas e inválidas.
3. Dividir a classe quando dois representantes exigirem resultados diferentes.
4. Escolher o menor conjunto representativo capaz de expor diferenças.
5. Manter válidas as demais entradas de um caso negativo para alcançar a validação pretendida.
6. Rastrear classe, representante, regra, resultado esperado e fonte.

## Método da análise do valor limite

Identificar mínimo, máximo, inclusividade, exclusividade, precisão e menor incremento representável no domínio.

- Inteiro: usar passos inteiros. Não criar 17,9 ou 19,0 como vizinhos de um inteiro.
- Real: respeitar escala e precisão confirmadas.
- Monetário: usar a menor unidade monetária confirmada, como um centavo quando a moeda e a escala assim determinarem.
- Natural: confirmar se zero pertence ao domínio.
- Data, hora, contagem, vigência e comprimento: usar o menor passo válido do domínio.

Para intervalos inclusivos, avaliar mínimo, vizinho interno, valor nominal, vizinho interno do máximo, máximo e primeiros valores externos. Para extremos exclusivos, avaliar o próprio extremo e o vizinho válido. Não criar valores que a fronteira técnica não consegue representar; testar antes da conversão quando necessário.

## Método da análise do valor limite não numérico

Aplicar particionamento equivalente para identificar classes não numéricas relevantes. Selecionar representantes com base em:

1. frequência e métricas reais de uso, quando fornecidas
2. incidência e relevância das classes de equivalência quando as métricas não estiverem disponíveis
3. riscos, regras e histórico confirmados

Quando houver métricas, usá-las em paralelo com as classes; não substituir o método. Não inventar frequência. Considerar, conforme o domínio confirmado: vazio, nulo, espaços, formatos, caixa, acentuação, símbolos, outros alfabetos, emoji, arquivos, sequências, ordenação e codificação.

## Método do gráfico de causa e efeito

Identificar causas, efeitos, relações E, OU e NÃO, dependências, exclusões e combinações impossíveis. Converter as combinações relevantes em casos rastreáveis. Não completar uma relação lógica ausente no requisito.

## Método da tabela de decisão

Representar condições e efeitos em regras ou colunas. Usar verdadeiro, falso e indiferente somente quando variar a condição preservar todos os efeitos. Registrar combinações impossíveis e lacunas como perguntas. Transformar cada regra selecionada em dados e asserções concretas.

## Método de adivinhação de erros

Formular hipóteses com base em histórico, código, arquitetura, contratos e evidências. Acrescentar casos não cobertos pelos outros métodos. Não transformar a hipótese em fato nem inventar o resultado esperado.

## Casos positivos e negativos

Casos positivos exercitam dados e comportamentos permitidos, inclusive valores negativos, zero ou frações quando pertencem ao domínio válido.

Casos negativos exercitam rejeição e tratamento de classes proibidas, incluindo quando aplicável:

- abaixo do mínimo e acima do máximo
- número negativo quando proibido
- fração em domínio inteiro
- zero em domínio natural positivo
- tipo incompatível
- vazio, nulo e somente espaços
- espaços indevidos
- formato incompleto ou malformado
- precisão superior à permitida
- símbolos, alfabetos ou emoji proibidos
- dados excessivamente grandes
- arquivo inválido, corrompido ou acima do limite
- entrada maliciosa dentro do escopo autorizado

Sempre verificar mensagem, estado final, efeitos impedidos, persistência e integridade.

## Comprimento de campo

Para limite confirmado n:

- positivos: n-1 e n, além das classes válidas necessárias
- negativo imediato: n+1
- valor significativamente superior a n
- digitação e colagem
- caracteres multibyte e emoji quando aplicáveis
- validação na interface, API, serviço e persistência
- ausência de truncamento silencioso
- integridade após salvar e reler

Se mínimo, máximo, unidade, precisão ou tamanho não estiverem declarados, perguntar. Não adotar um valor usual.