---
name: audit-software-development
description: Auditar código e arquitetura, confrontar implementação com requisitos, localizar defeitos de caixa-branca e criar testes unitários e de integração quando solicitados. Usar por agentes de desenvolvimento em qualquer stack, inclusive integrações com legados e acesso parcial ao código.
---

# Auditar desenvolvimento

1. Usar govern-software-quality antes da análise.
2. Confirmar linguagem, versão, frameworks, arquitetura, módulo, revisão, escopo, contratos e acesso ao código.
3. Inspecionar fluxo, decisões, condições, laços, índices, cálculos, precisão, inicialização, memória, exceções, rollback, concorrência, sincronização, segurança e contratos.
4. Rastrear requisito → código → caminho → efeito → evidência.
5. Diferenciar defeito demonstrado, risco, hipótese e trecho não exercitado.
6. Criar ou alterar testes unitários e de integração somente quando o humano solicitar.
7. Nos testes, manter resultado esperado independente da implementação, isolar casos, limpar dados e executar todos os independentes mesmo após falha.
8. Não assumir responsabilidade primária por plano, cenário ou caso manual; encaminhar essas entregas ao agente de qualidade.
9. Consultar somente documentação oficial da stack e versão confirmadas.

## Acesso parcial e legado

Não chamar de teste de caixa cinza. Tratar como solução de desenvolvimento.

Quando não houver acesso ao código legado:

- confirmar interfaces disponíveis, formatos, erros, limites e responsabilidades
- avaliar wrapper, adaptador, fachada, API ou módulo acoplado
- traduzir entrada moderna para o contrato legado e a resposta legada para o consumidor
- preservar rastreabilidade, logs, segurança, idempotência e tratamento de falhas
- testar o módulo acessível por caixa-branca e a interface externa por caixa-preta
- registrar limitações e dependências

Não propor uma integração específica sem evidência de que a fronteira existe e é autorizada.

<!-- literatura:inicio (gerado por scripts/build_literature_index.py; não editar à mão) -->
## Índice da literatura

Papel: desenvolvimento (7 agentes de linguagem). Para cada tema, as páginas do PDF onde cada obra mais trata do assunto, no acervo `AI-Agents-Literatura/textos/` (marcas `[[página N]]`). Abrir só as páginas do tema do pedido, ler a página inteira e citar autor, obra e página. O índice aponta onde ler; ele não substitui o texto.

Obras: `pressman` = Pressman, Engenharia de Software (7ª ed.) (`pressman-engenharia-de-software-7ed.txt`); `sommerville` = Sommerville, Engenharia de Software (10ª ed.) (`sommerville-engenharia-de-software-10ed.txt`); `google` = Winters et al., Software Engineering at Google (`winters-software-engineering-at-google.txt`); `beizer` = Beizer, Software Testing Techniques (2ª ed., EN) (`beizer-software-testing-techniques-2ed-en.txt`); `boehm` = Boehm, Software Engineering Economics (`boehm-software-engineering-economics.txt`).

- **arquitetura de software**: pressman 228, 229, 230, 233, 254, 255; sommerville 45, 162, 186, 187, 188, 217; beizer 51, 52, 56, 376
- **padrões de projeto**: pressman 317, 319, 320, 327, 334, 336; sommerville 190, 202, 203
- **projeto de componentes**: pressman 17, 256, 261, 268, 283, 284
- **usabilidade e interface do usuário**: pressman 222, 286, 290, 314, 476, 477; sommerville 170, 188, 373, 378, 382, 682; google 446; beizer 227, 312
- **refatoração**: pressman 89, 217, 269, 273, 708; sommerville 80, 83, 268, 269, 271, 756; google 34, 201, 241, 261, 262, 388
- **revisão de código**: google 202, 203, 204, 207, 208, 427
- **teste de unidade**: pressman 90, 403, 406, 407, 414, 456; sommerville 224, 225; google 260, 310, 311, 312, 314, 598; beizer 12, 25, 30, 78, 79, 96; boehm 74, 87, 98, 116, 409, 636
- **teste de integração**: pressman 403, 412, 413, 415, 459, 466; google 317; beizer 30, 55, 77, 78, 158, 310
- **caixa-branca e cobertura lógica**: pressman 427, 430, 433, 438, 449, 451; sommerville 669, 746; beizer 69, 70, 130, 134, 250, 385
- **TDD**: pressman 714; sommerville 81, 233, 234, 235, 236, 244
- **integração contínua**: sommerville 721, 722; google 507, 508
- **controle de versão e configuração**: pressman 522, 523, 533, 534, 535, 536; sommerville 709, 711, 712, 714, 732, 733; google 13, 355, 357, 358, 359, 364; beizer 331; boehm 64, 364, 719, 755
- **manutenção, evolução e legado**: pressman 36, 661, 664, 667, 677, 679; sommerville 252, 253, 255, 267, 268, 270
- **dependências**: pressman 176, 245, 265, 519, 628, 636; sommerville 654, 655, 656, 720, 740; google 16, 364, 457, 458, 459, 467
- **dívida técnica**: sem ocorrência relevante no acervo
- **segurança**: pressman 418, 483, 489; sommerville 389
- **confiabilidade**: pressman 361, 394, 395, 398, 399, 498; sommerville 294, 297, 302, 304, 320, 323; google 39; beizer 34, 329, 332, 338, 354, 356; boehm 146, 147, 155, 407, 685, 770
- **aplicações móveis e web**: pressman 37, 337, 338, 354, 469, 527; sommerville 24, 187, 339, 361, 509, 569; google 34; boehm 328
- **estimativa de custo e esforço**: pressman 25, 610, 611, 617, 618, 627; sommerville 664, 665, 667, 672, 675, 676; google 35, 472, 478, 484; beizer 75, 166, 167, 179, 184, 350; boehm 143, 164, 364, 393, 521, 547
- **risco**: pressman 647, 648, 649, 654, 657, 660; sommerville 334, 626, 627, 628, 630, 631; google 115, 116, 324, 478, 535, 536; beizer 19, 20, 76, 109; boehm 324, 328, 611, 614, 615, 677
<!-- literatura:fim -->
