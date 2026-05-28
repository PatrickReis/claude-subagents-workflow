# Workflow: Dev → Test → PR → Review

Este projeto usa um workflow de subagentes para automatizar o ciclo completo de desenvolvimento.

## Agentes disponíveis
- **developer** — implementa features e fixes
- **tester** — valida a implementação rodando testes
- **git-manager** — cria commit, push e abre a PR
- **code-reviewer** — revisa a PR e adiciona comentários

## Como acionar o workflow completo

Use este prompt padrão no Claude Code:

```
Execute o workflow completo para a seguinte task:

TASK: <descrição da feature ou bug>
BRANCH: <nome-da-branch> (ex: feat/add-user-auth)
ISSUE: #<número> (opcional)

1. Use o subagente `developer` para implementar
2. Aguarde o resultado e use o subagente `tester` para validar
3. Se tester APROVAR → use `git-manager` para commitar e abrir PR
4. Se tester REPROVAR → volte ao `developer` com o relatório de falhas
5. Após PR aberta → use `code-reviewer` para revisar
6. Me apresente o resultado final com a URL da PR
```

## Convenções do projeto

- **Branch naming**: `feat/`, `fix/`, `refactor/`, `chore/`
- **Commits**: Conventional Commits (feat, fix, refactor, test, docs)
- **Testes**: rodar antes de qualquer PR
- **PR**: sempre com descrição completa do que foi feito

## Pré-requisitos

- `gh` (GitHub CLI) instalado e autenticado: `gh auth login`
- Git configurado com remote origin
- Dependências instaladas (`npm install` / `pip install` / etc.)
