# Ferramentas e fluxo de automação

## Seleção obrigatória

Usar a ferramenta indicada pelo usuário. Se não houver indicação, perguntar e aguardar. Não escolher automaticamente.

Ferramentas contempladas:

- Web: Playwright, Cypress, Selenium e Robot Framework.
- Mobile nativo ou híbrido: Appium.
- API: Postman.
- Performance, carga e stress: JMeter, LoadRunner e Artillery.

Outras ferramentas exigem confirmação do usuário e documentação oficial. Confirmar linguagem, versão, ambiente, execução local ou CI, navegadores/dispositivos, credenciais de teste e formato de relatório.

## Qualidade do código de automação

- rastrear teste automatizado ao caso e à fonte
- preferir seletores estáveis confirmados
- evitar esperas fixas quando a ferramenta oferecer sincronização por condição
- isolar dados e estado
- limpar efeitos
- proteger segredos
- registrar falhas com contexto
- não mascarar falha com repetição indiscriminada
- distinguir falha do produto, do script, dos dados e do ambiente
- executar independentes mesmo após falha quando o framework permitir
- manter evidência reproduzível

## API com Postman

Confirmar contrato, método, URL, cabeçalhos, autenticação, corpo, estados, códigos, esquema, efeitos persistidos e limpeza. Não inferir código HTTP ou mensagem sem contrato. Cobrir classes válidas e inválidas, limites, autorização, idempotência e falhas pertinentes ao escopo.

## Performance, carga e stress

Aplicar a referência de govern-software-quality. Performance e carga podem ser manuais, mas automação é recomendada. Stress deve ser automatizado e executado somente em ambiente controlado e autorizado.

Configurar pontos estratégicos, não incrementos unitários. Registrar perfil de transações, carga, duração, rampas ou saltos, repetições, SLA, tempo, vazão, erros, recursos, filas e recuperação. Sem SLA, perfil ou limite confirmados, perguntar.