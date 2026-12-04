# Proveniência e transformação dos agentes

Esta revisão foi comparada com quatro arquivos TOML e um README de referência fornecidos pelo titular do projeto nesta conversa. Os arquivos de origem não foram publicados neste repositório porque contêm contexto específico de uma iniciativa anterior. Nenhuma leitura do computador do usuário foi necessária nesta revisão.

## O que foi preservado dos quatro perfis

| Origem | Destino | Conteúdo preservado |
|---|---|---|
| `po_requisitos.toml` | `po_requisitos.toml` | Inventário completo dos itens, comparação com revisão-base, matriz por critério, lacunas, separação entre código, teste e aceite |
| `qa_myers.toml` | `qa_myers.toml` | Quatro níveis de cobertura, smoke e cobertura ampliada, técnicas de Myers, modelo procedural de caso, TIUT com faixas e valores, continuidade após showstopper e catálogo de bugs |
| `delphi_fullstack.toml` | `delphi_fullstack.toml` e base metodológica dos demais perfis de desenvolvimento | Rastreio da jornada, testes executáveis de unidade e integração, condições, limites, contratos, massa, execução e evidências |
| `banco_dados.toml` | Cinco perfis de banco | Rastreio aplicação–persistência, fixtures, transações, retorno e estado persistido, asserções e limpeza, além das regras compartilhadas de cobertura e relato |

As instruções compartilhadas dos quatro originais foram mantidas nos agentes derivados: operação independente por profissional e módulo, escopo integral, perguntas sobre lacunas, expectativa independente do código, cobertura de caixa preta e branca, documentação reproduzível, classificação TIUT, execução da suíte viável e relatório consolidado. O catálogo de bugs do README original foi adaptado no arquivo `docs/BUGS.md`.

## O que foi adaptado

- Referências a cliente, produto, iniciativa, Jira obrigatório e regras fiscais foram substituídas por projeto, item de trabalho, fonte aprovada e regras de negócio.
- Referências que exigiam sempre o agente Delphi ou um banco específico passaram a apontar para o especialista selecionado, sem criar dependência obrigatória entre perfis.
- Exemplos de SQL relacional foram reescritos para MongoDB quando não cabia aplicar o mesmo modelo de consultas, transações e nulos.
- O perfil MySQL/MariaDB exige identificar o produto e a versão antes de escolher sintaxe ou comportamento.
- React Native trata o backend como contrato independente da tecnologia do aplicativo.

## O que foi acrescentado

Os perfis Java, TypeScript/JavaScript, Python, PHP, .NET e React Native receberam a metodologia comum derivada do perfil de desenvolvimento anterior e orientações específicas de reconhecimento de stack. Os cinco perfis de dados receberam a metodologia comum derivada do perfil de banco anterior e cuidados próprios de cada motor.

Essas orientações de tecnologia foram redigidas como pontos de verificação, com base em conhecimento geral de engenharia e nos manuais oficiais reunidos em `docs/REFERENCIAS.md`. A lista de referências é um roteiro de consulta futura, não uma afirmação de leitura exaustiva de cada manual nem de validação em um projeto real.

## Limites

A comparação preserva métodos e regras, mas reformula trechos contextuais e não pretende ser uma transcrição literal. A presença dos TOML no repositório não prova que tenham sido carregados pelo Codex ou executados em uma aplicação. Valide em repositórios representativos antes de considerar resultados de execução.
