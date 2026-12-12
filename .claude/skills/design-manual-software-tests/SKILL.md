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