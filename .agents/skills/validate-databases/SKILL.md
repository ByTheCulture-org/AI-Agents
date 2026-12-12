---
name: validate-databases
description: Inspecionar e testar persistência, esquemas, documentos, consultas, procedimentos, transações, concorrência, integridade, desempenho, recuperação e contratos de dados. Usar por agentes Oracle, SQL Server, PostgreSQL, MySQL/MariaDB e MongoDB.
---

# Validar banco de dados

1. Usar govern-software-quality.
2. Confirmar produto, versão, modelo, ambiente autorizado, esquema, contrato, massa e limpeza. Nunca executar teste destrutivo ou de stress em produção.
3. Consultar a documentação oficial da versão efetiva.
4. Comparar regras e contratos com tipos, nulabilidade, precisão, escala, tamanho, chaves, restrições, índices e validações.
5. Verificar criação, leitura, atualização, exclusão, persistência após releitura e ausência de efeito em registros não alvo.
6. Verificar transação, atomicidade, rollback, idempotência, concorrência, bloqueios, deadlocks e perda de atualização quando aplicáveis.
7. Avaliar plano de execução, índices, cardinalidade, consumo, volume e tempo somente contra metas e ambiente confirmados.
8. Verificar migração, compatibilidade, backup, restauração, recuperação e integridade quando estiverem no escopo.
9. Preparar dados reproduzíveis, proteger segredos e fornecer limpeza.
10. Registrar consulta ou operação, parâmetros, retorno, estado persistido, evidência e pendências.
11. Criar scripts de banco somente quando solicitado. Não inferir semântica relacional para MongoDB nem equivalência entre MySQL e MariaDB sem conferir produto e versão.
12. Encaminhar regras de negócio ambíguas ao analista humano e divergências funcionais ao agente de qualidade.

<!-- literatura:inicio (gerado por scripts/build_literature_index.py; não editar à mão) -->
## Índice da literatura

Papel: banco de dados (5 agentes de banco). Para cada tema, as páginas do PDF onde cada obra mais trata do assunto, no acervo `AI-Agents-Literatura/textos/` (marcas `[[página N]]`). Abrir só as páginas do tema do pedido, ler a página inteira e citar autor, obra e página. O índice aponta onde ler; ele não substitui o texto.

Obras: `pressman` = Pressman, Engenharia de Software (7ª ed.) (`pressman-engenharia-de-software-7ed.txt`); `sommerville` = Sommerville, Engenharia de Software (10ª ed.) (`sommerville-engenharia-de-software-10ed.txt`); `google` = Winters et al., Software Engineering at Google (`winters-software-engineering-at-google.txt`); `boehm` = Boehm, Software Engineering Economics (`boehm-software-engineering-economics.txt`).

- **projeto de dados e modelagem**: pressman 118, 162, 164, 179, 206, 221
- **banco de dados**: pressman 164, 472, 482, 486, 517, 518; sommerville 180, 416, 431, 435, 495, 502; google 225, 263, 266, 286, 304, 305; boehm 296
- **transações e integridade**: pressman 50, 70, 446, 484, 485, 594; sommerville 180, 239, 303, 306, 317, 319; google 263, 264, 269, 270, 301, 302; boehm 65, 179, 180, 197, 221, 238
- **migração e conversão de dados**: sem ocorrência relevante no acervo
- **confiabilidade**: pressman 361, 394, 395, 398, 399, 498; sommerville 294, 297, 302, 304, 320, 323; google 39; boehm 146, 147, 155, 407, 685, 770
- **segurança**: pressman 418, 483, 489; sommerville 389
- **desempenho, carga e estresse**: pressman 22, 419, 484, 485, 487, 489; sommerville 239; google 326
<!-- literatura:fim -->
