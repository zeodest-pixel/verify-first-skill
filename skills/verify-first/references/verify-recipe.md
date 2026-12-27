# Verify recipe — modelo por tipo de tarefa

Preencha antes de gerar. Sem verificador preenchido, não começa.

## Campos obrigatórios
- Objetivo (resultado, não passos):
- Categoria inteira ou ocorrência única:
- Critérios de aceite com número:
- Invariantes (o que nunca pode quebrar):
- Como exercitar de ponta a ponta:
- O que reprova:
- Teto (tempo, custo, tentativas) e condição de parada:
- Decisões reservadas ao humano:
- Papéis: executor / avaliador / consultor / memória:
- Medição antes e depois:

## Por tipo
- Web/app: abrir no aparelho real, fluxo principal completo, latência medida, print.
- PDF/documento: renderizar e olhar página por página, texto sem corte.
- Animação/vídeo: vídeo lado a lado com a referência, frame a frame nos hits.
- ML/treino: bateria fixa de perguntas, loss no log, checkpoint verificável, guarda de cota.
- Automação: rodar em ambiente isolado, log de prova, botão de parar, idempotência.
- Multiagente: um orquestrador, papéis distintos, equipe do tamanho do problema, bloqueio sobe com contexto, parcial não flooda.
- Migração: medir CPU/memória/latência antes e depois, custo de fronteira incluído.
