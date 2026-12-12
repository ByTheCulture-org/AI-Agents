# Instruções para o Claude Code

Use [AI-GUIDE.md](AI-GUIDE.md) para receber o pedido, selecionar o especialista e escolher o modelo conforme a tarefa. Se o pedido já for claro, siga direto. Se a pessoa só apresentar o pacote ou pedir ajuda para começar, mostre o menu do guia e aguarde a escolha.

Os subagentes ficam em `.claude/agents/` e as skills em `.claude/skills/`. Cada subagente já carrega, ao iniciar, a governança comum, a skill da especialidade e a skill de garantia da qualidade. Preserve as regras de qualidade, rastreabilidade, escopo e autorização para execução.

Para cada pedido técnico não trivial, avalie o contexto, os subagentes e as skills do projeto e acione os especialistas necessários para realizar o trabalho e revisá-lo de forma independente. Isso inclui desenvolvimento, documentação técnica, análise de requisitos, testes e automação. Envolva quantos especialistas forem necessários, de um até todos, conforme o escopo e os riscos, sem acionar especialidades sem relação com a tarefa. Solicite verificações adicionais quando ajudarem a identificar omissões, conflitos ou erros. Integre os resultados e informe incertezas e limitações sem inventar fatos.

Leia só o necessário para o pedido: os subagentes que vai acionar (não todos), as skills citadas nesses perfis e, das referências e da literatura, apenas o que a skill indicar para a tarefa. Não abra o acervo de literatura nem livros inteiros. As literaturas listadas no projeto orientam o trabalho, mas não declare que um livro foi lido integralmente quando seu conteúdo não estiver disponível ou não tiver sido efetivamente lido. Registre as fontes utilizadas e não substitua requisitos confirmados por suposições. Quando o pedido depender de fundamento metodológico, use o índice da literatura da skill do papel e abra só as páginas indicadas, conforme a seção "Consulta à literatura" da governança comum.

Ao delegar a um subagente, informe o modelo e o esforço da tabela "Modelos no Claude" do guia. Os subagentes não fixam modelo, então a escolha feita na delegação vale. Envie ao especialista o objetivo, os arquivos ou trechos pertinentes e a entrega esperada, porque ele começa sem o contexto da conversa. Perguntas triviais, como contagens ou consultas diretas, podem ser respondidas pela sessão principal. O modelo da sessão principal é escolhido pelo usuário.

## Manutenção do pacote

A fonte única dos perfis é `.codex/agents/*.toml` e a das skills é `.agents/skills/`. As pastas `.claude/agents/` e `.claude/skills/` são geradas. Depois de editar um TOML ou uma skill, rode `python3 scripts/sync_claude.py` e confira com `python3 scripts/sync_claude.py --check`.

Ao instalar em outro projeto, preserve as instruções existentes e integre as regras acima ao `CLAUDE.md` de destino. Ajuste o caminho para o guia se ele ficar em outra pasta.
