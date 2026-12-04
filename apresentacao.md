# Roteiro da apresentação (5 min, sexta 04/12/2026)

Rascunho do agente, 04/12 às 02h, a meu pedido, a partir do registro (diário meu,
diário do agente, commits). Os trechos **[meu]** são meus: escrevo com as minhas palavras.
Números conferidos no repositório; se eu mudar algum, confiro de novo.

## 1. Pergunta e o que mudou no caminho (0:45)

- Pedi ao agente uma frase: "Faça o trabalho". Ele escolheu o cenário (sistema de
  inscrição, presença e certificado da semana acadêmica) e escreveu o código em cerca
  de 6 minutos, com 16 testes verdes e o formulário quebrado no Chrome (commit `3f10dba`).
- Pergunta inicial: consigo explicar e manter esse código? Com a orientação do professor
  (voicebox), virou: **como uso IA agêntica, com skills, para me apropriar de um código
  legado que um agente escreveu?**
- Hipótese, assinada antes de medir: errar nas regras, não no Python (1); confiança
  acompanhar acertos (2); `ensinar` ser a skill que mais ajuda, porque ataca o Python (5).

## 2. Método e ferramentas (1:00)

| Ferramenta | O que fez por mim |
|---|---|
| Rodadas A e B (`experimento/`) | perguntas "o que acontece se...", respondidas sem executar e conferidas por `conferir.py` |
| Skill `ensinar` (reescrita por mim, `.agents/skills/ensinar`) | mesma ideia, mas pede a justificativa e a linha do código **também quando acerto** |
| Autor separado nos commits | `git blame` mostra o que é do agente e o que é meu |
| Diário do agente e lista de decisões | previsão antes e resultado depois; 13 decisões que ninguém pediu |

Cinco skills rascunhadas pelo agente no formato do voicebox; reescrevi e usei só `ensinar`
por prazo. [meu: uma frase sobre por que escolhi essa]

## 3. O que os números mostram (1:45)

| | Acertos | Confiança |
|---|---|---|
| Rodada A (antes de tudo) | 6 de 6 | 75 em todas |
| Skill `ensinar` (3 perguntas, 31 min) | 3 de 3 respostas; justificativas: 1 completa só depois de pedida, 1 errada (linha chutada), 1 aproximada | 80, 95, 78 |
| Rodada B (depois de `ensinar`) | 5 certas e 1 parcial, de 6 (leitura do agente; confirmar com o meu diário) | 95 em cinco; **50** na parcial |

- **Item 1:** as respostas certas vieram mesmo com o Python fraco; o único erro
  (rodada B, pergunta 1) foi uma regra do agente: a coordenação confere só a senha e
  aceita qualquer usuário (decisão 12). [meu: se sustentou ou não]
- **Item 2:** na rodada A a confiança foi igual em tudo; na B, a mais baixa caiu na
  pergunta mais fraca. Mas na `ensinar` a confiança mais alta (95) foi na justificativa
  errada. Confiança acompanhou o **resultado**, não o **entendimento**.
- **Item 5:** `ensinar` foi a única ferramenta que mostrou que acertar não era entender:
  na pergunta 2 acertei a resposta e chutei a linha. Aprendi `ids = set(ids)`.

## 4. O que eu não esperava (0:45)

[meu]

## 5. Limites e o que falta (0:45)

- Respostas da rodada A foram escritas fora do repositório e transcritas depois da
  conferência; vale como evidência fraca.
- Perguntas, código e conferência são do mesmo agente. Uma pessoa, poucas perguntas.
- A manutenção 1 (fazer coisa nova, sem agente) é depois desta apresentação, até 07/12;
  a manutenção 2 foi cortada. Os itens 3 e 4 da hipótese ainda não têm resposta.
- [meu: recado para quem for começar, uma frase]

## Perguntas que o professor pode fazer (treinar sem agente)

- Por que o formulário falhava no navegador e não nos testes?
- Onde fica a regra dos 75% e quem a escolheu? (`servico.py`, `MINIMO_PRESENCA`; o agente)
- O que `ids = set(ids)` faz e por que importa na inscrição?
- O que o `git blame` mostra como meu?
- Por que `BEGIN IMMEDIATE`?
