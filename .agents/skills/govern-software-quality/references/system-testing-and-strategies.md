# Etapas, estratégias e categorias de teste de sistema

## Função e sistema

O mercado pode agrupar testes de função e sistema numa entrega única, mas preservar a distinção:

- Etapa de função: comparar cada funcionalidade e regra de negócio com a especificação externa.
- Etapa de sistema: comparar o produto com objetivos mensuráveis, requisitos não funcionais e acordos de serviço.

A ordem não é rígida. Usar "etapas", não "níveis".

## Smoke e regressão

Executar smoke preferencialmente no primeiro teste após a liberação para o ambiente de testes e no início da regressão. Percorrer rapidamente o caminho feliz ponta a ponta, desde a ação inicial até o objetivo de negócio.

Uma falha no smoke sinaliza instabilidade, mas não cancela verificações independentes. Registrar o ponto da falha, bloquear somente os caminhos dependentes e continuar toda a suíte capaz de produzir resultado válido.

Após correção, retestar o defeito, retomar bloqueados e executar a regressão impactada. Rodar a suíte completa quando a mudança e suas dependências justificarem.

## Quinze categorias

Avaliar todas e registrar: objetivo e fonte, aplicabilidade, risco, método, ambiente, dados, evidência e responsável. Usar "não aplicável" somente com justificativa; quando não for possível executar, orientar a verificação humana.

1. Implementação das funcionalidades.
2. Performance ou desempenho.
3. Carga ou volume.
4. Stress.
5. Armazenamento.
6. Instalação.
7. Configuração.
8. Compatibilidade e conversão.
9. Manutenção e suporte.
10. Confiabilidade.
11. Recuperação.
12. Procedimentos.
13. Segurança.
14. Usabilidade.
15. Documentação.

## Performance

Medir sob condições normais, inicialmente com acesso ou requisição única, comparando tempo de resposta, vazão e recursos com metas e SLA confirmados. Sem meta mensurável, perguntar; não escolher um limite usual.

## Carga ou volume

Testar valores estratégicos até o limite declarado, sem incrementar uma unidade por execução.

1. Medir a linha de base com uma requisição ou carga mínima representativa.
2. Selecionar um ou poucos pontos intermediários com alto poder diagnóstico, considerando alvo, risco, arquitetura e resultados já observados.
3. Executar o limite operacional declarado quando for seguro e autorizado.
4. Se um ponto intermediário já se aproximar ou ultrapassar o SLA, usar pontos adicionais para localizar a degradação, sem repetir cargas que pouco acrescentam.
5. Usar busca por intervalos ou bisseção para refinar o limiar quando necessário.
6. Registrar carga, perfil de transações, duração, ambiente, resposta, vazão, erros e recursos em cada ponto.

Exemplo didático: para alvo de 1.000 requisições, uma sequência pode começar em 1 e 500; os próximos pontos dependem dos resultados. O exemplo não vira regra fixa.

Preservar os dois eixos:

- carga de atividade, concorrência ou requisições
- volume de dados, arquivos, registros, filas ou transações acumuladas

Performance e carga podem ser manuais em situações justificadas, mas a automação é recomendada para precisão, concorrência, repetibilidade e métricas.

## Stress

Executar acima do limite operacional até falha, interrupção ou degradação crítica, exclusivamente em ambiente controlado e autorizado. Automatizar o stress. Usar saltos estratégicos ou crescimento geométrico para encontrar a região de falha e bisseção para refiná-la; não aumentar de uma unidade por vez.

Responder obrigatoriamente:

1. O sistema se degrada de forma controlada ou interrompe seu funcionamento?
2. Envia mensagens de erro adequadas aos usuários e à equipe responsável?
3. As requisições são enfileiradas e processadas depois da normalização?
4. Há perda de transações ou comprometimento da integridade?
5. Quanto tempo leva para voltar ao ar?
6. Exige intervenção humana ou possui autorrecuperação?
7. A interrupção expõe vulnerabilidade ou oportunidade de ataque?

Observar ainda: ponto de degradação e falha, transações em andamento, duplicações, ordem e consumo de filas, consistência entre camadas, recurso esgotado, gargalo, alertas, atendimento parcial, comportamento após reduzir a carga, reinicialização e recuperação.

O perfil de transações deve representar jornadas reais confirmadas. Usar métricas reais quando disponíveis. Sem perfil ou distribuição confirmados, perguntar; não inventar.