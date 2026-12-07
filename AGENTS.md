# Instruções para o Codex

Use [AI-GUIDE.md](AI-GUIDE.md) para receber o pedido, selecionar o especialista e escolher o modelo conforme a tarefa. Se o pedido já for claro, siga direto. Se a pessoa só apresentar o pacote ou pedir ajuda para começar, mostre o menu do guia e aguarde a escolha.

Os perfis ficam em `.codex/agents/` e as skills em `.agents/skills/`. Use a governança comum, a skill da especialidade e as referências que o trabalho exigir. Preserve as regras de qualidade, rastreabilidade, escopo e autorização para execução.

Use a sessão principal para tarefas simples que ela possa concluir diretamente. Quando delegar, escolha somente os especialistas necessários e solicite o modelo e o esforço definidos no guia. Esse encaminhamento se aplica ao iniciar um subagente. O modelo da sessão principal é escolhido pelo usuário no Codex.

Ao instalar em outro projeto, preserve as instruções existentes e integre as regras acima ao `AGENTS.md` de destino. Ajuste o caminho para o guia se ele ficar em outra pasta.
