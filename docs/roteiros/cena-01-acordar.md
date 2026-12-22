# Cena 1: O acordar

Primeira cena a produzir. Define o padrão de qualidade das outras. **Aprovado pelo usuário**, com a mão de água e o pulso do mar.

- **Duração:** 85 s: 75 s gravados como filme (Movie Render Queue) e 10 s já jogáveis, sem corte visível entre os dois.
- **Lugar:** fundo do fiorde, entre barcos afundados. Referência: `docs/referencias/prologo-cenario.png`.
- **Personagem:** `docs/referencias/halvard.png`, com Trapos, corpo pálido e magro, mão direita feita só de água escura e runas.
- **Som:** só legendas nas falas até haver vozes. Os sons do mar e do corpo já entram.
- **Regra do nome:** nada na tela, na legenda ou no nome do arquivo final diz "Halvard".

## Planos

| # | Tempo | Imagem | Câmera | Som e legenda |
|---|---|---|---|---|
| 1 | 0–7 s | Tela preta | Parada | Água funda. O coração bate **uma única vez**. *"Você ainda está quente. Que desperdício."* |
| 2 | 7–19 s | As pálpebras abrem um pouco e fecham, duas vezes; na terceira, abrem. Luz azul embaçada, raios de luz, a sombra de um barco. As bordas pulsam | **Pelos olhos dele**, caído | Tudo abafado, zumbido no ouvido, que some quando a imagem ganha foco |
| 3 | 19–26 s | O rosto de perto, cabelo flutuando | Sai dos olhos dele e se afasta, **sem corte**. Lente longa, fundo desfocado | Silêncio |
| 4 | 26–32 s | Ele puxa o ar, em pânico. **Não sai nenhuma bolha.** Ele percebe e para | Na mão, tremendo; acalma junto com ele | O coração não bate de novo |
| 5 | 32–41 s | Ergue a mão direita: água escura em forma de mão. Os dedos se desfazem e voltam. **As runas piscam no ritmo do pulso** | Foco passa do rosto para a mão | Som baixo de vidro e corrente |
| 6 | 41–47 s | Tenta dizer o próprio nome. A boca se move, nada sai. Ele não sabe | Muito perto dos olhos | Nenhum som, nem do mar |
| 7 | 47–61 s | Oito luzes fracas ao longe se apagam, uma por uma | Gira devagar em volta dele | *"Oito me roubaram. Oito têm pedaços de você."* / *"Vá buscar, e eu costuro você de volta."* |
| 8 | 61–75 s | Apoia a mão boa na areia, o joelho falha, quase cai. Segura-se no casco quebrado de uma nau com runas entalhadas. Não olha para elas; a câmera sim | Perto do ombro. A imagem balança, **dobra** e escurece nas bordas a cada pulso | O pulso do mar, grave. A madeira range, quase como um aviso |
| 9 | 75–85 s | Primeiros passos, tortos. A tela pulsa cada vez mais fraco até ficar limpa | Já é a câmera do jogo; as faixas de cinema se abrem | **O jogador controla.** A música entra quando a imagem limpa |

## O pulso
- **Quem pulsa é o mar, não ele.** O coração bate uma vez e para. O pulso da tela, o som grave e as runas da mão têm o mesmo ritmo: cerca de 40 por minuto, lento. Ninguém explica.
- **Na tela:** bordas escurecem e clareiam, leve desfoque e leve imagem dobrada. Subida e descida suaves, sem clarão nem piscada forte.
- **Aparece** nos planos 2, 8 e 9. Nos outros, só as runas pulsam.
- **Opção no menu:** "Pulso da tela" (normal, fraco, desligado). Como o filme é gravado, o efeito entra por cima do vídeo, na hora, e não dentro dele; assim a opção vale também para a cena.

## O que a cena planta
- **Sem bolhas e sem coração:** ele não vive como antes. Ninguém explica.
- **O pulso do mar** está na mão dele: a voz já faz parte do corpo.
- **A nau do plano 8** é a dele, e as runas são as que ele entalhou. Só faz sentido mais tarde.
- **A voz diz "me roubaram"**, com carinho. O jogador deve acreditar nela.

## Produção na Unreal
1. **Rascunho primeiro:** os 9 planos no Sequencer com bonecos simples, câmera e tempo certos. O usuário assiste e aprova antes de qualquer acabamento.
2. **Rosto:** MetaHuman próximo da referência. Os planos 3, 4 e 6 (fora do ponto de vista dele) decidem se a cena funciona; caprichar neles antes do resto.
3. **Água:** névoa volumétrica, raios de luz e partículas. Cabelo e trapos flutuam com movimento lento.
4. **Mão:** malha própria com material de água e runas emissivas; Niagara para os dedos que se desfazem.
5. **PC do usuário (8 GB de vídeo):** renderizar um plano por vez, com o editor sem outros mapas abertos. Se faltar memória, baixar primeiro as texturas do cenário distante, nunca as do rosto.
6. **Emenda:** último quadro do vídeo igual ao primeiro do jogo em câmera, pose, luz e água. O mapa carrega durante o vídeo.
7. **Opções:** pausar, pular e rever; legendas legíveis sobre fundo claro e escuro.

## Pronto quando
- [ ] O usuário assistiu ao rascunho e aprovou o ritmo.
- [ ] O rosto parece vivo nos planos 3, 4 e 6, sem olhar parado.
- [ ] Tela, som e runas pulsam juntos, e o efeito não incomoda em nenhuma das opções.
- [ ] Não há bolha saindo da boca em nenhum plano.
- [ ] A passagem para o jogo não mostra salto de câmera, luz ou pose.
- [ ] Pular a cena leva ao mesmo ponto do jogo.
