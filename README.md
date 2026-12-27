# verify-first — verificadores primeiro

Skill aberta (MIT) pra qualquer agente de IA: **sem verificador, não existe pronto.**

Edição completa, baseada nas 12 dicas públicas de Boris Cherny (criador do
Claude Code, dez/2026) **e no podcast inteiro** Lex Fridman #507 com Boris
Cherny e Katelyn Lesse (2h33, transcrição lida por completo em 2026-12-27).
Texto original adaptado; números citados pelos falantes são alegações deles,
sem auditoria independente.

## Instalar
Clone e copie a pasta da skill pra pasta de skills do seu agente:

```bash
git clone https://github.com/zeodest-pixel/verify-first-skill.git
cp -r verify-first-skill/skills/verify-first ~/.claude/skills/   # ou a pasta do seu agente
```

Sem agente com skills? Cole o conteúdo de `skills/verify-first/SKILL.md`
no prompt de sistema da sua IA. Funciona igual.

## O que tem dentro
- `skills/verify-first/SKILL.md` — workflow completo: objetivo sem passo a
  passo, categoria inteira, critérios com número, invariantes, verificadores
  antes de gerar, prova de ponta a ponta, cerca de permissões, medição sem
  achismo, andaime que sai, multiagente com token tendo emprego.
- `skills/verify-first/references/verify-recipe.md` — modelo por tipo de tarefa.
- `skills/verify-first/scripts/check_skill.py` — validador da skill.
- `examples/exemplo-uso.md` — exemplo de uso.

## Regra central
Autonomia se ganha com verificador que pega mais erro que revisão manual.
Humano escolhe problema, desenho e trade-off. IA executa, testa, corrige e
repete até provar. Quem constrói não aprova sozinho o que importa.

Licença: MIT. Usa, copia, modifica, vende, sem pedir. Só mantém o aviso.
