---
name: dutra-software-testing-practice
description: Texto integral do livro Dominando a Prática de Testes de Software, de Rodolpho Dutra, com marca por página. Usar pelos agentes de qualidade (qa_myers e qa_automacao) como fonte prática do projeto, sem precisar abrir o acervo.
---

# Dominando a Prática de Testes de Software (Rodolpho Dutra)

Texto integral do livro, sem resumo, extraído do PDF original. Cada página começa com `[[página N]]` (página do PDF). Citar como *Dutra, Dominando a Prática de Testes de Software, [[página N]]*.

O PDF é diagramado em colunas, então em algumas páginas o texto de duas colunas aparece intercalado. Em caso de dúvida sobre a leitura de uma página, consultar o mesmo arquivo no acervo `AI-Agents-Literatura/textos/dutra-dominando-a-pratica-de-testes-de-software.txt` ou perguntar ao usuário.

## Certificação obrigatória

Este livro é a base prática, mas não basta sozinho. Antes de concluir uma resposta apoiada nele, conferir o mesmo tema em pelo menos uma outra obra pelo índice da skill do papel, ler as páginas indicadas no acervo e citar Dutra e a outra obra com as páginas. Informar convergências e divergências, conforme a seção "Consulta à literatura" da governança comum.

## Erratas identificadas (o texto abaixo não foi alterado)

- Lógica booleana, exercício 03 b: com A = V, B = F e C = F, D = Não(A OU B) OU ((Não B) E (Não C)) resulta V; o livro indica F.
- Particionamento equivalente, exercício 02 c: 1 não é número primo.
- Particionamento equivalente, exercício 03 a e b: as classes de números pares, ímpares e primos estão trocadas, e 0 aparece entre os inteiros positivos.
- Particionamento equivalente, exercício 02 b: geografia aparece entre as disciplinas exatas.

Não ensinar nem reproduzir esses resultados como corretos.

## Texto integral

[[página 1]]
Dominando a prática de
TESTES DE SOFTWARE

[[página 2]]
Introdução
Propósito

Objetivo

Fomentar mudanças no modelo de

Consolidação de Nomenclatura;

aprendizado atual transformando a

Consolidação da teoria com práticas do

tradição oral em tradição escrita

mercado;

(conhecimento baseado em estudos a
partir da escrita e da leitura);
Consolidar a disciplina de qualidade de
software como parte fundamental no
ciclo de desenvolvimento de software,
hoje os testes frequentemente são
sonegados.

Apresentar todos os assuntos
necessários para a atuação de um
profissional de qualidade de software.
Viabilizar a transformação pessoal e
profissional das pessoas;
Habilitar pessoas para entrada no
mercado de trabalho de TI;
Capacitar profissionais que já trabalham
com TI.

Oportunidade profissional
Testes manuais, o assunto fora de moda;
Automatizadores e o conhecimento da teoria;
Mercado aquecido.

[[página 3]]
Hardware e Software

Hardware

Software

Componentes, internos ou periféricos dos

Códigos compilados e/ou interpretados que

computadores ou dispositivos.

direcionam o trabalho dos dispositivos.

[[página 4]]
Desenvolvimento de Software
O que é?

Objetivo

Alcance

A partir das necessidades

Apoiar na resolução dos

Um software tem o

dos usuários, mover ideias

problemas dos usuários de

potencial de atingir milhões

do conceitual para um

forma eficaz e eficiente.

de usuários em diversos

produto concreto.

lugares, inclusive no
espaço.

Desenvolver um software é sempre uma oportunidade para ajudar pessoas!

[[página 5]]
Camadas do desenvolvimento

Camada de backend

Camada de frontend

Camada bastidora do software, é responsável

É a camada que o usuário visualiza com

por processar os dados e realizar os objetivos do

navegação, campos e botões. É responsável pelo

programa.

layout e usabilidade.

[[página 6]]
Outras camadas do desenvolvimento
Camada de negócio
Tem o objetivo de encapsular a lógica do negócio, nela estão as funções e regras de todo o
negócio. Se algo não está correto ou é impossível, essa camada avalia a regra e retorna um
resultado adequado.

Camada de infraestrutura
Essa camada fornece os recursos necessários para hospedar, gerenciar e executar aplicativos de
software de forma eficiente e confiável, ela abrange recursos como servidores, redes, bancos de
dados, sistemas operacionais, serviços de armazenamento e outros componentes de hardware
e software.

Camada de dados
A camada onde ocorre o gerenciamento dos dados de um sistema. Possibilita a interação com
os dados, envolvendo o uso de bancos de dados, sistemas de arquivos ou outras tecnologias de
armazenamento.

Camada de Voz
Camada que lida com a transmissão, recepção e processamento de dados de voz em uma rede
de telecomunicações.

[[página 7]]
Qualidade de software
Características
Área de estudos de TI considerada não transitória ou pouco transitória;
Só evolui quando sensibilizada;
The art of software testing - Glenford Myers - Edições: 1979, 2004, 2011 - e continua atual.

Core (núcleo) da Qualidade de Software
Teoria relativamente pequena e bem estruturada;
Acoplam conteúdos sem lógica ou já descritos de forma mais simples e de fácil aplicação.
Exemplos: caixa cinza, teste de sanidade, ciclo de vida dos testes de software.

O que define um software com qualidade?
Faz o que foi projetado pra fazer e nada além disso.

Por que contemplar qualidade ao desenvolvimento de softwares?
Preservar/melhorar a imagem da empresa;
Manter a lealdade dos clientes;
Atender as expectativas dos usuários.

Impactos dos softwares ruins
Causam decepção e frustração;
Pequenos problemas podem ser irrelevantes, grandes bugs geram desde perda de receita,
abandono de usuários/clientes e danos às pessoas.

[[página 8]]
Gestão de Qualidade de software
Gestão da qualidade de software
Contempla teoria e prática que direcionam, controlam e garantem o produto resultante da
engenharia de software em relação à qualidade;
Engloba garantia e controle de qualidade.

Controle de qualidade de software

Garantia de qualidade de software

É o conjunto de ações da engenharia de

Contempla métodos, técnicas, processos,

software que certificam que o produto

instruções etc;

atingiu suas metas de qualidade.

Engloba controle de qualidade;
Mede baseado em métricas e confecciona e
disponibiliza relatórios.

Garantia e controle de qualidade de software
Basicamente:

1

Garantia de qualidade diz o que deve
ser feito e como tem que ser feito;

Controle de qualidade realiza;

2
3

Garantia de qualidade verifica e valida,
disponibiliza documentos, evidencia
resultados que comprovam os níveis
de qualidade acordados.

[[página 9]]
É importante contemplar qualidade nos
projetos?
Vazamento de gás tóxico em
Bhopal, na Índia, em 1984
Produtos químicos na usina armazenados
em tanques que não atendiam aos padrões
de segurança;
Não havia sistemas eficazes para detectar e
prevenir vazamentos;
8000 mortos em 72 horas.

Explosão do reator nuclear de
Chernobyl em 1986
Erros humanos durante um teste de
segurança;
Deficiências de design e manutenção no
reator;
Durante o teste, os operadores desligaram
os sistemas de segurança, levando a uma
reação descontrolada no núcleo do reator
que aqueceu até explodir, liberando uma
enorme quantidade de material radioativo
na atmosfera.

[[página 10]]
Acidente do foguete Ariane 5 em
1996
Explosão do ônibus espacial
Challenger em 1986

A explosão foi causada por um erro no
sistema de controle de voo, que foi herdado
do foguete Ariane 4 e não foi atualizado

Falha no sistema de vedação do foguete

para as características do Ariane 5. o

propulsor permitiu que gases quentes

software possua um erro relacionado à

escapassem e entrassem em contato com o

conversão de números ponto flutuantes de

tanque externo de combustível, causando a

64 bits em números de 16 bits, e isto

explosão;

ultrapassava a capacidade de computação

As investigações apontaram que a NASA

do foguete;

sabia do problema mas não o tratou

O acidente resultou na perda de quatro

adequadamente.

satélites avaliados em US $ 500 milhões.

Falha no sistema de freios do
trem de alta velocidade
Shinkansen no Japão em 2005

Tesla Model X colide com uma
barreira na Califórnia, em 2018
O sistema de piloto automático não

O trem colidiu com um caminhão que havia

conseguiu detectar a barreira. Um relatório

caído em uma das pistas após os freios de

da NTSB (National Transportation Safety

emergência não funcionarem;

Board) apontou falhas no sistema de alerta

As causas foram pastilhas de freio de baixa
qualidade e um processo de testes não
adequado para detectar esse tipo de
problema.

de motorista inativo, que não alertou o
motorista para retomar o controle do carro
antes do acidente;
A NTSB criticou a empresa por não testar
adequadamente a interação do sistema de
piloto automático com o motorista e o
ambiente, e por não ter um sistema de
monitoramento de motorista mais eficaz.

[[página 11]]
Teste de software
O que é teste de software?

Elementos do teste de software

Processo destrutivo ou série de

Teoria;

processos destrutivos com a finalidade

Aspectos psicológicos;

de encontrar erros.

Objetivo
Apontar erros! Demonstrar que o

criatividade.

O que ele responde? E o que ele
garante?

software não funciona conforme

Responde se o software funciona de

planejado, isto é, de acordo com as

acordo com as especificações e

especificações e objetivos.

objetivos;
Não garante! Certifica que o software é
funcional, previsível, que atende as
expectativas dos usuários e
razoavelmente livre de erros.

Características

Verdade Inevitável

É uma tarefa técnica, mas não uma

Por mais capacitado que seja o time de

ciência exata;

QA, por mais bem testado que tenha

Apoiada pelo planejamento de recursos:

sido, o usuário comum vai quebrar seu

financeiro, humano e temporal.

software em um curto período de uso!

Testes, Depuração (Debug) e correção (Fix)
Teste mostra os bugs;
Debug identifica a causa e o local no código;
Fix corrige efetivamente o erro.

[[página 12]]
Psicologia humana e os testes de
softwares
Testar com o viés de um processo que garanta a qualidade orienta para o objetivo impossível
de encontrar erros: então não há razão para testá-lo se ele já é livre de erros.
E esta é uma das considerações da psicologia humana para o universo dos testes de software.
Os seres humanos costumam ter um desempenho ruim quando realizam atividades que
sabem ser inviáveis ou impossíveis.
Definir o teste como o processo de descoberta de erros em um software nos força a criar
gatilhos mentais para tornar a tarefa viável, superando este obstáculo psicológico.

Desenvolvedores e os testes funcionais
Ambientes tóxicos fazem com que o psicológico dos desenvolvedores mude, as causas são:
Cobranças desnecessárias;
Exposição de erros e caça às bruxas;
Vontade do desenvolvedor de corrigir logo os bugs se livrando do problema.

Subvalorização dos testes
O desenvolvimento constrói, e os testes destroem e entregam erros, ninguém gosta de
receber problemas (ainda mais pagando!);
A tendência é que poucos recursos sejam investidos para poucos erros serem entregues
(mas o usuário vai encontrar os bugs!).

[[página 13]]
Regras de ouro dos testes de software
1
A empresa não deve testar sua
própria entrega

2

O desenvolvedor não deve
testar sua própria entrega
Criar gatilho mental para expor
seus próprios erros;
Conhece o código, teste viciado;

Mesmos motivos do
desenvolvedor;

Medo de represálias;

Sonegar qualidade frente ao prazo

Entendimento errado dos

para a entrega.

requisitos.

3

Criatividade é fundamental
para o sucesso dos desafios
intelectuais que a disciplina
testes de softwares nos
apresenta
Testar é atividade técnica, mas não

Sempre planejar um esforço de
teste considerando que erros
serão encontrados!

4

é ciência exata;
A criatividade para testar
provavelmente é maior que a
quantidade de criatividade

Pensar que tudo está correto

aplicada no desenvolvimento.

prejudica a qualidade dos testes e
das entregas.

5

Evitar criar casos de testes
descartáveis
Alto investimento para se jogar

Escrever casos de testes
positivos, alternativos e
negativos, informando seus
respectivos resultados
esperados.
Se você não sabe onde quer
chegar qualquer caminho serve

6

7

fora.

Inspecionar, verificar e validar
cada teste

(Gato de Cheshire - Alice no país
Rodar os testes sem verificar e

das maravilhas).

validar o resultado não adianta.

Continuar investindo esforços
de testes nos módulos onde a
maior quantidade de erros foi
encontrada

8

Proporção de Pareto, 80% dos

9

bugs estão em 20% do código dos
sistemas.

Se no início dos testes tudo
parecer bem, está na hora de
revisar seu plano de testes
Se nenhum ou poucos bugs são
encontrados no início dos testes, é
sinal que seus testes estão com
baixa probabilidade de encontrar
erros ou a quantidade é
insuficiente: é hora de revisar seu
plano de teste.

[[página 14]]
Abordagens de testes
Caixa branca

Caixa preta

Conhecida como testes não funcionais ou

Conhecida como testes funcionais, orientado

abordagem estrutural.

a dados ou testes de ordem superior.

Características

Características

Mais efetivo quando escrito e executado

Considera o sistema como uma caixa

pelo próprio desenvolvedor;

preta onde comportamento interno e a

Testa o código a nível de componente,

estrutura do programa são abstraídos;

i.e., os caminhos lógicos e estruturas de

O objetivo é encontrar situações nas

decisão.

quais o software não se comporta de
acordo com suas especificações e
objetivos;
possui entradas e saídas controladas.

Caixa cinza
Não existe!
Juntar as duas abordagens para pegar testes distintos de forma complementar, não significa
criar uma nova abordagem;
Caixa preta e caixa branca pegam erros distintos, não existe tipo de erro contemplado pela
caixa cinza;
Saiba mais em: https://bytheculture.org/qapoint/article/abordagem-de-caixa-cinzaexiste.html .

[[página 15]]
Documentações
Documento de requisitos

Cartão de atividade (Card)

Especificações e regras de negócio do

Cartão com atividade a ser realizada;

software.

Geralmente utilizado em projetos ágeis.

Plano de testes
Plano para execução de um ciclo de testes;
Contém informações como calendário, papéis e responsabilidades e etc.;
Contém 1-N cenários de teste.

Cenário de teste

Caso de teste

Conjunto de testes de uma

Menor parte testável de uma

funcionalidade;

funcionalidade;

Contém 1 até N casos de teste.

Contém o roteiro de execução dos testes
(passos, massas de testes, pré e pós
requisitos, etc.).

[[página 16]]
Plano de Testes
Documento que direciona todo o nosso ciclo de testes.
Contém informações que orientam as atividades da gestão de qualidade
de software.
Este documento deve conter todas as informações necessárias para que
qualquer integrante do projeto consiga compreender as atividades que
serão realizadas, seus responsáveis, agendas entre outros tópicos.

[[página 17]]
Casos de teste (teoria)
O que é?

Classificação dos casos de teste

"Menor parte" do plano de testes;

Positivo;

Guia para a realização dos testes de um

Alternativo;

fluxo de uma funcionalidade.

Negativo.

Escrever de casos de teste é fácil?
Projetar casos de teste é talvez, a parte mais difícil do universo de testes de softwares;
Pessoas sem conhecimentos em testes de software, em média, projetam de 60% a 70% dos
testes ideais para uma funcionalidade.*

*The art of software testing 3rd edition

Insumos para escrita de casos de
teste

Projetando casos de teste
Um caso cobrindo a maior quantidade de

Documentações disponíveis;

situações possíveis. Depois, outro caso

Especialistas;

que cubra a maior quantidade restante

A partir do próprio software em

de situações e assim por diante.

produção, lembrando que caixa preta
aspectos internos do software são
desconsiderados.

Características de um bom caso de teste
Contemplar um único fluxo;
Boa grafia;
Intuitivo (qualquer pessoa deve ser capaz de executá-lo);
Claro quanto ao entendimento que não gere dúvidas;
Incluir definições de entrada, resultado esperado e massa de teste;

Caso de teste bem-sucedido
É um caso de testes que encontra erro.

Caso de teste malsucedido
Não examina adequadamente o
software;
Permite o resultado esperado, sem
encontrar erros.

Bons casos de teste tem a probabilidade de encontrar erros, ótimos encontram!

[[página 18]]
Casos de teste (teoria para a prática)
Passo a Passo

Massa de testes

Roteiro de ações a serem realizadas,

Parte fundamental dos casos de testes;

representa o caminho para objetivo do

Maximizam as oportunidades de

caso de teste;

encontrar erros a partir da seleção de

Por conter uma descrição fiel de passos e

valores mais propensos a “quebrar” o

resultados esperados, fornece ao

software;

testador uma sequência exata do que

Tipos de massas de teste mais

deve ser feito evitando interpretações

comumente utilizados:

divergentes das ações a serem
realizadas.

Números;
Caracteres ou conjunto de
caracteres;
Booleanos;
Pictograma (emojis);
Instruções SQL;
Arquivos (considerando o seu
tamanho em bytes + metadados).

Dicas para criação de casos de teste
Considerar tipos diferente de entrada para campos de texto (caracteres não permitidos,
emojis, tipo de fonte de outros idiomas, como árabe, japonês ou mandarim);
Combinar duas exceções quando testar formulários;
Considerar rede com velocidade limitada;
Considerar múltiplos cliques em botões que respondam a um clique;
Autenticar com dois perfis simultaneamente e tentar acessar funções não permitidas para
um dos perfis;
Contemplar testes para regras, legislações, normas, regulamentações, etc.

Template para escrita de casos de teste

[[página 19]]
Exercício 01
(casos de teste)
Descreva os passos para trocar o pneu de um carro.

[[página 20]]
Resposta Exercício 01
(casos de teste)
Descreva os passos para trocar o pneu de um carro.

Passo 1: Parar o carro em local plano;
Passo 2: Sinalizar;
Passo 3: Posicionar o macaco;
Passo 4: Afrouxar os parafusos;
Passo 5: Subir o carro;
Passo 6: Remover os parafusos;
Passo 7: Remover a roda a ser trocada;
Passo 8: Colocar o step;
Passo 9: Colocar os parafusos;
Passo 10: Descer o carro;
Passo 11: Apertar os parafusos;
Passo 12: Guardar a sinalização.

[[página 21]]
Exercício 02
(casos de teste)
Descreva os resultados esperados para o passo a passo do exercício
anterior (trocar pneu de um carro).

[[página 22]]
Resposta Exercício 02
(casos de teste)
Descreva os resultados esperados para o passo a passo do exercício anterior (trocar pneu de um
carro).

Passo 1: Parar o carro em local plano;

Carro parado em local plano;

Passo 2: Sinalizar;

Ambiente sinalizado;

Passo 3: Posicionar o macaco;

Macaco posicionado;

Passo 4: Afrouxar os parafusos;

Parafusos frouxos;

Passo 5: Subir o carro;

Carro elevado;

Passo 6: Remover os parafusos;

Parafusos removidos;

Passo 7: Remover a roda a ser

Roda removida do veículo;

trocada;
Passo 8: Colocar o step;

Step posicionado corretamente;

Passo 9: Colocar os parafusos;

Parafusos em suas posições rosqueados, mas
frouxos;

Passo 10: Descer o carro;

Carro no solo;

Passo 11: Apertar os parafusos;

Parafusos apertados e carro pronto para uso;

Passo 12: Guardar a sinalização;

Sinalização devidamente guardada.

[[página 23]]
Exercício 03
(casos de teste)
Escreva um passo a passo e os respectivos resultados esperados para
fazer um misto quente.

[[página 24]]
Resposta Exercício 03
(casos de teste)
Escreva um passo a passo e os respectivos resultados esperados para fazer um misto quente.

Passo 1: Monte o misto frio;

Sanduíche montado;

Passo 2: Passe manteiga nas fatias de pão;

Misto frio com manteiga em ambos os lados
do pão;

Passo 3: Coloque o misto frio na sanduicheira

Sanduicheira com o misto frio;

previamente aquecida;
Passo 4: Feche a sanduicheira;

Sanduicheira fechada com o misto frio no
interior;

Passo 5: Aguarde 5 minutos;

-

Passo 6: Abra a sanduicheira;

Sanduicheira aberta;

Passo 6: Remova o sanduíche;

Sanduíche removido;

Passo 7: Sirva;

Sanduíche servido.

[[página 25]]
Exercício 04
(casos de teste)
Escreva um passo a passo e os respectivos resultados esperados para
realizar uma compra em um e-commerce.

[[página 26]]
Resposta Exercício 04
(casos de teste)
Escreva um passo a passo e os respectivos resultados esperados para realizar uma compra em um
e-commerce.

Passo 1: Acesse o site do e-commerce;

O sistema direciona para página inicial;

Passo 2: Informe o nome do produto no

-

campo busca;
Passo 3: Selecione o botão buscar;

O sistema exibe a lista com o produto;

Passo 4: Selecione o produto;

O sistema exibe a página do produto;

Passo 5: Selecione o botão comprar;

O sistema redireciona para a página de
endereço;

Passo 6: Preencha os dados do endereço;

-

Passo 7: Selecione o botão avançar;

O sistema redireciona para a página de
pagamento;

Passo 8: Preencha os dados do cartão de

-

crédito;
Passo 9: Selecione comprar;

O sistema redireciona para a página de
agradecimento informando todos os dados
da compra.

[[página 27]]
Aspectos financeiros dos testes
1

Testes exaustivos

2

São testes que contemplam:

Testes exaustivos são viáveis?

Todas as entradas e saídas possíveis
(positivas e negativas);

Não!

Todos os fluxos de decisão;
Todos os aspectos de infraestrutura.

3

Desafio
Criar um plano de testes finito e com
maior probabilidade de sucesso.

4
Custo ou Investimento?
Investimento que pode, rapidamente se
transformar em custo.

[[página 28]]
Relação entre a lógica de programação e
os testes de software
Alguns assuntos de lógica de programação também são utilizados nos testes de software, e são
fundamentais para qualidade de software.

Lógica booleana

Estrutura condicional

Sistema binário, criado por George Boole, e

Estrutura que possibilita a escolha e execução de

divulgado em 1854 que se utiliza de operadores

um bloco de ação ou ações baseado no

(portas lógicas) para que seja funcional.

resultado do teste de uma condição ou mais

Este sistema fornece a base para o
funcionamento dos computadores e dispositivos
com algum tipo de processamento.

condições.

[[página 29]]
Operadores lógicos
Ferramentas utilizadas para combinar ou manipular valores lógicos, como verdadeiro ou falso. Os
operadores permitem criar expressões lógicas complexas para tomar decisões com base em
condições.

Resultado Verdadeiro

Resultado Falso

E: Todas as entradas devem ser

E: Pelo menos uma entrada deve ser

verdadeiras;

falsa;

OU: Pelo menos uma entrada deve ser

OU: Todas as entradas devem ser falsas;

verdadeira;

NÃO: A entrada deve ser verdadeira;

NÃO: A entrada deve ser falsa;

NÃO E: Todas as entradas devem ser

NÃO E: Pelo menos uma entrada deve

verdadeiras;

ser falsa;

NÃO OU: Pelo menos uma entrada deve

NÃO OU: Todas as entradas devem ser

ser verdadeira.

falsas.

[[página 30]]
Exercício 01
(lógica booleana)
Sendo:
A = Verdadeiro
B = Verdadeiro
qual o resultado para C nas equações abaixo?
a) C = A
b) C = Não B
c) C = (Não A) E (Não B)
d) C = (Não A) OU (Não B)
e) C = (Não A) E (B)
f) C = (Não A) OU (B)

[[página 31]]
Resposta Exercício 01
(lógica booleana)
Sendo:
A = Verdadeiro
B = Verdadeiro
qual o resultado para C nas equações abaixo?
a) C = A -> V
b) C = Não B -> F
c) C = (Não A) E (Não B) -> F
d) C = (Não A) OU (Não B) -> F
e) C = (Não A) E (B) -> F
f) C = (Não A) OU (B) -> V

[[página 32]]
Exercício 02
(lógica booleana)
Sendo:
A = Verdadeiro
B = Falso
qual o resultado para C nas equações abaixo?
a) C = A
b) C = Não B
c) C = (Não A) E (Não B)
d) C = (Não A) OU (Não B)
e) C = (Não A) E (B)
f) C = (Não A) OU (B)

[[página 33]]
Resposta Exercício 02
(lógica booleana)
Sendo:
A = Verdadeiro
B = Falso
qual o resultado para C nas equações abaixo?
a) C = A -> V
b) C = Não B -> V
c) C = (Não A) E (Não B) -> F
d) C = (Não A) OU (Não B) -> V
e) C = (Não A) E (B) -> F
f) C = (Não A) OU (B) -> F

[[página 34]]
Exercício 03
(lógica booleana)
Sendo:
A = Verdadeiro
B = Falso
C = Falso
qual o resultado para D nas equações abaixo?
a) D = (Não A) E (Não B) OU (Não C)
b) D = Não(A OU B) OU ((Não B) E (Não C))

[[página 35]]
Resposta Exercício 03
(lógica booleana)
Sendo:
A = Verdadeiro
B = Falso
C = Falso
qual o resultado para D nas equações abaixo?
a) D = (Não A) E (Não B) OU (Não C) -> V
b) D = Não(A OU B) OU ((Não B) E (Não C)) -> F

[[página 36]]
Estrutura condicional
Estruturas que permitem seleção e execução de um bloco com instruções a partir de condicionais.

Estruturas condicionais simples

Estruturas condicionais compostas

1) Bloco com uma instrução

1) Bloco com uma instrução

SE condição ENTÃO

SE condição ENTÃO

Comando1;

Comando1;

FIM SE
2) Bloco com N instruções
SE condição ENTÃO

SENÃO
Comando2;
FIM SE

Comando1;

1) Bloco com N instruções

Comando2;

SE condição ENTÃO

ComandoN;

Comando1;

FIM SE

SENÃO
Comando2;
ComandoN;
FIM SE
1) Bloco com outra condicional
SE condiçãoA = V ENTÃO
Comando1;
SENÃO
SE condiçãoB = V2 ENTÃO
Comando2;
ComandoN;
FIM SE
FIM SE

[[página 37]]
Exercício 01
(estrutura condicional)
a) Escreva a estrutura condicional para um sistema que recebe um
número inteiro e retorna a mensagem “Valor inferior a 10” caso o
número informado seja menor que 10.
b) Escreva a estrutura condicional para um sistema que recebe os
seguintes tipos de veículo {carro de passeio, avião, lancha, bicicleta} e
caso a opção escolhida seja carro de passeio o sistema retorna a
mensagem “veículo terrestre” caso a escolha seja outro veículo o
sistema retorna a mensagem “outros veículos”.

[[página 38]]
Resposta Exercício 01
(estrutura condicional)
Escreva a estrutura condicional para um sistema que recebe um número
inteiro e retorna a mensagem “Valor inferior a 10” caso o número
informado seja menor que 10.

RESPOSTA:
SE num<10 ENTÃO
retorna "Valor inferior a 10";
FIM SE
b) Escreva a estrutura condicional para um sistema que recebe os
seguintes tipos de veículo {carro de passeio, avião, lancha, bicicleta} e
caso a opção escolhida seja carro de passeio o sistema retorna a
mensagem “veículo terrestre” caso a escolha seja outro veículo o
sistema retorna a mensagem “outros veículos”.

RESPOSTA:
SE var = "carro de passeio" ENTÃO
retorna "veículo terrestre";
SENÃO
retorna "outros veículos";
FIM SE

[[página 39]]
Exercício 02
(estrutura condicional)
Escreva a estrutura condicional composta para um software que receba
2 números inteiros e retorne o menor deles.
Regras de negócio:
Números iguais: O sistema retorna uma mensagem informando que
os valores são iguais e solicita outro num reiniciando o software;
Entradas válidas: Números inteiros positivos de 1 até 100 inclusive.

[[página 40]]
Resposta Exercício 02
(estrutura condicional)
Escreva a estrutura condicional composta para um software que receba
2 números inteiros e retorne o menor deles.
Regras de negócio:
Números iguais: O sistema retorna uma mensagem informando que
os valores são iguais e solicita outro num reiniciando o software;
Entradas válidas: Números inteiros positivos de 1 até 100 inclusive.
INT A = ;
INT B = ;
SE (A OU B) != INT ENTÃO
retorna "Insira números inteiros";
reinicia o software;
SENÃO
SE ((A ou B) < 1) ou ((A ou B) > 100) ENTÃO
retorna "Erro";
reinicia o software;
SENÃO
SE A = B ENTÃO
retorna "Os valores são iguais";
reinicia o software;
SENÃO
SE A < B ENTÃO
retorna A;
SENÃO
retorna B;
FIM SE
FIM SE
FIM SE
FIM SE

[[página 41]]
Métodos dos testes funcionais
Objetivo:
Aumentar a eficiência e eficácia dos testes. Estes métodos, quando aplicados em conjunto,
possibilitam uma cobertura adequada e com isso maximizam a identificação de possíveis
problemas no software.
Devem ter a aplicação em conjunto pois cada um contribui com um grupo específico de casos
de teste úteis, mas isoladamente, nenhum deles contribui com um conjunto completo de casos
de testes.

1
Análise do valor limite

2
3

Adivinhação de erros
(empirismo)

Particionamento equivalente

4

Representação gráfica de causa
e efeito

[[página 42]]
Particionamento equivalente
Aplicação
Particionar as entradas em subconjuntos de classes de equivalência reduzindo a redundância. O
objetivo é selecionar um conjunto mínimo de casos de testes que cubram efetivamente todos os
casos relevantes.

Etapas da aplicação

Déficit do método

1. Identificar as classes de equivalência. Ex:

Pode ignorar casos de teste promissores por

Positivos e negativos;
2. Definir os casos de testes a partir de
massas de teste cubram a maior
quantidade de casos de testes para seus
equivalentes. Ex.: Veículos podem ser
automóveis, bicicletas, motos, aviões,
etc.

não tratar a massa de testes.

[[página 43]]
Exercício 01
(particionamento equivalente)
Considerando que um software receba somente bebidas como entradas
válidas, quais seriam as classes de equivalência?

[[página 44]]
Resposta Exercício 01
(particionamento equivalente)
Considerando que um software receba somente bebidas como entradas válidas, quais seriam as
classes de equivalência?
lata
garrafa vidro
garrafa plástico
carbonatada
não carbonatada
alcoólica
destilado
energético com álcool
fermentado
não alcoólica
energético
+ de 1 Mi de oportunidade de classes de equivalência

[[página 45]]
Exercício 02
(particionamento equivalente)
Identifique as classes de equivalência a partir dos conjuntos abaixo:
a) {carro, moto, avião, bicicleta}
b) {português, matemática, geografia, história}
c) {-1, 0, 1}

[[página 46]]
Resposta Exercício 02
(particionamento equivalente)
Identifique as classes de equivalência a partir dos conjuntos abaixo:
a) {carro, moto, avião, bicicleta}
Veículos {carro, moto, avião, bicicleta}
Terrestres {carro, moto, bicicleta}
Motorizados {carro, moto, avião}
Duas rodas {moto, bicicleta}
Mais de duas rodas {carro, avião}
Até dois passageiros {carro, moto, avião, bicicleta}
Mais de dois passageiros {carro, avião, bicicleta}
b) {português, matemática, geografia, história}
Disciplinas {português, matemática, geografia, história}
Exatas {matemática, geografia}
Humanas {português, geografia, história}
Primeiro grau {português, matemática, geografia, história}
Segundo grau {português, matemática, geografia, história}
Nível superior {português, matemática, geografia, história}
Pós-graduação {português, matemática, geografia, história}
c) {-1, 0, 1}
Reais {}
Inteiros {-1, 0, 1}
Inteiros positivo {1}
Inteiros negativos {-1}
Inteiros neutro {0}
Números primos {1}
Primeiro número da sequência Fibonacci {1}
Segundo número da sequência Fibonacci {1}

[[página 47]]
Exercício 03
(particionamento equivalente)
Identifique as classes de equivalência a partir dos conjuntos abaixo:
a) { -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5}
b) { -7, -5, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
c) {A, QAPoint, 1978, @, 😊}

[[página 48]]
Resposta Exercício 03
(particionamento equivalente)
Identifique as classes de equivalência a partir dos conjuntos abaixo:
a) { -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5}
Reais { -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5}
Inteiros { -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5}
Números pares primos {2, 3, 5}
Números ímpares primos {-2, -3, -5}
Inteiros positivos {0, 1, 2, 3, 4, 5}
Inteiros negativos {-5, -4, -3, -2, -1}
Números da sequência Fibonacci {1, 3, 5}
b) { -7, -5, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
Reais { -7, -5, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
Inteiros { -7, -5, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
Pares { -2, 0, 2, 4, 6, 8, 10}
Ímpares { -7, -5, -3, -1, 1, 3, 5, 7, 9}
Números pares primos { -7, -5, -3, -2, 2, 3, 5, 7}
Inteiros positivo { 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
Inteiros negativos { -7, -5, -3, -2, -1}
c) {A, QAPoint, 1978, @, 😊}
Caractere {@, A, Q, P, o, i, n, t, 1, 9, 7, 8}
Unicode {😊, @, A, Q, P, o, i, n, t, 1, 9, 7, 8}
Letras {A, Q, P, o, i, n, t}
Emojis {😊}
Números {1, 9, 7, 8}
Símbolos {@}
String {A, QAPoint, 1978, @}
Pictograma {😊}

[[página 49]]
Análise do valor limite
Explora as condições dos limites a partir da seleção de massas de testes suprindo o déficit do
método do particionamento equivalente e com isso elevando as probabilidades de encontrar
erros, pois os softwares tendem a concentrar erros em seus limites ou próximo deles.

Aplicação
1. Selecionar as massas de teste limítrofes ou imediatamente próximas aos seus limites;
2. Se a massa de teste for uma lista, focar nos primeiros e últimos valores;
3. Quando estivermos analisando valores não numéricos devemos escolher as massas de teste
de acordo com:
A maior ocorrência nas classes de equivalência;
A maior utilização feita pelos usuários.

Posições dos limites numéricos
Limite negativo inferior;
Limite inferior;
Limite positivo inferior;
Limite positivo superior;
Limite superior;
Limite negativo superior.

[[página 50]]
Exercício 01
(análise do valor limite)
Identifique os valores limites para um software que recebe como
entrada, números inteiros entre 0 e 10 (inclusive).

[[página 51]]
Resposta Exercício 01
(análise do valor limite)
Identifique os valores limites para um software que recebe como entrada, números inteiros entre 0 e
10 (inclusive).
Limite negativo inferior: -1
Limite inferior: 0
Limite positivo inferior: 1
Limite positivo superior: 9
Limite superior: 10
Limite negativo superior: 11

[[página 52]]
Exercício 02
(análise do valor limite)
Quais os valores limites para um software que aceite a seleção de
somente veículos terrestres?
As opções disponíveis são {carro de passeio, utilitário, moto, bicicleta,
avião, lancha}.

[[página 53]]
Resposta Exercício 02
(análise do valor limite)
Quais os valores limites para um software que aceite a seleção de somente veículos terrestres?
As opções disponíveis são {carro de passeio, utilitário, moto, bicicleta, avião, lancha}.

Quando estivermos analisando valores não numéricos devemos escolher as massas de
teste de acordo com:
A maior ocorrência nas classes de equivalência;
A maior utilização feita pelos usuários.
Veículos terrestres: {carro de passeio, utilitário, moto, bicicleta}
Veículos de carga: {utilitário, moto, bicicleta, avião}
Veículos com motor: {carro de passeio, utilitário, moto, bicicleta, avião, lancha}
Veículos com quatro rodas: {carro de passeio, utilitário}
Veículos para mais de dois passageiros: {carro de passeio, utilitário}
Veículos não terrestres: {avião, lancha}
Veículos aéreos: {avião}
Veículos aquáticos: {lancha}
carro de passeio: 4 ocorrências
utilitário: 5 ocorrências
moto: 3 ocorrências
bicicleta: 3 ocorrências
avião: 4 ocorrências
lancha: 3 ocorrências

[[página 54]]
Exercício 03
(análise do valor limite)
Quais os valores limites para um software que aceita um texto de no
máximo 100 caracteres (entre 1 e 100 inclusive)?

[[página 55]]
Resposta Exercício 03
(análise do valor limite)
Quais os valores limites para um software que aceita um texto de no máximo 100 caracteres (entre 1
e 100 inclusive)?
Limite negativo inferior: 0 caracteres;
Limite inferior: 1 caracter;
Limite positivo inferior: 2 caracteres;
Limite positivo superior: 99 caracteres;
Limite superior: 100 caracteres;
Limite negativo superior: 101 caracteres (alguns software aceitam mais caracteres quando
copiamos e colamos o texto maior que o permitido).

[[página 56]]
Representação gráfica de causa efeito
Método para identificar as possíveis causas raiz, os motivos para um efeito específico, problema
ou resultado.
Além disso, ela se baseia nos requisitos para determinar o mínimo de casos de teste possíveis
que podem abranger a maior área de teste do software.

O Gráfico é desenhado utilizando as
notações gráficas dos operadores lógicos.
As causas são traduzidas em entradas e
efeitos em saídas esperadas do software.

Pré-requisito
Compreender lógica booleana e estrutura
condicional.

Aplicação
Eu indico para realizar apenas mentalmente.
Uma vez que conhecemos as entradas e
saídas, somos capazes de escrever,
preferencialmente, um caso de teste para
cobrir essas entradas e saídas conhecidas.

Risco de não utilizar ou realizar mentalmente
Deixar de cobrir alguma causa ou efeito com alta probabilidade de encontrar erros.

E

OU

E1 é um efeito e C1 e C2 são as causas. Se C1 e

E1 é um efeito e C1 e C2 são as causas. Se C1 ou

C2 forem verdadeiros, então o efeito E1 será

C2 forem verdadeiros, então o efeito E1 será

verdadeiro.

verdadeiro.

NÃO

EXCLUSÃO MÚTUA

C1 é uma causa que gera E1, negado, como

É quando uma causa exclui a outra. Se C1 for

efeito. Se C1 for verdadeiro, então o efeito E1

verdadeiro C2 obrigatoriamente é falso

será falso.

[[página 57]]
Adivinhar erros (empirismo)
Existem pessoas que parecem ter um faro excepcional para encontrar erros.
Treino;
Desenvolvimento de uma técnica própria;
Experiência.

Etapas da aplicação
Não tem receita de bolo;
A ideia básica é imaginar situações
propensas a erros, e ser guiado por
intuição, processos empíricos e/ou ad
hoc (para esta finalidade, servindo para
aquele determinado momento).

Este método ratifica os testes de software
como uma atividade que requer muita
criatividade.

[[página 58]]
Sugestão para aplicação prática dos
métodos
1

3

Identificar as classes de equivalência

2

Definir as massas de testes considerando

(validas: positivas; inválidas: negativas ou

o valor limite para todos os casos de

para objetos etc.);

teste;

Verificar se os casos de testes atendem

4

Durante todo o ciclo de testes, tentar

aos critérios de cobertura de decisão dos

adivinhar erros, nas documentações ou

fluxos funcionais das funcionalidades,

no próprio software;

caso não atendam, novos casos de teste
deverão ser criados;

5

Tudo isso com um bom planejamento para o ciclo de testes.

[[página 59]]
Ciclo de testes
O ciclo de testes é o período para realizar um conjunto de atividades de qualidade de software.
É estruturado para apoiar as entregas do ciclo de desenvolvimento. A grosso modo pode ser
considerado um timebox para executar um plano de testes.
Deve ser muito bem planejado para certificar que o software seja disponibilizado para os
usuários funcionando, previsível e razoavelmente livre de erros, pois é impossível garantir um
ciclo de testes livre de erros. Acreditem, eles existem, só não foram descobertos ainda.
O plano de testes é o guia que contém todas as informações para rodar cada uma das etapas de
testes dentro do ciclo de testes.

Ciclo de vida do teste de software
Ciclo de vida do teste de software
Ciclo de vida do teste de software é mais um acoplamento que imputaram na teoria de
qualidade de software, não confundam com ciclo de testes! 😊

Características principais:

Etapas

etapas pré-definidas;

Análise dos requisitos;

Critérios de entrada e saída (para todo

Planejamento dos testes;

o ciclo).

Escrita dos casos de testes;
Setup do ambiente de testes;
Realização dos testes;
Encerramento do ciclo de vida;

[[página 60]]
Etapas, categorias e
estratégias de testes
Onde a magia acontece!

[[página 61]]
Etapas
Fases do processo de testes, organizadas de modo a atingir os objetivos definidos para testar o
software.

Etapas dos testes de caixa preta
Testes de módulo (unidade);
Testes de integração;
Testes de função;
Testes de sistema;
Testes de aceitação do usuário (user acceptance test (UAT)).

Testes de unidade

Testes de integração

Descrita como parte da abordagem de

Descrita como parte da abordagem de

caixa branca, mas pode ser realizado na

caixa branca, mas pode ser realizado na

abordagem de caixa preta;

abordagem de caixa preta;

Menor parte testável do sistema;

É onde começamos a ver o software
como "completo" podem ter simuladores

Utiliza simuladores (mocks ou stubies)

ainda em uso.

para viabilizar os testes.

Testes de função

Testes de sistemas

O mercado fundiu as etapas de função e

Mais incompreendida devido aos testes

sistema e considerando ambas, em

terem o foco em aspectos não funcionais

conjunto, como sendo a etapa de testes

ligados às funcionalidades do software;

de sistemas;

Testa o sistema comparando com os

O sistema já está completo ou próximo

objetivos mensuráveis (acordos de nível

disso;

de serviço);

Testa o sistema comparando com as

Composta por 14 categorias, foi criada

especificações e regras de negócio.

para resolver a falta de um processo que
cobrisse os testes de função;

Categorias da etapa dos testes de sistemas
Instalação;

Performance;

Recuperação;

Volume (Carga);

Armazenar;

Facilidade de

Estresse;

Configuração;

Usabilidade;
Segurança;

Compatibilidade /
Conversão;
Confiabilidade;

manutenção /
Manutenção;
Documentação;
Procedimento.

Falaremos somente das categorias que dependem da atuação dos profissionais de
qualidade de software.

[[página 62]]
Categorias da etapa de testes de
sistemas
Frequentemente encontramos profissionais se referindo às categorias de testes de
sistemas como sendo estratégias de teste.

Teste de documentação
inspecionar a fim de encontrar erros de grafia, precisão, clareza ou qualquer discrepância da
realidade.
Como executar um teste de documentação?
Lendo!
As documentações devem ser analisadas, inspecionadas e avaliadas e após a aprovação, o
conteúdo deve ser traduzido em casos de teste.

Teste de usabilidade
Detectar problemas de fator humano ou usabilidade, falhas de design a erros de ergonomia,
com base no modo como o usuário utiliza o software.
Como executar um teste de usabilidade?
Geralmente uma etapa de concepção tanto para interface do usuário (user interface (UI))
quanto para a experiência do usuário (user experience (UX));
Um time de design é responsável;
trabalho do QA: Verificar e validar se o que foi idealizado e aprovado foi implementado
corretamente e se proporciona ao usuário final um bom uso do software.

Teste de segurança
Burlar a segurança encontrando vulnerabilidades.
Como executar um teste de segurança?
Geralmente é executado por especialista em segurança;
Mas existem alguns testes que podemos rodar:
Informar comandos SQL em um campo texto dos formulários;
Alterar algum id do software (via devtools) para tentar utilizar funcionalidades não
permitidas para o id originalmente autenticado;
Habilitar (via devtools) campos desabilitados e tentar executar funcionalidades não
disponíveis.

[[página 63]]
Teste de performance
Utilizado para medir a se performance está de acordo com os objetivos.
Como executar um teste de performance?
Executar uma funcionalidade com um usuário e medir o tempo de resposta do sistema;
Comparar com o tempo acordado, descrito nas documentações.

Teste de carga (volume)
Utilizado para medir a se performance está de acordo com as especificações sob condições
limítrofes de carga.
Como executar um teste de carga (volume)?
Executar uma funcionalidade simulando acessos simultâneos e medir o tempo de resposta
do sistema;
Aumentar gradativamente a carga até o limite acordado, descrito nas documentações;
Analisar a degradação da performance de acordo com as cargas imputadas comparando-as
com o tempo acordado, descrito nas documentações.

Teste de estresse
Analisa o comportamento do sistema sob condições extremas de carga e reponde algumas
perguntas;
Como executar um teste de estresse?
Aumentar gradativamente a carga após o limite acordado, até que o sistema pare de
responder ou tenha uma performance mínima;
Analisar a degradação da performance de acordo com as cargas imputadas e responder as
seguintes perguntas:
O sistema se degrada “suavemente” ou simplesmente desliga?
O software/servidor gera mensagens para os usuários e o suporte?
Requisições são enfileiradas e consumidas quando normalizado?
Transações são perdidas? A integridade dos dados é afetada?
Após a falha, quanto tempo demora até que volte a ficar on-line?
É necessário intervenção humana ou o software se autorregenera?

[[página 64]]
Exemplo de relatório de testes de
performance, carga e estresse
Objetivo do software: carregar a página principal em até 10 segundos com 1000
usuários simultâneos.
Teste de Performance
Acessos simultâneos
1

Tempo (s)
1

Performance
10%

Teste de carga e estresse
Acessos simultâneos

Tempo (s)

Performance comparada
com o objetivo

50

1

10%

500

5

50%

1000

8

80%

1500

9

90%

2000

12

120% (excedeu em 20%)

3000

15

150% (excedeu em 50%)

5000

Sistema inoperante

-

[[página 65]]
Etapa de testes de aceitação do usuário
(UAT)
Processo de comparar o programa com seus requisitos e objetivos iniciais e as necessidades
atuais de seus usuários finais.
"Necessidades atuais", pois é uma oportunidade para verificar e validar o quão atual o software
está, possibilitando o recebimento de pedidos para evoluir o software.

Quem realiza e como realiza?
Cliente ou usuário final, com ou sem suporte da fábrica desenvolvedora, depende da
estratégia utilizada (estratégias de testes Alfa e Beta).

Falaremos sobre as estratégias Alfa e Beta no próximo tópico.

[[página 66]]
Estratégias de testes
Plano de ação que maximiza a possibilidades de encontrarmos erros nos testes de softwares.

Verificação e Validação

Teste de fumaça
(smoke test)

Teste Exploratório

Verifica que funciona

Testa sem auxílio de

valida se funciona

Testa os caminhos

nenhuma

corretamente.

básicos do sistema que

documentação;

possibilitem o usuário
atingir o objetivo do
software sem geram

O mais próximo da
utilização real.

grandes impactos.

Teste de regressão
Verifica e valida que todo o escopo do teste que funcionava continua funcionando após
subida de código novo;
Pode ser realizado em escopos controlados, não necessariamente testando todo o sistema;
Deve ser, preferencialmente, automatizada.

Testes Alfa e Beta

Testes A/B

Utilizada nos testes de UAT;

Utilizado para mapear o comportamento

Alfa roda na fábrica com

do cliente;

desenvolvedores e profissionais de

2 versões são disponibilizadas para uso;

qualidade de software apoiando nos
testes e no registro dos bugs;

Prós: o retorno vem em aumento de
conversões e conhecimento de como os

Beta roda no ambiente do cliente e eles

clientes se comportam frente ao software

fazem a gestão de todo o processo.

tornando mais assertivo a cada versão;
Contra: investimento dobrado de
recursos.

[[página 67]]
Testes na Prática
Quando o time de qualidade deve atuar?
Desde o início do projeto;
Levantando questões de qualidade;
Multiplicando conhecimentos dentro do time de QA.

[[página 68]]
Planejamento
Segundo os dicionários:
Ato ou efeito de planejar;
Serviço de preparação de
um trabalho, de uma
tarefa, com o
estabelecimento de
métodos convenientes;
planificação.

Primeira ação mais importante
dos testes de softwares (a
segunda ação mais importante
é a criação dos casos de teste).
Através do planejamento é
possível ter um ciclo de testes
consistente e organizado e
essa é a chave para o
sucesso.

[[página 69]]
“Planejar é desenhar o caminho para
chegar ao futuro.”
Rodolpho Dutra

[[página 70]]
Há tempos a humanidade se preocupa
em planejar!

Sun Tzu

Abraham Lincoln

General, estrategista e filósofo chinês

16º presidente americano

“Aquele que não realiza planejamento algum terá

“Dê-me seis horas para cortar uma árvore e eu

chances ínfimas de vitória.”

passarei as primeiras quatro horas afiando o
machado.”

Albert Einstein

Peter Drucker

Físico teórico alemão

Escritor, professor e consultor administrativo

“Falta de tempo é desculpa daqueles que perdem

austríaco

tempo por falta de planejamento.”

“O planejamento de longo prazo não lida com
decisões futuras, mas com o futuro de decisões
presentes.”

[[página 71]]
Executando os testes de software
Ambientes
Desenvolvimento;
QA;
Staging (Pré produção);
Produção.
O ambiente de qualidade deve ser o mais
próximo (hardware e software) do ambiente
de produção.

Estimativas
Talvez as previsões mais difíceis de
fornecer uma vez que contemplam riscos
não mapeados e com isso todo o
planejamento pode precisar de ajustes.
Estime por:
Empirismo;
Membros mais experientes ou o time de
qualidade;
Uma vez e meia o tempo previsto pelo
desenvolvimento.

Atenção
Se no início tudo parecer bem, se bugs não estiverem sendo encontrados, é hora de
revisar o plano de testes e realizar mais testes.

[[página 72]]
Sugestão para casos de testes
geralmente sonegados nos testes
manuais
Verificar e validar usabilidade e experiência do usuário:
Revise a aparência geral;
Compare todos os elementos de tela com o protótipo.

Inspecionar as documentações e suas regras de negócio
Analise as regras de negócio criticando o sentido e minimamente aderência legal de cada
uma delas;
Considere a relevância para os usuários finais;
Certifique-se de que a grafia esteja correta e que as convenções de terminologia e estilo
estejam sendo seguidas.

Verificar e validar a performance
Certifique-se de que as páginas sejam carregadas em um tempo razoável que atendam as
expectativas dos usuários;
Certifique-se de que as transações sejam rápidas, atendendo as expectativas dos usuários;
Teste simulando uma internet de baixa velocidade.

Considerações
Testar envolve muito mais que simplesmente verificar e validar o software em si, devemos testar
toda a estrutura que suporta o seu funcionamento.
Por isso devemos contemplar em nossos testes pontos importantes como:

Base de usuários;

Apresentações visuais;

Disponibilidade dos links;

Navegadores;

Velocidades de conexão;

Traduções para idiomas;

Sistemas operacionais;

Cálculos diversos

Acessibilidade;

Dispositivos;
Resoluções de tela;

(impostos, frete,
descontos etc.);

Fusos horários.

[[página 73]]
Resultados da realização dos testes
Possíveis resultados da execução
dos cenários e planos testes
Aprovado;
Aprovado com ressalva;

Resultado obtido
Quando um caso de teste produz um
resultado obtido não correspondente ao
resultado esperado, há duas explicações
possíveis:

Reprovado.
Obs.: Casos de teste podem ter apenas os
resultados: Aprovado ou Reprovado.
Em espera (On Hold), impedido, cancelado
ou finalizado são possíveis resultados? Não!

Ou sistema possui um erro;
Ou os resultados esperados estão
incorretos (o caso de teste está
incorreto).
Qualquer desvio no resultado esperado é
considerado um bug e deve ser reportado.

Consolidando evidências e os resultados e reportando erros
Confirme se realmente é um bug;
Para a manutenção de um clima amistoso, alinhe com os desenvolvedores antes das
reprovações;
É preciso dar ciência sobre os bugs encontrados e estes devem ser convertidos em casos de
testes e incluídos nos testes de regressão;
Esteja aberto a questionamentos, possíveis negociações para correções rápidas (hotfixes) ou
correções futuras mediante a aprovação do teste, mesmo que com ressalva;
Evite afirmar que algo está certo ou errado, é prudente utilizar 'há discrepâncias'', ''não
correspondente'', ''está inconsistente'' ou "está divergente";
Comportamentos que firam leis, regulamentações etc, devem ser reportados como bugs e
devem ser, preferencialmente detectados nos testes de documentação.

Quem decide pela aprovação?
QA em todas as etapas, com exceção da etapa dos testes de aceitação do usuário;
Cliente ou usuário final no UAT.
O Time de QA deve avaliar pontos de divergência com o cliente e negociar ações para cada
uma das situações.

Importante! Caso decidam colocar em produção sem o “De acordo”, é
responsabilidade do profissional de qualidade registrar toda a situação.

[[página 74]]
Quando finalizar os testes?
É tão difícil quanto estimar;
Não há como saber se o defeito detectado é o último (provável que não);
Não é razoável esperar que todos os bugs sejam detectados;
Pode não ser saudável se fiar em quantidade de testes para cada profissional de QA;
Uma análise dos resultados pode ajudar mas pode não ser suficiente.

Critérios de conclusão dos testes geralmente utilizados
Possivelmente inúteis
1. Parar quando o tempo do ciclo de testes acabar;
a. Caso nada seja testado, nenhum erro será encontrado!
2. Parar quando todos os casos de teste forem executados sem detectar erros.
a. Se poucos testes ou testes com baixa probabilidade de encontrar erros forem realizados
é provável que nenhum erro seja encontrado.
Mais relevante
Gráfico erros versus tempo indicando a improdutividade dos testes.

Observações
Quanto maior e mais complexo o software, mais oportunidades para identificação de
divergências em documentações, design, funcionalidades ou objetivos;
Um bom ciclo de testes recompensa os usuários com um software funcional, confiável e
razoavelmente livre de erros.

[[página 75]]
Erro, defeito e falha
Erro

Defeito (Bug)

Falha

É o que está implementado

É o resultado da execução

Defeito não tratado ou não

no código, uma parte

de um bloco de instruções

previsto.

indevida ou incorreta do

de código com erro.

software.
Quando ocorre?

Quando ocorre?

Quando ocorre?
Após o acesso ao código

O usuário acessa o código

com erro, o software não é

Quando o desenvolvedor

com erro. É importante

capaz de tratá-lo como

imputa algo errado ou não

ressaltar que o sistema é

defeito e gera uma falha.

previsto no código.

capaz e trata este erro,

Exemplo: tela azul de

minimizando os impactos

sistemas operacionais.

para os usuários.

[[página 76]]
Tipos de bugs

Bugs de documentação

Bugs de design

Problemas nos requisitos ou qualquer

Cores divergentes, elementos de tela faltantes ou

documento relacionado ao software.

problemas que impactem a experiência do
usuário.

Bugs de função/sistema
Funcionamento divergente entre software e documentações, incluindo violações de segurança,
falhas e tudo que não foi especificado como algo que o software deveria fazer.

[[página 77]]
Bugs por tipo de ocorrência

Bugs recorrentes

Bugs intermitentes

Bugs, que mesmo após sua correção, voltam a

Bugs que ora acontecem, ora não acontecem.

ocorrer. (Geralmente de sistemas).

Geralmente são os mais difíceis para identificar

Por isso é uma boa prática criar um caso de

as causas, porque aparecem quando menos se

testes para cada novo bug encontrado e

espera e torna-se mais difícil analisar e coletar

incorporá-lo nos testes de regressão.

evidências. (Geralmente de sistemas).

[[página 78]]
Classificação e priorização dos bugs
Níveis de classificação

Classificação

Baseado nas seguintes questões caso o bug
venha a se materializar:

1. Muito baixo (rótulo: cosmético);
2. Baixo;

1. Qual o impacto para o sistema e os
usuários?

3. Médio;
4. Alto;

2. Qual a urgência para sua correção?

5. Muito Alto (rótulo: showstopper).
Obs.: Algumas empresas consideram a
ordem inversa

Priorização dos Bugs
Matriz GUT: ferramenta bastante simples e muito benéfica que pode ser adaptada para
priorização dos bugs;
A matriz utiliza três elementos: gravidade, urgência e tendência para mensurar problemas ou
demandas;
Alterar gravidade por impacto e definir a tendência

Gravidade Impacto:

Urgência

Tendêcia

1. Sem gravidade;

1. Pode esperar;

1. Não mudará;

2. Pouco grave;

2. Pouco urgente;

2. Piorará a longo prazo;

3. Grave;

3. Urgente;

3. Piorará a médio prazo;

4. Muito grave;

4. Muito urgente;

4. Piorará a curto prazo;

5. Extremamente grave.

5. Ação imediata.

5. Piorará rapidamente.

[[página 79]]
Testes em ambientes com
desenvolvimento ágil
O desenvolvimento em ambientes ágeis proporcionam iterações rápidas e entregas frequentes,
adequando os testes ao padrão de desenvolvimento, é possível fornecer feedback contínuo,
identificando erros precocemente e permitindo correções imediatas.

[[página 80]]
Scrum
Scrum é um framework leve que ajuda pessoas, times e organizações a gerar valor por meio de
soluções adaptativas para problemas complexos.

Características
Iterativo e incremental para otimizar a previsibilidade e controlar o risco.
Eventos: sprint, planning, daily, review e retrospective.
A sprint contempla outros quatro eventos formais que implementam os pilares empíricos do
Scrum: transparência, inspeção e adaptação.
Saiba mais em https://www.scrum.org/

Documentação
É mais fácil gerir uma sprint quando temos um único plano de testes, aderente ao ciclo de
desenvolvimento;
Cada card deve conter um cenário de testes e cada um destes cenários deve possuir um ou
mais casos de testes.
Ao estimar, incentivem os desenvolvedores para considerar que erros serão encontrados nas
entregas.

Os documentos de aceite para UAT devem ser redigidos baseados nos cards
entregues.

[[página 81]]
Kanban
É um método para gerenciar todos os tipos de serviços profissionais.
Considerado evolucionário. pois começa com o que já existe e o evolui gradativamente.

Princípios básicos:
Visibilidade: A gestão do trabalho é visual e compartilhada com todo o time;
Limitação do WIP: "Pare de começar e comece a terminar". Seguindo essa máxima, o
Kanban foca em limitar o trabalho em progresso (WIP) para dar ênfase no trabalho atual que
precisa ser concluído antes de iniciarmos novas atividades;
Colaboração para fazer o trabalho fluir: A visibilidade do trabalho de todo o time
integrado no board e o fluxo puxado (produzir quando o processo seguinte necessita),
proporcionam transparência e colaboração no time;
fluxo contínuo de entrega de valor: sistema de trabalho enxuto, previsível e adaptável;
Melhoria Contínua: privilegia mudanças e experimentações, evoluindo modelo de trabalho;
Saiba mais em https://kanban.university/

Documentação
As orientações do plano de teste devem ser divulgadas nas políticas explícitas;
Deve-se definir ciclos de testes para inspeção e adaptação do modelo implementado, coleta
das métricas etc. Podemos nos basear nas cadências a nível de time do Kanban
replenishment, Kanban meeting e retrospective.
Por ser um método que dá maior liberdade aos integrantes das equipes, pode demorar um
pouco mais para ajustar uma gestão de qualidade, dependendo da maturidade do time . Por
exemplo: as cadências ocorrem quando o time decide ser necessário.

Os documentos de aceite para UAT devem ser redigidos baseados nos cards
entregues.

[[página 82]]
Teoria de qualidade de software aplicada
em ambientes ágeis
Métodos, categorias e estratégias de testes utilizados em ambientes ágeis
A forma de criar os casos de teste, utilizando aspectos da teoria de testes de software
permanece a mesma em ambientes ágeis;
É fundamental a manutenção da utilização dos métodos de Particionamento Equivalente,
Análise do Valor Limite e Empirismo;
Toda teoria de testes deve ser adaptada às necessidades.

Etapas de teste (QA)
Agilidade trabalha com entregas de valor, e isto significa algo funcional, que possa ser
imediatamente utilizado promovendo ganhos aos usuários.
É orientado que seja feitoa uma adequação sas etapas de testes dentro de cada ciclo ágil
(lembram da definição do ciclo de testes?).

[[página 83]]
Métricas
"Em Deus nós confiamos, para todo o resto traga-me
dados."
"Sem dados você é apenas mais uma pessoa com uma
opinião."
Frases de Edwards Deming
Engenheiro, físico, matemático, estatístico, William Edwards Deming é considerado
por muitos como o mestre da melhoria contínua da qualidade.

[[página 84]]
Métricas
As métricas são ferramentas importantes pois fornecem dados quantitativos que permitem avaliar e
monitorar a qualidade, eficiência e progresso, viabilizando uma tomada de decisões assertivas.

Lead Time
É o tempo entre o momento em que

Cycle Time

você se comprometeu a fazer o
trabalho até a entrega.

É o tempo entre o momento em que
você iniciou o trabalho até a entrega.

Lead Time = Data de Entrega – Data
de Compromisso

Cycle Time = Data de Entrega – Data
Essa métrica nos permite atuar para

de Início do Trabalho

que o time se comprometa apenas
Essa métrica nos permite atuar na

com as demandas que possuam real

remoção de gargalos, riscos e

valor de entrega para o cliente.

impedimentos em tempo de
desenvolvimento, garantindo a fluidez
do trabalho e consequentemente o
aumento da vazão das entregas.

Vazão (Throughput);
É o número de itens que uma área,
time ou pessoa entrega em um
determinado período de tempo.
Essa métrica nos fornece uma
percepção de conclusão, trabalhando

Aging

com itens pequenos entregamos
valores mais rápido e temos a

É o tempo entre o momento em que o
time se comprometeu a fazer o

previsibilidade completude.

trabalho até o início da atividade.
Envelhecimento = Data [corrente |
início desenvolvimento] - Data de
comprometimento
A partir da “idade” do ticket podemos
decidir se ele ainda possui valor para
entrega e se ele ainda deve ser feito.

Taxa de ocupação
É a taxa de alocação do time
(preferencialmente em percentual).
quantidade de tarefas em execução(WIP);
Limite de tarefas em execução(Limited WIP).

Tx ocupação = (WIP / Limited WIP) *

ROI

100

Avalia o desempenho financeiro

Essa métrica nos ajuda a balancear a

auxiliando na tomada de decisões.

carga de trabalho dos membros do

Retorno sobre Investimento =
(Lucro - Custo do Investimento) /
Custo do Investimento * 100
Essa métrica permite avaliar a
rentabilidade de um investimento.

time, evitando sobrecarga de trabalho
e desperdício de tempo.

[[página 85]]
Métricas voltadas para qualidade de
software
As métricas são ferramentas importantes para os projetos pois fornecem dados quantitativos que
permitem avaliar e monitorar a qualidade, eficiência e progresso de um projeto, viabilizando uma
tomada de decisões mais assertiva.

Taxa de defeitos
encontradas pelo usuário
Taxa de resolução de bugs
Indica a eficiência do time de
desenvolvimento na correção dos

É a quantidade de bugs em um
software após sua implantação em
um ambiente de teste ou produção
(considerando o time de QA como

problemas identificados.

sendo usuário em ambientes de

Taxa de Resolução dos Bugs =

testes),

(Número de Bugs Resolvidos /
Número Total de Bugs Relatados) *
100

É utilizada para acompanhar a
qualidade do desenvolvimento de
software e deve ser usado em

Essa métrica também pode ser

conjunto com as métricas: taxa de

utilizada para identificar tendências

resolução de bugs e tempo médio

ao longo do tempo e comparar o

para correção.

desempenho entre diferentes projetos

Tempo médio para reparo
Mede o tempo médio necessário para
corrigir um bug desde o momento em
que ele é relatado até a sua resolução.
Tempo Médio para Correção = Soma
dos Tempos de Correção de Bugs /
Número Total de Bugs Corrigidos

Taxa de retrabalho
Mede a quantidade de retrabalho para
a correção de defeitos.
Retrabalho = Número de defeitos /
Número de tarefas entregues
Essa métrica ajuda a avaliar a
qualidade das entregas do
desenvolvimento e avaliar a
necessidade de capacitação
profissional.

Essa métrica ajuda a avaliar a
velocidade da equipe de
desenvolvimento na correção dos
bugs, além de também ser útil para
identificar gargalos possibilitando o
direcionamento esforços em
melhorias e otimizações.

[[página 86]]
Profissionais de qualidade de software

Testador
Profissional com, no mínimo, conhecimentos

Analista de qualidade de
software

básicos de tecnologia da informação (TI);

Profissional com conhecimentos em

É capaz de seguir as orientações do plano de

tecnologia da informação e conhecimentos

testes, sabendo apontar divergências entre os

mais avançados de qualidade de software;

resultados esperado e obtido;

É capaz de escrever e criticar documentos de

Geralmente necessita de apoio para perceber

testes, testar e auxiliar os demais testadores,

e reportar bugs.

encontrar e reportar erros com as respectivas
evidências anexadas;
Capaz de negociar com os desenvolvedores e
partes interessadas (stakeholders), além de
apoiar as atividades do ciclo de testes.

Arquiteto de qualidade de
software

Usuário
Pode até ser profissional de qualidade de

Profissional que possui, além das

software, mas se ele não estiver envolvido no

características do analista de qualidade de

projeto como tal, ele é somente o usuário

software, conhecimentos para planejar todo

final do software.

o ciclo de testes, definindo as melhores
estratégias e prioridades a fim de encontrar o
maior número de erros.

[[página 87]]
Perfil dos profissionais de qualidade de
software
O profissional de qualidade de software
precisa ser proativo, ter uma visão
analítica adequada, posicionamento

Personal skills
Boa redação;

crítico e ter muita criatividade;

Boa interpretação de texto;

Em muitos casos, a atitude do testador é

Olhar analítico, crítico e investigativo;

mais importante do que o próprio

Bom relacionamento pessoal;

processo de testes;

Fácil adaptação.

Organização, senso de dono e
certificador da qualidade.

O treinamento para encontrar erros e pensando em situações adversas ou não
planejadas passa a fazer parte do nosso cotidiano. É comum profissionais de
qualidade de software fazerem avaliações de situações do dia a dia utilizando boole,
gráfico de causa e efeito entre outros, para a tomada de decisões

[[página 88]]
Boas práticas
Ser parceiro dos desenvolvedores e
partes interessadas (stakeholders);
Evite conflitos, o melhor resultado para
qualquer conflito é não o iniciar;
Adote a política servidor (Servant);
No início, esqueça o complexo, adicione
complexidade com o tempo.

“Quase sempre a melhor atitude é
escutar e a melhor resposta para o
momento é o silêncio.”
Rodolpho Dutra

[[página 89]]
Softwares de apoio
Geração de massa de
testes
Gravação/Foto de tela
Gravador de passos do Ms-

Scripts Unix/Linux/win/IoS;
Excel;

Windows (Foto PrtScn);

Notepad ++;

Cam Recorder (Cuidado pode

Visual Studio Code;

conter virus!);

test.ai.

Win+G (Game bar);
OBS studio.

Inspecionador
Devtools (tecla f12 no navegador).

Gestão de projetos de
software para equipes
Jira;
Monday;
Trello

Verificação de arquivos
maliciosos
https://www.virustotal.com/

[[página 90]]
Muito obrigado!
Rodolpho Dutra
+55 (21) 96752-3947
rodolphodutra@bytheculture.org
www.bytheculture.org/qapoint
