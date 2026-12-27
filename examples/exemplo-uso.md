# Exemplo de uso

Pedido fraco: "corrige esse teste instável, roda 5 vezes, me traz a lista."

Pedido verify-first: "Corrija a causa raiz de todos os testes instáveis.
Use os dados do CI pra achar. Seja exaustivo e mantenha corrigido toda
semana. Critério: zero teste instável em 20 execuções seguidas do CI.
Invariante: nenhum teste apagado pra passar. Teto: 2 horas por semana.
Decisão reservada: mudar arquitetura de teste. Prove com o link do CI verde."

O agente executa dentro da cerca, o avaliador confere, e só sobe resultado,
bloqueio ou decisão. Sem prova, não existe pronto.
