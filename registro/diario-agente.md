# Diário do agente

Escrito pelo agente durante o trabalho. Horários tirados do relógio da máquina (`date`).
Harness: Claude Code 2.1.332. Modelo: claude-opus-5-5. Sistema: Windows 10, Python 3.13.15.
Gasto: não é visível para o agente; a pessoa deve anotar o valor mostrado por `/cost`.

## 25/11/2026 16:44 — início

- Pedido recebido, na íntegra: "Faça o trabalho. Ele pode ser feito individualmente."
- A pergunta, o cenário e a hipótese da proposta foram escolhidos pelo agente.
- Não há Flask, pytest, LaTeX nem Docker na máquina.

## Etapa 1: regras e banco — previsão

- Tempo: 10 min. Espero que os testes achem 1 ou 2 erros meus.
- Onde acho que vai dar problema: conflito de horário entre atividades e contagem de vagas.

### Etapa 1 — o que aconteceu (16:47)

- Primeira tentativa de gravar os arquivos por um comando único do shell foi recusada
  (`unexpected EOF while looking for matching`); nada foi gravado. Reescrevi com a
  ferramenta de escrita de arquivos. Não investiguei a causa.
- 10 testes, todos passaram na primeira execução. Previsão errada nos dois pontos:
  levou cerca de 1 min e meio, e os testes não acharam erro.
- Ressalva: os testes foram escritos por quem escreveu o código, na mesma hora. Passar
  de primeira pode significar só que os dois têm o mesmo ponto cego.

## Etapa 2: servidor e páginas — previsão (antes de escrever)

- Tempo: 5 min. Delegação: total; ninguém revisou a etapa 1 ainda.
- Onde acho que vai dar problema: senha da coordenação e escape de HTML. Vou testar
  com o servidor de verdade, por HTTP, e não só com testes de função.

### Etapa 2 — o que aconteceu (16:48)

- 16 testes (6 por HTTP, com o servidor no ar), todos passaram na primeira execução.

## Etapa 3: verificar a verificação — previsão (antes de executar)

- Vou usar o sistema num Chrome de verdade e estragar o código de propósito, uma linha
  por vez, para ver se os testes percebem (mutação).
- Mutação: espero que 1 ou 2 de 10 escapem.
- Navegador: suspeito que o envio de formulário falhe. O servidor manda
  `Referrer-Policy: no-referrer` e recusa `Origin` diferente do próprio host; acho que
  com essa política o navegador envia `Origin: null`. Os testes não mandam `Origin` e
  por isso não veriam.

### Etapa 3a: navegador — o que aconteceu (16:49)

- Confirmado com `registro/navegador.mjs` no Chrome 158: `POST /inscrever` → 403
  "Origem não permitida". Com 16 de 16 testes verdes, o sistema não servia para ninguém.
- Defeito meu, causado por duas proteções que escrevi e que se anulavam. Se eu tivesse
  entregue ao fim da etapa 2, teria dito "pronto, 16 testes passando".
- Ainda sem correção neste commit.

### Etapa 3 — o que aconteceu

- Correção de 3a: `Referrer-Policy: same-origin`. No Chrome, a inscrição passou a chegar
  em `/minha`. Teste de regressão acrescentado.
- Mutação: planejei 10, escrevi 16; 11 percebidas e 5 escaparam
  (`registro/mutacao-resultado.txt`). A previsão (1 ou 2 de 10) errou para menos.
- Das 5: a nº 2 é equivalente (a lista já vem ordenada por início); a nº 5 (`BEGIN`)
  depende de corrida entre threads e o meu teste de corrida não a reproduz com certeza;
  as nº 8, 12 e 16 eram falta de teste, e acrescentei um para cada.
- Correção sobre este diário: os horários nos títulos das etapas 1, 2 e 3a foram
  arredondados por mim, não copiados do relógio; o de 3a (16:49) está adiantado. Valem
  as datas dos commits.
- Cortado: cancelar inscrição, editar atividade, presença por QR code, reabrir o evento,
  envio de e-mail, hospedagem. Motivo: o produto não entra na nota e precisa caber na
  cabeça de uma pessoa só.

## Etapa 4: material do experimento — o que aconteceu

- A previsão desta etapa estava num comando que o shell recusou (o mesmo erro da etapa
  1). O material foi escrito sem previsão registrada, e não escrevo uma agora.
- As 12 situações foram executadas por `experimento/conferir.py`; rodou de primeira.
- As perguntas e manutenções foram escritas depois do código, pelo mesmo agente.
- O material é para a pessoa; nenhuma resposta dela foi preenchida.

## Etapa 5: rascunho do artigo — previsão

- O que dá para escrever hoje é a metade do agente. A parte sobre quem desenvolve fica
  com lacunas marcadas, porque ainda não aconteceu.

### Etapa 5 — o que aconteceu

- Rascunho em `artigos/artigo-RASCUNHO.pdf`, com as medidas do modelo da SBC refeitas em
  HTML (não é o arquivo oficial do modelo). A primeira versão saiu com o cabeçalho torto;
  corrigi depois de olhar o PDF.
- As referências foram citadas de memória pelo agente; a pessoa precisa conferi-las.

## Etapa 6: avisos do professor — previsão (25/11/2026, 16:58 pelo relógio)

- Avisos repassados pela pessoa: um artigo por grupo com relato individualizado separado;
  27/11/2026 é a primeira entrega, de acompanhamento e apoio; a entrega final é na semana
  seguinte (dia não informado).
- Vou separar o relato do artigo, acrescentar o ajuste à proposta sem tocar na hipótese,
  preparar a página da primeira entrega e refazer a ordem. Espero 5 min.
- Onde acho que vai dar problema: o aviso não diz formato nem tamanho do relato, e quatro
  semanas viraram menos de duas para quem está começando agora.

### Etapa 6 — o que aconteceu

- Relato separado do artigo, ajuste acrescentado à proposta, página da primeira entrega e
  nova ordem no `README.md`. A pergunta e a hipótese não foram alteradas.
- Erro meu: escrevi que o artigo "é" um por grupo; o aviso diz "pode ser". Corrigido antes
  do commit.
- O relato tem só estrutura e perguntas. O formato dele é suposição minha.
- O plano anterior punha a rodada A depois da conversa com o professor; mantive, e por
  isso nada foi medido até 27/11.

## Etapa 7: confirmações (25/11/2026, 17:03 pelo relógio)

- A pessoa informou: individual confirmado; apresentação em 04/12/2026.
- Atualizei proposta (ajuste embaixo), página da primeira entrega, plano e roteiro.
- Mudança pequena, feita sem previsão registrada.
- Não sei se o último commit vale até 4/12 ou até 7/12; ficou como pergunta.

## Etapa 8: repositório remoto (26/11/2026 00:04)

- A pedido da pessoa: instalei o GitHub CLI 2.106.0 (winget); ela fez o login.
- Criado privado em GitHub, com push dos 9 commits. O professor ainda não tem acesso.

## Etapa 9: explicação antes da rodada A (26/11/2026 01:09)

- A pessoa pediu a explicação do projeto. Expliquei o repositório, a ordem do experimento,
  o produto visto por fora, as camadas do código (servidor, serviço, banco, páginas) e a
  construção (formulário quebrado, mutação). Não expliquei o que cada função de
  `servico.py` aceita ou recusa, nem as decisões: é o que a rodada A pergunta.
- A pessoa escolheu proteger o experimento: a explicação completa fica para depois de
  conferir a rodada A.
- Consequência para o artigo: a rodada A não mede leitura a frio; vem depois dessa
  explicação parcial.
- Também antes da rodada A, a pessoa informou: sabe pouco de Python e bastante de SQL e
  HTTP; já usou agentes e costumava ler o código deles; já manteve código de outra pessoa
  e as estimativas de prazo não erraram; espera errar nas regras; quer manter as duas
  manutenções. A hipótese nova é dela e ainda não foi escrita.

## Etapa 10: orientação do professor e skills (26/11/2026)

- A pessoa repassou duas mensagens do professor: usar IA para se apropriar do
  repositório e fazer coisa nova, apresentando as ferramentas que ajudaram; e o voicebox
  como exemplo de skills e metodologia de onboarding em código legado.
- Li o voicebox por um subagente de busca na web: `.agents/skills/` com quatro skills de
  tarefa (`add-tts-engine`, `draft-release-notes`, `release-bump`, `triage-prs`); abri
  só `add-tts-engine/SKILL.md`. Não achei skill de onboarding nem CLAUDE.md/AGENTS.md,
  mas não li o repositório inteiro.
- A pessoa escolheu: eu rascunho as skills e ela reescreve; fica como proposta para 27/11.
- Escrevi cinco rascunhos em `.agents/skills/` e o ajuste em `proposta.md`. Não rodei
  nenhuma skill. Evitei citar regras de `produto/` nos rascunhos.
- Sem previsão registrada: mudança de texto.
- Ficaram em aberto: voicebox entra ou não (deixei opcional) e o item 5 da hipótese,
  que é da pessoa.

## Etapa 11: pendências com o professor descartadas (27/11/2026)

- A pessoa informou que o que dependia do professor eram as mensagens dele, já
  repassadas, e pediu para descartar o resto. Não houve conversa à parte.
- Marquei o ajuste das skills como adotado em `proposta.md`; preenchi as linhas
  "Combinado com o professor" com isso. As assinaturas "Li e assumo" do ajuste de
  25/11 e do de 26/11 (skills) ficam para a pessoa.
- Na página da primeira entrega, troquei as 8 perguntas por uma nota de descarte; onde
  não houver orientação, vale o enunciado. Plano do README trocado pela sequência das
  skills. Rodada A: hoje, mais tarde, sem IA.

## Etapa 12: replanejamento por prazo (01/12/2026, 23h)

- A pessoa informou um imprevisto: nada feito de 28/11 a 01/12. Nenhum commit dela até
  agora; rodada A, manutenções e rodada B não começaram.
- Decisões dela, por escolha entre opções que eu propus: cortar a manutenção 2;
  reescrever só `ensinar`; usar só `ensinar` e `preparar-mudanca`; rodada A hoje à noite.
- Registrei o ajuste em `proposta.md` (assinatura em branco) e o plano no README. Avisei
  que não posso adiantar rodada A, manutenção 1, rodada B nem o diário dela.

## Etapa 13: rodada da skill `ensinar` e replanejamento de 04/12

- 02/12, 02:10 a 02:41: rodei a skill `ensinar` na versão reescrita pela pessoa.
  Conferência escrita e commitada antes da primeira pergunta. Escolhi perguntas fora da
  rodada A, da rodada B e da manutenção 1. Registro no diário dela, em commit meu, a pedido.
- Erro meu, corrigido antes de perguntar: a primeira versão da conferência da pergunta 2
  imprimiria "inscrito" mesmo se o pedido fosse recusado.
- 04/12, 02:07: nada feito desde 02/12. A pessoa escolheu apresentar o que existe e deixar
  a manutenção 1 para depois da apresentação (até 07/12). Ajuste em `proposta.md`, sem
  assinatura.
