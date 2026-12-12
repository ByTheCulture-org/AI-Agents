---
name: automate-software-tests
description: Inspecionar requisitos e documentação de testes, criticar coerência e rastreabilidade, selecionar a ferramenta confirmada pelo usuário e criar ou revisar automação Web, mobile, API e performance. Usar pelo agente de automação com Playwright, Cypress, Selenium, Robot Framework, Appium, Postman, JMeter, LoadRunner ou Artillery.
---

# Automatizar testes de software

1. Usar govern-software-quality.
2. Ler references/document-inspection-and-triage.md antes de automatizar.
3. Ler references/automation-tools-and-workflow.md depois que a ferramenta estiver confirmada.
4. Receber requisitos, regras, critérios, plano, cenários e casos. Não converter documentação em código sem inspeção.
5. Comparar a documentação de requisitos com os documentos de teste e verificar cobertura, coerência, limites, positivos, negativos, dados, esperado, rastreabilidade e viabilidade.
6. Devolver inconsistências e perguntas ao agente de qualidade e ao analista de negócios humano. Não corrigir a regra por conta própria.
7. Se o usuário não informar a ferramenta, perguntar qual deseja e aguardar. Não escolher um padrão.
8. Criar automação somente após a documentação necessária estar coerente ou as decisões pendentes terem sido respondidas.
9. Após executar, comparar observado com o esperado confirmado e preservar logs, relatórios, traces, requisições e evidências.
10. Não classificar como bug do sistema uma divergência cujo esperado não esteja confirmado.
11. Separar revisão documental, código gerado, execução realizada e resultado.

Automatizar somente o escopo solicitado e usar documentação oficial da ferramenta e versão efetiva.

<!-- literatura:inicio (gerado por scripts/build_literature_index.py; não editar à mão) -->
## Índice da literatura

Papel: automação de testes (qa_automacao). Para cada tema, as páginas do PDF onde cada obra mais trata do assunto, no acervo `AI-Agents-Literatura/textos/` (marcas `[[página N]]`). Abrir só as páginas do tema do pedido, ler a página inteira e citar autor, obra e página. O índice aponta onde ler; ele não substitui o texto.

Obras: `dutra` = Dutra, Dominando a Prática de Testes de Software (`dutra-dominando-a-pratica-de-testes-de-software.txt`); `myers` = Myers, The Art of Software Testing (3ª ed., EN) (`myers-the-art-of-software-testing-3ed-en.txt`); `crispin` = Crispin e Gregory, Agile Testing (`crispin-gregory-agile-testing.txt`); `beizer` = Beizer, Software Testing Techniques (2ª ed., EN) (`beizer-software-testing-techniques-2ed-en.txt`); `google` = Winters et al., Software Engineering at Google (`winters-software-engineering-at-google.txt`); `boehm` = Boehm, Software Engineering Economics (`boehm-software-engineering-economics.txt`).

- **automação de testes**: myers 192, 200; crispin 35, 226, 309, 335, 356, 524; beizer 325, 339; google 235, 236, 240, 254, 257, 258
- **testes em times ágeis**: myers 192; crispin 137, 149, 171, 314, 315, 563
- **TDD**: crispin 45, 139, 153, 161, 284, 569
- **regressão**: myers 148, 185, 251; crispin 298, 302, 311, 474, 498, 536; beizer 133, 325, 337, 346, 401; google 323, 327
- **smoke**: dutra 66; crispin 215, 364
- **teste de unidade**: myers 99, 125, 196, 197, 199, 200; crispin 156, 159, 160, 284, 330, 342; beizer 12, 25, 30, 78, 79, 96; google 260, 310, 311, 312, 314, 598; boehm 74, 87, 98, 116, 409, 636
- **teste de integração**: dutra 61; crispin 178, 216, 269, 479; beizer 30, 55, 77, 78, 158, 310; google 317
- **teste de sistema e categorias**: dutra 61; myers 132, 133, 134, 144, 145, 152; crispin 497; beizer 30, 31, 54, 58, 309, 310; boehm 409
- **teste de aceitação**: dutra 61; myers 145, 146, 192, 198, 200, 201; crispin 140, 170, 285, 403, 533, 572; beizer 26, 110; boehm 74, 75, 583, 649
- **desempenho, carga e estresse**: dutra 63, 64; myers 137, 138, 220; crispin 260, 262, 263, 274, 277, 391; beizer 52; google 326
- **segurança**: dutra 62; myers 139; crispin 264, 265, 266
- **aplicações móveis e web**: myers 215, 227, 228, 233, 250, 253; crispin 212, 253, 548; google 34; boehm 328
- **particionamento equivalente**: dutra 42, 43, 44, 45, 46, 47; myers 64, 65, 66, 67, 68, 69; beizer 295
- **análise do valor limite**: dutra 50, 51, 52, 53, 54, 55; myers 69, 71, 75, 96, 204; beizer 224, 317
- **caixa-preta**: dutra 14, 61; myers 22, 23, 56, 63, 159, 247
- **caixa-branca e cobertura lógica**: dutra 14, 61; myers 56, 58, 59, 60, 97, 104; crispin 403; beizer 69, 70, 130, 134, 250, 385
- **integração contínua**: crispin 103, 151, 152, 161, 321, 364; google 507, 508
- **métricas**: dutra 84, 85; crispin 115, 116, 117, 118, 398, 477; beizer 168, 176, 181, 182, 183, 184; google 156, 157, 158, 161, 162, 166; boehm 170, 346, 421, 424, 425, 684
- **risco**: crispin 187, 189, 326, 391, 447, 448; beizer 19, 20, 76, 109; google 115, 116, 324, 478, 535, 536; boehm 324, 328, 611, 614, 615, 677
<!-- literatura:fim -->
