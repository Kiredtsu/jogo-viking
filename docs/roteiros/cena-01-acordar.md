# Cena 1: O remo

Primeira cena a produzir. Define o padrão de qualidade das outras. **Escrita a partir da história do usuário; aguardando aprovação.** Versões antigas em `docs/arquivo/`.

- **Duração:** filme de 90 s, remo jogável de 2 a 3 minutos.
- **Lugar:** barco viking aberto do clã de Hakon, mar cinza, manhã fria.
- **Personagem:** `docs/referencias/halvard.png`, com Trapos (ignorar a mão de água). No começo ainda forte, com sangue seco na cabeça e faixa na costela; no fim, magro.
- **Som:** só legendas até haver vozes.
- **Regra do nome:** ninguém diz "Halvard". Ele não sabe quem é nem como foi parar ali.

## Parte A: acordar (filme, 90 s)

| # | Tempo | Imagem | Câmera | Som e legenda |
|---|---|---|---|---|
| 1 | 0–6 s | Tela preta | Parada | Madeira rangendo, água batendo. O coração, lento |
| 2 | 6–20 s | As pálpebras abrem e fecham, duas vezes; na terceira, abrem. Céu branco, uma vela escura. As bordas da tela pulsam | **Pelos olhos dele**, deitado no fundo do barco | Abafado, zumbido no ouvido |
| 3 | 20–28 s | O rosto dele: sangue seco no cabelo, olhar perdido | Sai dos olhos dele e se afasta, **sem corte** | O som do mar volta |
| 4 | 28–38 s | Tenta levantar. Uma corrente no tornozelo o segura. Leva a mão ao pescoço, onde há uma marca de cordão, e não sabe o que procura | Do pé para a mão, da mão para o pescoço | Corrente |
| 5 | 38–50 s | Em volta, homens remando, sem olhar para ele. Um corvo pousado no mastro olha só para ele | Gira devagar | Remos no mesmo ritmo |
| 6 | 50–64 s | Um homem baixo e barrigudo, no banco ao lado, empurra meio pão duro com o pé | Baixa, íntima | **Kári:** *"Come antes que o corvo coma. Ele já está de olho."* / **Ele:** *"Onde eu estou?"* / **Kári:** *"No pior barco do mundo. Eu sou o Kári. E você?"* |
| 7 | 64–72 s | Ele abre a boca. Nada vem | Muito perto dos olhos | Silêncio. **Kári:** *"...Tudo bem. A gente arruma um nome."* |
| 8 | 72–90 s | As mãos dele pegam o remo. **Sem corte, os anos passam:** neve, sol e chuva caem sobre as mesmas mãos; os dedos afinam, o cabelo e a barba crescem, Kári ri, dorme, tosse. O corvo some do mastro e volta, some e volta | Parada nas mãos, sobe devagar até o rosto, agora magro | Um instrumento só toca o tema. Título do jogo |

## Parte B: remar (jogável)
1. **Remar no ritmo** com Kári. Ensina olhar em volta e conversar. Errar não castiga; Kári faz piada.
2. **O corvo volta** com um prego de barco no bico e o deixa no colo dele. **Kári:** *"Seu amigo trouxe um presente."* / **Ele:** *"Ele não é meu."* / **Kári:** *"Conta isso para ele."*
3. **O capataz** manda remar mais forte: vem tempestade. Uma tábua do casco começa a abrir. Sem pensar, ele sabe qual vai ceder primeiro. **Kári:** *"Como você sabe disso?"* / **Ele:** *"Não sei."*
4. A tábua cede. Segue a cena 2.

## O pulso
- É o coração dele, como a visão de uma pessoa desacordada (ideia do usuário), depois da pancada.
- Bordas escurecem e clareiam, leve desfoque e imagem dobrada, só no plano 2. Sem piscada forte. Depois, a visão é sempre normal.
- Opção no menu: "Pulso da tela" (normal, fraco, desligado), aplicada por cima do vídeo.

## O que a cena planta
- **A marca no pescoço:** o colar arrancado.
- **A faixa na costela:** o ataque à vila. Vira a cicatriz.
- **O corvo que só olha para ele** e o prego que traz.
- **As mãos sabem de barcos.**

## Produção na Unreal
1. **Rascunho primeiro,** com bonecos simples; o usuário aprova o ritmo antes do acabamento.
2. **Rosto:** MetaHuman próximo da referência. Os planos 3, 7 e 8 decidem se a cena funciona.
3. **Plano 8:** câmera travada; gravar várias versões do corpo, do clima e da luz e misturar uma na outra.
4. **Crueldade:** mostrar cansaço e corrente, sem tortura em cena.
5. **PC do usuário (8 GB de vídeo):** renderizar um plano por vez. Se faltar memória, baixar primeiro as texturas distantes, nunca as do rosto.
6. Último quadro do vídeo igual ao primeiro do jogo. Pausar, pular e rever; legendas legíveis.

## Pronto quando
- [ ] O usuário aprovou o ritmo no rascunho.
- [ ] Quem assiste entende, sem texto, que passaram anos.
- [ ] Dá vontade de ser amigo do Kári.
- [ ] A passagem para o jogo não mostra salto.
- [ ] Pular a cena leva ao mesmo ponto do jogo.
