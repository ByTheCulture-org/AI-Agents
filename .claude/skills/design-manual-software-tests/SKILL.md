---
name: design-manual-software-tests
description: Inspecionar fontes e produzir plano de testes, cenários, casos manuais passo a passo, smoke, regressão, matriz das quinze categorias, rastreabilidade, evidências e relatório de execução. Usar pelo agente de qualidade responsável pela documentação e pelo ciclo manual.
---

# Projetar testes manuais

1. Usar govern-software-quality e ler as referências pertinentes antes de escrever.
2. Inspecionar requisitos, regras, critérios, exemplos, contratos, arquitetura, dados, código disponível e documentação do usuário.
3. Entregar somente o artefato pedido: intenção, plano, cenário, caso, relatório ou combinação explicitamente solicitada.
4. Registrar lacunas e perguntar antes de criar massa, passo, asserção ou esperado dependente.
5. Aplicar os métodos obrigatórios e avaliar as quinze categorias.
6. Planejar primeiro o smoke feliz ponta a ponta e depois a cobertura positiva, alternativa e negativa, sem duplicação.
7. Preservar a distinção entre etapa de função e etapa de sistema mesmo quando apresentadas juntas.
8. Rastrear fonte → regra/objetivo → risco → método → cenário → caso → dado → esperado → evidência.
9. Não usar Gherkin salvo pedido explícito.

## Cenário

Incluir ID, título, objetivo, descrição, etapa, tipo manual/automatizado, condições de entrada e saída, casos vinculados, fontes e pendências.

## Caso manual

Incluir ID, título, módulo, cenário, objetivo, classificação, fonte, pré-requisitos, DoR, massa concreta, passos numerados, esperado em cada ponto de controle, resultado final, evidência, pós-condições, limpeza e DoD.

Na elaboração, deixar ação executada, resultado obtido e evidência para preenchimento. Na execução, registrar cronologia, valores reais e o passo exato da falha.

## Continuidade

Ao encontrar falha, registrar imediatamente. Continuar casos e caminhos independentes. Bloquear somente o que depende do estado não alcançado. Não aprovar um passo desviado. Consolidar planejado, aprovado, reprovado, bloqueado e não executado sem contar o mesmo caso duas vezes.

## Defeitos

Só declarar defeito do sistema quando houver esperado confirmado e observado evidenciado. Se documentos divergirem, classificar a inconsistência documental e solicitar decisão humana. Prioridade e aceite final pertencem ao responsável humano.

<!-- literatura:inicio (gerado por scripts/build_literature_index.py; não editar à mão) -->
## Índice da literatura

Papel: qualidade e testes manuais (qa_myers). Para cada tema, as páginas do PDF onde cada obra mais trata do assunto, no acervo `AI-Agents-Literatura/textos/` (marcas `[[página N]]`). Abrir só as páginas do tema do pedido, ler a página inteira e citar autor, obra e página. O índice aponta onde ler; ele não substitui o texto.

Obras: `dutra` = Dutra, Dominando a Prática de Testes de Software (`dutra-dominando-a-pratica-de-testes-de-software.txt`); `myers` = Myers, The Art of Software Testing (3ª ed., EN) (`myers-the-art-of-software-testing-3ed-en.txt`); `beizer` = Beizer, Software Testing Techniques (2ª ed., EN) (`beizer-software-testing-techniques-2ed-en.txt`); `hetzel` = Hetzel, The Complete Guide to Software Testing (`hetzel-the-complete-guide-to-software-testing-2ed.txt`); `ieee730` = IEEE Std 730-2026 (`ieee-730-2026-software-quality-assurance.txt`); `crosby` = Crosby, Quality Is Free (`crosby-quality-is-free.txt`); `kt` = Kepner e Tregoe, The New Rational Manager (`kepner-tregoe-the-new-rational-manager.txt`); `boehm` = Boehm, Software Engineering Economics (`boehm-software-engineering-economics.txt`).

- **particionamento equivalente**: dutra 42, 43, 44, 45, 46, 47; myers 64, 65, 66, 67, 68, 69; beizer 295
- **análise do valor limite**: dutra 50, 51, 52, 53, 54, 55; myers 69, 71, 75, 96, 204; beizer 224, 317
- **gráfico de causa e efeito**: myers 75, 76, 78, 92, 94, 96
- **tabela de decisão**: myers 76, 86, 89, 94; beizer 6, 238, 239, 240, 242, 243; hetzel 41
- **adivinhação de erros**: myers 95
- **caixa-preta**: dutra 14, 61; myers 22, 23, 56, 63, 159, 247; hetzel 8, 24, 58, 151
- **caixa-branca e cobertura lógica**: dutra 14, 61; myers 56, 58, 59, 60, 97, 104; beizer 69, 70, 130, 134, 250, 385; hetzel 8, 58, 63
- **teste de caminhos e fluxo de dados**: myers 26; beizer 2, 58, 79, 116, 134, 135
- **teste de domínio**: beizer 137, 138, 141, 142, 158, 164
- **máquinas de estado**: beizer 265, 271, 272, 282, 286, 288
- **teste de unidade**: myers 99, 125, 196, 197, 199, 200; beizer 12, 25, 30, 78, 79, 96; hetzel 8, 22, 54, 81, 110, 141; ieee730 61, 67; boehm 74, 87, 98, 116, 409, 636
- **teste de integração**: dutra 61; beizer 30, 55, 77, 78, 158, 310; hetzel 34, 75, 80, 81, 88, 91
- **teste de sistema e categorias**: dutra 61; myers 132, 133, 134, 144, 145, 152; beizer 30, 31, 54, 58, 309, 310; hetzel 8, 27, 82, 83, 86, 119; boehm 409
- **teste de aceitação**: dutra 61; myers 145, 146, 192, 198, 200, 201; beizer 26, 110; hetzel 8, 75, 84, 85, 88, 121; boehm 74, 75, 583, 649
- **regressão**: myers 148, 185, 251; beizer 133, 325, 337, 346, 401; hetzel 92
- **smoke**: dutra 66
- **desempenho, carga e estresse**: dutra 63, 64; myers 137, 138, 220; beizer 52; hetzel 83
- **segurança**: dutra 62; myers 139
- **usabilidade e interface do usuário**: dutra 62; myers 157, 160, 162, 164, 167, 253; beizer 227, 312; hetzel 7, 85, 135; ieee730 22
- **inspeções, walkthroughs e revisões**: myers 34, 35, 36, 37, 38, 51; beizer 21, 109, 313, 314, 338, 349; hetzel 10, 34, 150, 153; ieee730 25; crosby 24, 40, 73, 76, 118, 201; boehm 141, 409, 410, 411, 423, 478
- **depuração**: myers 171, 172, 181, 182, 183, 187; beizer 17, 19, 21, 23, 54, 132; hetzel 6, 64, 87, 111, 148, 154; boehm 444
- **plano de teste e critérios de conclusão**: dutra 13, 59; myers 147, 148, 149, 228, 249, 252; beizer 203; hetzel 18, 34, 77, 88, 121, 122; boehm 74, 149, 402, 428, 459, 632
- **aplicações móveis e web**: myers 215, 227, 228, 233, 250, 253; boehm 328
- **garantia da qualidade**: dutra 8; beizer 10, 12, 13, 18, 55, 331; hetzel 10, 108, 110, 148, 149, 155; ieee730 29, 31, 32, 33, 48, 53
- **custo da qualidade**: hetzel 136; crosby 24, 116, 128, 189, 191, 194
- **análise de problema e causa raiz**: ieee730 53, 70; kt 140, 141, 143, 150, 221, 223
- **métricas**: dutra 84, 85; beizer 168, 176, 181, 182, 183, 184; hetzel 33, 48, 148, 149, 150, 152; ieee730 69; boehm 170, 346, 421, 424, 425, 684
- **risco**: beizer 19, 20, 76, 109; hetzel 17; ieee730 48, 50, 53, 54, 58, 71; kt 89, 98, 99, 103, 126, 143; boehm 324, 328, 611, 614, 615, 677
<!-- literatura:fim -->
