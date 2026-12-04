# Meu diário

Só eu escrevo aqui. Um commit por anotação; previsão sempre antes da etapa.

## Antes de tudo

- Data e hora: 01h29, 02/12/2026
- Assumo a pergunta e a hipótese da proposta? O que mudei e por quê: Assumo a pergunta e a hipótese revista em 26/11/2026, assim como o ajuste de 27/11/2026. Em 01/12/2026, decidi cortar a segunda manutenção e reduzir a quantidade de skills utilizadas.
- Teto de gasto: o valor de uma mensalidade da assinatura Claude Pro, sem nenhum gasto além dela (sem API paga e sem uso extra). Definido em 26/11/2026 (registrado pelo agente a meu pedido).
- Gasto até aqui (`R$ 110,00`), inclusive a sessão do agente de 25/11:

## Rodada A

Tempo de leitura: 30 minutos · Como li (ordem dos arquivos):

| # | Minha resposta | Confiança (0–100) | Acertei? | Se errei, por quê: Python, SQL/HTTP ou regra |
|---|---|---|---|---|
| 1 | Redirecionamento para /minha?c=...; é necessário guardar o endereço pessoal. | 75 | Sim | |
| 2 | Ana fica ausente; Beto permanece presente. | 75 | Sim | |
| 3 | Certificado recusado porque o evento ainda não foi encerrado. | 75 | Sim | |
| 4 | Ana não recebe certificado; Beto recebe 1 hora. | 75 | Sim | |
| 5 | Segunda inscrição recusada por e-mail já cadastrado. | 75 | Sim | |
| 6 | Beto não consegue nenhuma das duas inscrições, pois a operação é integral. | 75 | Sim | |

Depois de conferir: o que me surpreendeu?
Eu ter compreendido essa parte do projeto sem as regras terem sido explicadas.
## Rodada da skill `ensinar` (02/12/2026)

Registrado pelo agente, a meu pedido, com as minhas respostas copiadas do chat. Skill na
versão reescrita por mim (commit `c9c953d`); conferência escrita antes das perguntas
(`registro/ensinar-conferir.py`, commit `06b2b5b`). Sem mirar na manutenção 1, que eu
ainda não abri. Respondi sem executar, podendo consultar o código.

Início 02:10 · fim 02:41 · total 31 min (limite de 30; a última justificativa chegou às
02:41). Perguntas feitas: 3 de 5; a 4 e a 5 ficaram de fora pelo limite de tempo.

| # | Pergunta | Resposta | Confiança | Justificativa da confiança | Acertou? | Explicação de por que acertou | Trecho | Tempo | O que aprendi que não sabia |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Nome digitado "  Ana   Maria  ": como fica gravado? | "Ana Maria", sem espaços extras | 80 | `" ".join(nome.split())` remove os espaços das extremidades | Sim | Primeiro explicou só as pontas; a pedido, completou: split quebra por qualquer sequência de espaços e join junta com um espaço só | `servico.py:78` | 02:10 a 02:27 | Nada, já sabia |
| 2 | At1 com 1 vaga; Beto manda `[At1, At1]`: fica inscrito? quantas? | Inscrito, em 1 | 95 | "Processamento sequencial: a primeira At1 ocupa a vaga" | Sim (resposta); justificativa errada | Citou `list(dict.fromkeys(...))`, linha que não existe; depois disse que chutou a linha. O mecanismo real é `ids = set(ids)` | `servico.py:84` | 02:27 a 02:38 | `ids = set(ids)` |
| 3 | Vagas digitadas como "2.5": o que acontece? | Atividade não é criada; vagas tratadas como inteiro | 78 | "Coerente com a validação de vagas como inteiro" | Sim | `int("2.5")` lança ValueError ("algo como vagas = int(vagas)"), sem citar a linha exata | `servico.py:46-48` | 02:38 a 02:41 | Nada |

**Encerramento (agente, pela seção "Encerramento" da skill):**
- Confiança e acerto: 3 de 3 respostas certas, com confiança entre 78 e 95. A mais alta
  (95) foi justamente a de justificativa errada.
- Compreensão nas justificativas: 1 completa depois de um pedido (a 1), 1 errada com
  linha inventada (a 2), 1 com o mecanismo certo e a linha aproximada (a 3).
- Python que ainda dificulta: `set` (o que faz e que não guarda ordem) e onde as
  conversões e validações ficam em `criar_atividade`.
- Regras pouco claras: nenhuma apareceu nestas 3 perguntas; todas eram de Python.
- Para a manutenção 1: não registrado (a rodada não mirou nela).

## Manutenção 1

Previsão antes de ler o pedido: ___ · Previsão depois de ler: ___ · Tempo real: ___

Tempo real dividido: travado em Python ___ · travado em regra ou SQL ___ · no resto ___

- Arquivos que achei que mexeria / que mexi:
- Onde travei:
- O que precisei aprender:

## Manutenção 2

Previsão antes de ler: ___ · Depois de ler: ___ · Tempo real: ___

- Aceito / recusado / refeito:
- Trechos que não consegui explicar:

## Rodada B

| # | Minha resposta | Confiança (0–100) | Acertei? | Se errei, por quê: Python, SQL/HTTP ou regra |
|---|---|---|---|---|
| 1 | Sem senha deve redirecionar/negar. | 50 | Parcial | Regra 12 |
| 2 | Funciona. | 95 | Sim | |
| 3 | Não muda. | 95 | Sim | |
| 4 | Sim, recebe certificado de 4 horas. | 95 | Sim | |
| 5 | Deve dar erro de conflito. | 95 | Sim | |
| 6 | O sistema não permite registrar presença de quem não se inscreveu. | 95 | Sim | |

## Checkpoints e perguntas da turma
