# Catálogo de bugs por nível de teste

Os exemplos são ilustrativos. O resultado esperado de cada projeto vem do requisito aprovado. Inspeção de código não equivale a falha observada em execução.

## Unidade e caixa branca

| Bug possível | Definição curta | Exemplo |
|---|---|---|
| Código inalcançável | Nenhum caminho chega ao trecho | Um retorno incondicional antecede a gravação |
| Saída prematura | Rotina termina antes da tarefa | Um item isento interrompe a soma dos demais |
| Condição invertida | Executa o ramo oposto | Bloqueia quando `ativo = true` deveria permitir |
| E/OU trocado | Combinação booleana errada | Exige e-mail e telefone quando um deles basta |
| Condição mascarada | Uma condição não afeta o resultado | Em `A || (A && B)`, B não muda a decisão |
| Limite incorreto | Extremo incluído ou excluído errado | Regra aceita 10, código usa `valor < 10` |
| Item omitido no laço | Um elemento não é processado | Soma quatro de cinco parcelas |
| Índice fora da faixa | Acessa posição inexistente | Lê o sexto item de vetor com cinco |
| Laço infinito | Saída nunca é alcançada | Índice não avança diante de item vazio |
| Divisão por zero | Divisor pode ser zero | Média de lista vazia sem tratamento |
| Truncamento ou arredondamento | Descarta fração ou arredonda cedo | Arredonda cada item quando deveria arredondar o total |
| Estado residual | Chamada herda valor anterior | Segundo pedido herda desconto do primeiro |
| Referência inválida | Usa objeto ausente ou liberado | Acessa conexão já fechada |
| Lógica duplicada divergente | Cópias da regra discordam | Um módulo aceita 10 e outro rejeita |
| Exceção ocultada | Falha é convertida em sucesso | Gravação falha, método retorna verdadeiro |

## Integração e caixa branca

| Bug possível | Definição curta | Exemplo |
|---|---|---|
| Parâmetros trocados | Consumidor recebe posições erradas | Filial no lugar de cliente |
| Tipo incompatível | Campo enviado difere do contrato | Texto onde se exige número |
| Campo omitido | Dado obrigatório não é enviado | Falta identificador do documento |
| Unidade divergente | Lados interpretam grandeza diferente | Centavos interpretados como reais |
| Nulabilidade incompatível | Um lado admite nulo e outro rejeita | Coluna obrigatória recebe null |
| Versão de contrato incompatível | Produtor e consumidor esperam formatos distintos | Campo renomeado só num lado |
| Gravação parcial | Falha deixa efeito incompleto | Cabeçalho salvo sem itens |
| Duplicação na tentativa | Reenvio cria segundo efeito | Duas cobranças após timeout |
| Leitura desatualizada | Consulta precede confirmação | Serviço publica saldo antigo |
| Atualização perdida | Concorrência sobrescreve efeito | Duas sessões incrementam, só uma persiste |
| Deadlock | Há ciclo comprovado de espera | Transações retêm recursos em ordem oposta |
| Falha ocultada | Origem anuncia sucesso após rejeição no destino | Tela confirma envio recusado pela API |

A demora sozinha não prova deadlock. Registre o diagnóstico do banco ou o ciclo de espera.

## Função e sistema, caixa preta

| Bug possível | Definição curta | Exemplo |
|---|---|---|
| Função ausente | Operação prevista indisponível | Não existe cancelamento aprovado |
| Regra incorreta | Jornada diverge do critério | Cliente isento recebe cobrança |
| Entrada inválida mal tratada | Falha inadequada para dado inválido | Formulário encerra em vez de informar o erro |
| Limite incorreto | Aceita ou rejeita fronteira errada | Intervalo 0 a 10 aceita 11 |
| Cálculo divergente | Saída difere do esperado | Total de três itens de 10 é 29,99 |
| Entrada mal interpretada | Formato muda o valor | 10,25 vira 1.025 |
| Mensagem insuficiente | Usuário não sabe o que corrigir | Apenas “inválido”, sem campo |
| Perda de dados | Valor confirmado desaparece | Campo vazio após reabrir |
| Associação errada | Valor aparece em outra entidade | Pedido de um cliente no extrato de outro |
| Duplicação | Uma ação produz dois efeitos | Segundo clique cria cobrança extra |
| Sequência incorreta | Ordem válida deixa estado errado | Editar, cancelar, reabrir mantém alteração |
| Permissão incorreta | Perfil executa ação vedada | Consulta altera cadastro |
| Desempenho fora da meta | Tempo excede meta definida | Consulta de 8 s diante de meta de 3 s |
| Ambiente incompatível | Falha em versão suportada | Controle ausente em navegador homologado |

## Registro de execução

Para cada bug: versão, ambiente, dados, caso/passo, resultado esperado, observado, evidência, impacto e como reproduzir. Se houver showstopper, registre último passo válido, primeiro bloqueado, casos independentes executados e verificações pendentes de retomada.
