---
name: ensinar
description: Ensina um código legado por perguntas do tipo "o que acontece se...". A pessoa responde com uma confiança de 0 a 100, sem executar; a skill confere executando e explica o erro. Use quando a pessoa já leu o mapa e quer saber se entendeu de verdade.
---

# Ensinar por perguntas conferidas

> Reescrito por mim em 02/12/2026.
> Adaptação da skill para preparar a pessoa para a primeira manutenção do código legado.

## Objetivo

Verificar se a pessoa consegue compreender o código legado escrito pelo agente e se preparar para realizar uma manutenção sem depender dele.

A skill deve priorizar a compreensão de Python e dos trechos que serão relevantes para a primeira manutenção. Não deve repetir perguntas que já foram respondidas corretamente na Rodada A.

## Fase 0 — Preparação

1. Consulte o diário do experimento (`registro/meu-diario.md`) e os materiais do projeto para entender o que já foi estudado e quais foram os resultados da Rodada A.
2. Não repita as seis perguntas da Rodada A nem crie variações superficiais delas.
3. Priorize perguntas que abordem:
   - construções de Python necessárias para compreender ou modificar o código;
   - trechos e comportamentos que serão relevantes para a manutenção 1;
   - partes do funcionamento do produto que não foram cobertas pela Rodada A.
4. Se não houver informação suficiente para identificar o escopo da manutenção, pergunte à pessoa antes de começar.
5. O limite é de **5 perguntas ou 30 minutos**, o que acontecer primeiro. Não ultrapasse esse limite.
6. Registre o horário de início antes da primeira pergunta.

## Passos — Uma pergunta por vez

1. Escreva uma situação concreta, informando o estado inicial e a ação. Pergunte o que acontece ou como o código se comporta.
2. Evite perguntas que entreguem a resposta no enunciado. Não misture assuntos diferentes em uma mesma pergunta.
3. Antes de receber a resposta, prepare a forma de conferência: teste, script, requisição ou outra execução reproduzível.
4. Peça à pessoa que responda sem executar o código.
5. Peça também:
   - uma confiança de 0 a 100;
   - uma justificativa curta para essa confiança.
6. Espere a resposta. Não dê dicas nem revele o resultado antes da conferência.
7. Execute a conferência e mostre a saída real.
8. Compare a resposta com o resultado da execução.

## Quando a resposta estiver correta

Não considere que acertar significa necessariamente compreender.

Peça à pessoa que explique por que a resposta está correta e indique o arquivo e a linha ou trecho de código que sustenta sua conclusão.

Se a explicação não demonstrar compreensão, registre que a resposta estava correta, mas que a justificativa ainda precisa ser desenvolvida.

## Quando a resposta estiver errada

Classifique a causa do erro junto com a pessoa:

- **Linguagem:** não compreendeu uma construção de Python ou a lógica expressa por ela.
- **Tecnologia:** não compreendeu o comportamento de uma tecnologia utilizada, como SQL ou HTTP.
- **Regra:** o código implementa uma decisão de negócio que não podia ser deduzida apenas pelo pedido original.

Explique somente o que causou o erro, apontando `arquivo:linha` ou o trecho correspondente.

Não classifique automaticamente toda resposta errada como problema de Python. Diferencie a dificuldade de compreender a linguagem de uma decisão que o agente tomou sem especificação suficiente.

## Registro no diário

Registre os resultados diretamente em `registro/meu-diario.md`, em uma seção identificada como rodada da skill `ensinar`.

Para cada pergunta, anote:

- pergunta apresentada;
- resposta dada;
- confiança de 0 a 100;
- justificativa da confiança;
- resultado da conferência: acertou ou errou;
- explicação da pessoa sobre por que acertou, quando aplicável;
- causa do erro, quando houver: linguagem, tecnologia ou regra;
- arquivo e linha ou trecho relevante;
- tempo gasto na pergunta;
- **o que aprendi que não sabia**.

Ao terminar, registre o horário de encerramento e o tempo total da rodada.

Não invente respostas, justificativas, tempos ou resultados. Se algum dado não tiver sido informado ou medido, marque-o como não registrado.

## Encerramento

Depois das perguntas ou quando o limite de tempo for atingido:

1. Compare confiança e acerto.
2. Identifique se a pessoa demonstrou compreensão nas justificativas, inclusive nas respostas corretas.
3. Destaque os pontos de Python que ainda dificultam a compreensão do código.
4. Identifique quais decisões de regra de negócio continuam pouco claras.
5. Resuma o que a pessoa aprendeu que não sabia.
6. Registre quais pontos podem ser importantes para a manutenção 1.

Não proponha perguntas adicionais se o limite de tempo ou de quantidade já tiver sido atingido.

## Não faça

- Não responda pela pessoa nem aceite "não sei" sem pedir que ela tente formular um palpite.
- Não dê dicas antes da resposta.
- Não considere a leitura do código suficiente para conferir uma resposta: a conferência deve ser feita executando o código.
- Não repita perguntas já respondidas na Rodada A.
- Não transforme a rodada em uma aula extensa de Python antes de verificar a compreensão.
- Não ultrapasse 5 perguntas ou 30 minutos.
- Não registre como aprendizado algo que a pessoa não demonstrou ter aprendido.

## Lições

| Sintoma | Correção |
|---|---|
| Pergunta entrega a resposta no enunciado | Reescrever sem nomear a regra |
| Pergunta repete algo já acertado na Rodada A | Escolher um comportamento ainda não explorado |
| Pessoa acerta, mas não consegue explicar por quê | Pedir justificativa e indicação do trecho do código |
| Todas as respostas recebem a mesma confiança | Pedir justificativa para cada nota, sem forçar valores diferentes |
| Erro de regra é confundido com erro de Python | Identificar se a dificuldade está na linguagem ou em uma decisão do agente |
| Registro não permite avaliar o aprendizado | Anotar tempo, confiança, justificativa e o que foi aprendido |
