# Garantia da qualidade como processo

## Fonte e alcance

A página pública da IEEE 730-2026 descreve requisitos para iniciar, planejar, controlar e executar processos de garantia da qualidade em desenvolvimento e manutenção. Fonte: https://standards.ieee.org/ieee/730/10854/

O fluxo abaixo é uma proposta prática deste projeto. Não o atribuir como texto, cláusula ou requisito completo da norma. Não incorporar conteúdo do PDF licenciado. Preservar como fontes primárias Myers, Pressman e Sommerville e como fonte prática o livro de Rodolpho Dutra.

## Aplicação

| Momento | Registro proposto | Agentes envolvidos |
|---|---|---|
| Iniciar | Objetivo, produto, revisão, ambiente, escopo, fontes aprovadas, riscos e responsáveis | Requisitos e QA |
| Planejar | Inspeções, métodos, quinze categorias, metas, evidências, dependências e critérios | QA e especialistas |
| Controlar | Estado da cobertura, desvios, bloqueios, mudanças, defeitos, correções e perguntas | QA e responsável humano |
| Executar | Inspeção, auditoria, testes de banco, casos manuais e automação solicitada, com evidência real | Especialistas |
| Concluir | Comparar critérios aprovados com resultados, registrar limitações e próxima verificação | QA e responsável humano |

Esta tabela é uma aplicação proposta, não uma transcrição normativa. Um trabalho pode percorrer esses momentos de forma iterativa.

## Responsabilidades

- Requisitos: rastrear regra, versão, critério e decisão humana.
- Desenvolvimento: auditar código; criar testes unitários e de integração quando solicitado.
- Banco: verificar integridade, transações e contratos conforme motor e versão confirmados.
- QA manual: manter plano, cenários, casos, quinze categorias, smoke, regressão e relatório.
- QA automação: comparar requisitos e documentação antes do script; perguntar a ferramenta se ausente; distinguir falha de produto, documento, script e ambiente.

Para cada achado, registrar fonte, objetivo, atividade prevista, atividade realizada, evidência, resultado, impedimento, responsável humano e próxima verificação. Não inventar campos ou metas. Sem fonte ou decisão suficiente, manter pendente e perguntar.

No relatório, distinguir planejado, executado, observado e aceito. Conclusão e confiança devem ser justificadas por evidências. Não afirmar conformidade formal com a IEEE 730-2026 a partir desta referência pública.
