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