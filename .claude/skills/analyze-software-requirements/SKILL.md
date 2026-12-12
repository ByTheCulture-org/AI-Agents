---
name: analyze-software-requirements
description: Inspecionar requisitos, critérios de aceitação, regras de negócio, contratos, estados, dados e objetivos mensuráveis antes de desenvolvimento ou testes. Usar para localizar ambiguidades, conflitos, omissões e produzir rastreabilidade sem inventar comportamento.
---

# Analisar requisitos e regras de negócio

1. Usar govern-software-quality e obedecer à regra de não suposição.
2. Inventariar fontes, versão, vigência, responsáveis e escopo.
3. Identificar ator, objetivo, pré-condições, fluxo principal, alternativos, exceções, estados, transições, dados, tipos, limites, formatos, permissões, integrações e efeitos persistidos.
4. Exigir objetivos mensuráveis para performance, carga, disponibilidade, recuperação e demais categorias aplicáveis.
5. Comparar requisito, regra, exemplo aprovado, contrato, documentação e comportamento existente. O código prova o implementado, não o desejado.
6. Produzir matriz: fonte → regra/objetivo → critério verificável → dados/limites → efeito observável → dependência → dúvida.
7. Separar omissão, ambiguidade, contradição e decisão de negócio.
8. Formular uma pergunta objetiva para cada decisão bloqueada.
9. Não escrever resultado esperado onde a fonte não o determina.
10. Quando solicitado, propor redação somente com conteúdo confirmado e manter lacunas visíveis.

Entregar informações confirmadas aos agentes de desenvolvimento, banco e qualidade sem decidir prioridade ou aceite no lugar do analista de negócios humano.

<!-- literatura:inicio (gerado por scripts/build_literature_index.py; não editar à mão) -->
## Índice da literatura

Papel: requisitos e regras de negócio (po_requisitos). Para cada tema, as páginas do PDF onde cada obra mais trata do assunto, no acervo `AI-Agents-Literatura/textos/` (marcas `[[página N]]`). Abrir só as páginas do tema do pedido, ler a página inteira e citar autor, obra e página. O índice aponta onde ler; ele não substitui o texto.

Obras: `sommerville` = Sommerville, Engenharia de Software (10ª ed.) (`sommerville-engenharia-de-software-10ed.txt`); `pressman` = Pressman, Engenharia de Software (7ª ed.) (`pressman-engenharia-de-software-7ed.txt`); `cohn` = Cohn, Desenvolvimento de Software com Scrum (`cohn-desenvolvimento-de-software-com-scrum.txt`); `hetzel` = Hetzel, The Complete Guide to Software Testing (`hetzel-the-complete-guide-to-software-testing-2ed.txt`); `boehm` = Boehm, Software Engineering Economics (`boehm-software-engineering-economics.txt`).

- **engenharia de requisitos**: sommerville 55, 100, 110, 124, 133, 134; pressman 126, 129, 146, 147, 148, 712
- **elicitação de requisitos**: sommerville 100, 111, 112, 116, 118, 127
- **especificação de requisitos**: sommerville 55, 119, 332; pressman 128, 521; hetzel 82; boehm 508
- **requisitos não funcionais**: sommerville 100, 106, 108, 109, 111, 126
- **validação de requisitos**: sommerville 127; pressman 129; hetzel 27, 36, 39, 40, 97, 179; boehm 75
- **casos de uso**: sommerville 123, 124, 142, 143, 194, 371; pressman 148, 158, 591, 615, 616, 731; cohn 246
- **histórias de usuário**: sommerville 550, 749; cohn 149, 245, 252, 255, 260, 272
- **backlog e priorização**: sommerville 85, 86, 97, 112, 252, 727; pressman 68, 81, 95, 96, 142, 653; cohn 138, 249, 250, 332, 333, 334
- **critérios de aceitação**: sommerville 241
- **rastreabilidade**: sommerville 130; boehm 74
- **gerenciamento de mudanças**: sommerville 96, 130, 131, 708, 724, 725; pressman 388, 709; hetzel 91, 148
- **prototipação**: sommerville 61, 62, 63, 64, 69, 116; pressman 57, 63, 64, 97, 199, 311; cohn 279; hetzel 40; boehm 67, 316, 317, 318, 319, 682
- **regras de negócio**: sommerville 255, 442; pressman 664, 676
- **usabilidade e interface do usuário**: sommerville 170, 188, 373, 378, 382, 682; pressman 222, 286, 290, 314, 476, 477; cohn 165, 278, 289, 457; hetzel 7, 85, 135
- **estimativa de custo e esforço**: sommerville 664, 665, 667, 672, 675, 676; pressman 25, 610, 611, 617, 618, 627; cohn 187, 292, 302, 305, 307, 310; hetzel 45, 48, 111, 118, 153, 154; boehm 143, 164, 364, 393, 521, 547
- **risco**: sommerville 334, 626, 627, 628, 630, 631; pressman 647, 648, 649, 654, 657, 660; cohn 9, 133, 136, 196, 305, 306; hetzel 17; boehm 324, 328, 611, 614, 615, 677
<!-- literatura:fim -->
