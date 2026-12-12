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