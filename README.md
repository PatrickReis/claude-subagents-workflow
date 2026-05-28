# Claude Code — Workflow Subagents
### Dev → Test → Commit → PR → Review

Workflow completo automatizado com subagentes do Claude Code para o plano Pro.

---

## 📁 Estrutura

```
seu-projeto/
├── CLAUDE.md                    ← contexto do projeto para o Claude
└── .claude/
    └── agents/
        ├── developer.md         ← implementa features/fixes
        ├── tester.md            ← roda testes e valida
        ├── git-manager.md       ← commit + push + abre PR
        └── code-reviewer.md     ← revisa a PR no GitHub
```

---

## 🚀 Instalação

### 1. Copie os arquivos para o seu projeto
```bash
# Na raiz do seu projeto
cp -r .claude/ seu-projeto/
cp CLAUDE.md seu-projeto/
```

### 2. Instale e autentique o GitHub CLI
```bash
# macOS
brew install gh

# Ubuntu/Debian
sudo apt install gh

# Autenticar
gh auth login
```

### 3. Confirme que o Claude Code está instalado
```bash
claude --version
```

---

## ▶️ Como usar

Abra o Claude Code na raiz do seu projeto:
```bash
cd seu-projeto
claude
```

Use o prompt de workflow:
```
Execute o workflow completo para a seguinte task:

TASK: Adicionar validação de email no cadastro de usuários
BRANCH: feat/email-validation
ISSUE: #42

1. Use o subagente `developer` para implementar
2. Aguarde o resultado e use o subagente `tester` para validar
3. Se tester APROVAR → use `git-manager` para commitar e abrir PR
4. Se tester REPROVAR → volte ao `developer` com o relatório de falhas
5. Após PR aberta → use `code-reviewer` para revisar
6. Me apresente o resultado final com a URL da PR
```

---

## 🔄 Fluxo de execução

```
Você (prompt)
     │
     ▼
Orquestrador (Claude Code principal)
     │
     ├──► developer    → implementa o código
     │         │
     │         ▼
     ├──► tester       → roda testes
     │         │
     │    ┌────┴──────────────────┐
     │    │ APROVADO              │ REPROVADO
     │    ▼                       ▼
     ├──► git-manager        developer
     │    (commit+PR)        (corrige)
     │         │
     │         ▼
     └──► code-reviewer
          (revisa PR)
               │
               ▼
         URL da PR + relatório
```

---

## ⚙️ Personalizar agentes

Cada agente é um arquivo Markdown com frontmatter YAML.
Para ajustar o modelo de cada agente, edite o campo `model`:

```yaml
---
model: claude-haiku-4-5-20251001   # mais barato, para lint/busca
model: claude-sonnet-4-6           # padrão recomendado
---
```

**Dica para economizar tokens no Pro:**
- `developer` e `code-reviewer` → `claude-sonnet-4-6`
- `tester` → pode usar `claude-haiku-4-5-20251001` para tarefas simples

---

## ⚠️ Observações para o plano Pro

- Claude Code e claude.ai **compartilham** o mesmo budget de tokens
- Um ciclo completo (developer + tester + git + reviewer) consome bastante
- Recomendado: use o workflow em tarefas com escopo bem definido
- Use `/clear` entre workflows para liberar contexto

---

## 🛠️ Troubleshooting

**`gh: command not found`**
→ Instale o GitHub CLI: https://cli.github.com

**`gh: not authenticated`**
→ Rode `gh auth login` e siga as instruções

**Tester reprova mas o código parece certo**
→ Verifique se as dependências estão instaladas (`npm install`)

**Agente não encontrado**
→ Confirme que os arquivos estão em `.claude/agents/` na raiz do projeto
