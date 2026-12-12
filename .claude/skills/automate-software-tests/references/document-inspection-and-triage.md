# Inspeção documental e triagem

## Teste estático da documentação

Antes do código, comparar:

- requisito e regra de negócio
- critério de aceitação
- plano de testes
- cenário
- caso
- massa
- resultado esperado
- automação proposta

Montar rastreabilidade: fonte → regra → cenário → caso → passo/asserção → evidência.

Verificar:

- cada objetivo possui cobertura
- o caso testa o que o requisito afirma
- o esperado não foi copiado do comportamento implementado
- classes, limites, tipos, precisão e tamanho estão coerentes
- positivos, alternativos e negativos são alcançáveis
- pré-condições, dados, limpeza e pós-condições são reproduzíveis
- asserções observam o efeito de negócio e os efeitos proibidos
- casos independentes não compartilham estado indevido
- as quinze categorias foram avaliadas no plano

## Classificação de divergências

- Requisito versus documento de teste: inconsistência documental. Não decidir qual está correto.
- Dois requisitos ou regras conflitantes: decisão de negócio pendente.
- Execução versus caso com esperado sustentado por fonte aprovada: possível defeito do sistema, sujeito à evidência.
- Execução versus caso sem fonte suficiente ou com documentação conflitante: divergência pendente; não chamar de bug do sistema.
- Automação versus caso: primeiro verificar erro no script, dados, ambiente e sincronização antes de atribuir falha ao produto.

Somente o analista de negócios humano ou responsável autorizado valida qual regra documental deve prevalecer. Depois da decisão, atualizar a rastreabilidade e reavaliar os casos afetados.