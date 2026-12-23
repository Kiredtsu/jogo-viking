# Cena 1: O acordar

Primeira cena a produzir. Define o padrão de qualidade das outras. **Versão real, aguardando aprovação do usuário.** A versão de fantasia aprovada está em `docs/arquivo/versao-fantasia/roteiros/`.

- **Duração:** 85 s: 75 s gravados como filme (Movie Render Queue) e 10 s já jogáveis, sem corte visível entre os dois.
- **Lugar:** dentro do mar, à noite, na tempestade, ao lado de um navio de escravos que afunda.
- **Personagem:** `docs/referencias/halvard.png`, com Trapos, pálido e magro. Mão direita inteira, com marcas de corda e dormente (ignorar a mão de água da imagem).
- **Som:** só legendas nas falas até haver vozes.
- **Regra do nome:** nada na tela, na legenda ou no nome do arquivo final diz "Halvard".

## Planos

| # | Tempo | Imagem | Câmera | Som e legenda |
|---|---|---|---|---|
| 1 | 0–7 s | Tela preta | Parada | Água funda. O coração bate, lento. *"Você ainda está quente. Que desperdício."* |
| 2 | 7–19 s | As pálpebras abrem um pouco e fecham, duas vezes; na terceira, abrem. Azul escuro, um clarão de relâmpago lá em cima, a sombra do navio. As bordas pulsam | **Pelos olhos dele**, afundando | Abafado, zumbido no ouvido. O coração acelera |
| 3 | 19–26 s | O rosto de perto, cabelo flutuando, uma linha de bolhas saindo do nariz | Sai dos olhos dele e se afasta, **sem corte** | Só o coração |
| 4 | 26–34 s | Ele percebe que está se afogando. Pânico. As últimas bolhas grandes escapam | Perto, tremendo junto | Bolhas, grito abafado |
| 5 | 34–43 s | Uma corda no pulso o puxa para baixo, presa a um banco de remo. A mão direita não obedece; ele usa a esquerda e os dentes | Do rosto para a mão | A corda range |
| 6 | 43–52 s | A corda solta. Um rapaz do mesmo banco afunda ali perto, com um ponto em cruz bordado na manga. Ele estica a mão. Não alcança | Lenta, por trás dele | O som quase some |
| 7 | 52–64 s | Ele nada para cima. Pela água, vê **oito fogos** borrados no alto da costa | De baixo para cima | *"Oito tiraram tudo de você."* |
| 8 | 64–75 s | Os fogos se apagam, um por um. A tela escurece e **dobra** a cada batida | Perto do ombro | Coração forte e cada vez mais lento |
| 9 | 75–85 s | Últimas braçadas até a superfície | Já é a câmera do jogo; as faixas de cinema se abrem | **O jogador controla.** O ar entra, e a tempestade explode em som |

## O pulso
- **É o coração dele**, como a visão de uma pessoa desacordada (ideia original do usuário). Acelera no pânico e enfraquece com a falta de ar.
- **Na tela:** bordas escurecem e clareiam, leve desfoque e leve imagem dobrada. Sem clarão nem piscada forte.
- **Aparece** nos planos 2, 8 e 9. Some na primeira respiração; depois disso, a visão do jogador é sempre normal.
- **Opção no menu:** "Pulso da tela" (normal, fraco, desligado). O efeito entra por cima do vídeo, na hora.

## O que a cena planta
- **A voz:** pode ser a mente dele sem ar. Ninguém explica.
- **Os oito fogos** são reais: são as fogueiras falsas. Só faz sentido na metade do jogo.
- **O banco de remo e a corda:** ele era escravo. Ainda não sabe.
- **O ponto em cruz** na manga é de Tomé, irmão de Nandinho. Ele sobrevive; só se descobre na ilha do capítulo 8. Nenhum texto do jogo chama atenção para o bordado.

## Produção na Unreal
1. **Rascunho primeiro:** os 9 planos no Sequencer com bonecos simples. O usuário aprova antes de qualquer acabamento.
2. **Rosto:** MetaHuman próximo da referência. Os planos 3 e 4 decidem se a cena funciona.
3. **Água:** névoa volumétrica, partículas, bolhas que obedecem à respiração. Cabelo e trapos com movimento lento.
4. **Outros remadores:** só silhuetas, sem rosto e sem detalhe cruel. O bordado na manga do rapaz precisa ser visível por cerca de 1 s.
5. **PC do usuário (8 GB de vídeo):** renderizar um plano por vez, sem outros mapas abertos. Se faltar memória, baixar primeiro as texturas distantes, nunca as do rosto.
6. **Emenda:** último quadro do vídeo igual ao primeiro do jogo em câmera, pose, luz e água.
7. **Opções:** pausar, pular e rever; legendas legíveis sobre fundo claro e escuro.

## Pronto quando
- [ ] O usuário assistiu ao rascunho e aprovou o ritmo.
- [ ] O rosto parece vivo nos planos 3 e 4.
- [ ] Tela e som pulsam juntos, e o efeito não incomoda em nenhuma das opções.
- [ ] Nada na cena é impossível no mundo real.
- [ ] A passagem para o jogo não mostra salto de câmera, luz ou pose.
- [ ] O jogador não consegue se afogar nos 10 s finais.
- [ ] Pular a cena leva ao mesmo ponto do jogo.
