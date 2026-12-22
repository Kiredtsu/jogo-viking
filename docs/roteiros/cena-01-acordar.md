# Cena 1: O acordar

Primeira cena a produzir. Define o padrão de qualidade das outras. **Proposta, aguardando aprovação do usuário.**

- **Duração:** 72 s, gravada como filme (Movie Render Queue) e emendada no jogo sem corte visível.
- **Lugar:** fundo do fiorde, entre barcos afundados. Referência: `docs/referencias/prologo-cenario.png`.
- **Personagem:** `docs/referencias/halvard.png`, com Trapos, corpo pálido e magro, mão direita feita só de água escura e runas.
- **Som:** só legendas nas falas até haver vozes. Os sons do mar e do corpo já entram.
- **Regra do nome:** nada na tela, na legenda ou no nome do arquivo final diz "Halvard".

## Planos

| # | Tempo | Imagem | Câmera | Som e legenda |
|---|---|---|---|---|
| 1 | 0–7 s | Tela preta | Parada | Água funda. Um coração bate uma vez. *"Você ainda está quente. Que desperdício."* |
| 2 | 7–16 s | Raios de luz descem pela água azul. Barcos afundados. Um homem deitado na areia, pequeno no quadro | Desce devagar, bem aberta | Madeira range ao longe |
| 3 | 16–22 s | Rosto de perto, cabelo flutuando. Os olhos abrem | Lente longa, fundo desfocado | Silêncio total no instante em que os olhos abrem |
| 4 | 22–28 s | Ele puxa o ar, em pânico. **Não sai nenhuma bolha.** Ele percebe e para | Na mão, tremendo; acalma junto com ele | O coração não bate de novo |
| 5 | 28–37 s | Ergue a mão direita: água escura em forma de mão, com runas acesas. Os dedos se desfazem e voltam | Foco passa do rosto para a mão | Som baixo de vidro e corrente |
| 6 | 37–44 s | Tenta dizer o próprio nome. A boca se move, nada sai. O olhar muda: ele não sabe | Muito perto dos olhos | Nenhum som, nem do mar |
| 7 | 44–58 s | Oito luzes fracas ao longe, no escuro. Apagam uma por uma enquanto a voz fala | Gira devagar em volta dele | *"Oito me roubaram. Oito têm pedaços de você."* / *"Vá buscar, e eu costuro você de volta."* |
| 8 | 58–66 s | Ele se levanta com esforço. Atrás, o casco quebrado de uma nau com runas entalhadas. Ele não olha; a câmera sim | Fica no casco um segundo a mais que ele | A madeira range, quase como um aviso |
| 9 | 66–72 s | Ele dá o primeiro passo | Assenta atrás do ombro, na posição da câmera do jogo; as faixas de cinema se abrem | A música começa, baixa. **O jogador já controla** |

## O que a cena planta
- **Sem bolhas:** ele não respira. Ninguém explica.
- **A nau do plano 8** é a dele, e as runas são as que ele entalhou. Só faz sentido mais tarde.
- **A voz diz "me roubaram"**, com carinho. O jogador deve acreditar nela.

## Produção na Unreal
1. **Rascunho primeiro:** os 9 planos no Sequencer com bonecos simples, câmera e tempo certos. O usuário assiste e aprova antes de qualquer acabamento.
2. **Rosto:** MetaHuman próximo da referência. Os planos 3, 4 e 6 decidem se a cena funciona; caprichar neles antes do resto.
3. **Água:** névoa volumétrica, raios de luz e partículas. Cabelo e trapos flutuam com movimento lento.
4. **Mão:** malha própria com material de água e runas emissivas; Niagara para os dedos que se desfazem.
5. **PC do usuário (8 GB de vídeo):** renderizar um plano por vez, com o editor sem outros mapas abertos. Se faltar memória, baixar primeiro as texturas do cenário distante, nunca as do rosto.
6. **Emenda:** último quadro do vídeo igual ao primeiro do jogo em câmera, pose, luz e água. O mapa carrega durante o vídeo.
7. **Opções:** pausar, pular e rever; legendas legíveis sobre fundo claro e escuro.

## Pronto quando
- [ ] O usuário assistiu ao rascunho e aprovou o ritmo.
- [ ] O rosto parece vivo nos planos 3, 4 e 6, sem olhar parado.
- [ ] Não há bolha saindo da boca em nenhum plano.
- [ ] A passagem para o jogo não mostra salto de câmera, luz ou pose.
- [ ] Pular a cena leva ao mesmo ponto do jogo.
