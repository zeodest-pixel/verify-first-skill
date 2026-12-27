# verify-first

**Verificadores primeiro** — uma skill aberta (MIT) para agentes de IA que programam.

Regra central: **sem verificador, não existe "pronto".** Autonomia se ganha com
checagens que pegam problema melhor que revisão manual, não com confiança no modelo.

Inspirada nas dicas públicas de Boris Cherny (criador do Claude Code, dez/2026):
dê o objetivo, não o passo a passo; monte os verificadores antes de gerar;
exercite o resultado de ponta a ponta; meça e expanda aos poucos.
Texto original, sem cópia.

## Instalar

### Claude Code / agentes compatíveis com skills
```bash
git clone https://github.com/zeodest-pixel/verify-first-skill.git
cp -r verify-first-skill/skills/verify-first ~/.claude/skills/
```
Ou copie a pasta `skills/verify-first` para a pasta de skills do seu agente
(`.claude/skills/` no projeto, ou equivalente).

### Qualquer outra IA
Cole o conteúdo de `skills/verify-first/SKILL.md` nas instruções do seu agente.

## Usar
Peça: *"usa verify-first: objetivo X, prova exigida Y"* — ou deixe a skill
disparar sozinha em tarefas com artefato (código, site, app, PDF, animação).

## Estrutura
- `skills/verify-first/SKILL.md` — a skill
- `skills/verify-first/references/verify-recipe.md` — modelo de receita por tipo de tarefa
- `skills/verify-first/scripts/check_skill.py` — validador da skill
- `examples/` — exemplos de uso

## Licença
MIT — usa, copia, modifica e vende, só mantém o aviso de copyright.
