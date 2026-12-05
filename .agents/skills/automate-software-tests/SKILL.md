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