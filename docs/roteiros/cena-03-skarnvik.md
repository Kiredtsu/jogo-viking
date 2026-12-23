# Cena 3: A chegada em Skarnvik

**Aprovado pelo usuário na versão anterior; ajustado ao mundo real, a confirmar.** Vem depois da trilha com Kári.

- **Duração:** filme de 45 s no morro, 3 a 5 minutos andando pela feira, filme de 40 s no cais.
- **Lugar:** morro florido, vila, fiorde e montanhas. Referência: `docs/referencias/prologo-cenario.png`.
- **Ensina:** andar sem luta, conversar, comer, bússola e minimapa. Termina na missão 1, *Sal na garganta*.
- **Sensação:** é o primeiro lugar quente do jogo. O jogador deve querer morar ali.
- **Regra do nome:** a vila o chama de "Afogado". Ninguém diz "Halvard".
- **Kári** não entra na vila: fica no morro, escondido, e diz que "não gosta de feira". O corvo vai junto.

## Parte A: o morro (filme, 45 s)

| # | Tempo | Imagem | Som e legenda |
|---|---|---|---|
| 1 | 0–10 s | Pés descalços e feridos saem da lama escura e pisam em flores | A chuva para. Um pássaro canta |
| 2 | 10–22 s | A câmera sobe pelas costas dele e a vila inteira aparece: fumaça, telhados de grama, velas coloridas, montanhas com neve | A música do jogo toca inteira pela primeira vez |
| 3 | 22–32 s | O rosto dele. Alguma coisa ali é conhecida, e ele não sabe o quê | A música fica só em uma voz, baixinho |
| 4 | 32–45 s | Kári chega mancando, e o corvo pousa no ombro do herói. Os três olham a vila | **Kári:** *"Skarnvik. Pão quente, peixe bom e gente curiosa. Não assuste ninguém."* / **Ele:** *"Eu pareço assustador?"* / **Kári:** *"Você parece algo que o mar devolveu."* **O jogador controla** |

## Parte B: a feira (jogável)
O jogador anda livre. A arma fica guardada e as pessoas reagem ao jeito dele: magro, pálido, molhado, em trapos.

1. **A entrada.** Moradores em roupa viking selvagem de dia de festa: peles, tranças, pintura no rosto, conchas e joias. A conversa diminui quando ele passa e depois volta.
2. **As crianças** correm em volta dele. Uma pergunta: *"Você é um draugr?"* Escolha de resposta: séria, engraçada ou silêncio. Todas acabam bem.
3. **O pão.** A padeira olha para ele, não pergunta nada e entrega um pão quente. *"Come. Depois você me conta quem é."* Comer mostra a primeira cura do jogo. O corvo rouba metade.
4. **A viúva** para no meio da feira ao ver o rosto dele. Deixa cair as maçãs, balança a cabeça e vai embora. Ele pode ajudar a juntar. Nada é explicado.
5. **Livre:** queda de braço, músicos, tatuadora, ferreiro batendo no ritmo da música, cachorros, galinhas. Tudo opcional, nada marcado como obrigação.

A bússola e o minimapa aparecem na entrada da vila, um de cada vez.

## Parte C: o menino no cais (filme, 40 s)

| # | Tempo | Imagem | Som e legenda |
|---|---|---|---|
| 1 | 0–12 s | Longe da música, um menino sentado sozinho em uma caixa, as pernas cobertas por uma pele de foca. Ele entalha um barquinho | A feira fica distante |
| 2 | 12–24 s | O menino olha para ele sem medo nenhum | **Menino:** *"Você veio do mar."* / **Ele:** *"Acho que sim."* / **Menino:** *"Eu queria ir para lá. Mas minhas pernas não querem."* |
| 3 | 24–34 s | O menino vê a mão dele tremer e aponta uma montanha escura atrás da vila | **Menino:** *"Minha avó diz que lá mora um gigante que construía qualquer coisa. Será que ele constrói pernas?"* O corvo olha para a montanha |
| 4 | 34–40 s | O menino entrega o barquinho. No casco, runas que ele copiou de um barco velho | Título na tela: **Sal na garganta**. **O jogador controla** |

## O que a cena planta
- **O rosto conhecido:** esta é a vila dele, e ninguém tem certeza.
- **A viúva** era casada com alguém da tripulação. Só se descobre depois.
- **As runas do barquinho** foram copiadas de um casco que ele mesmo entalhou.
- **O menino** é quem ganha com o colosso 1. O jogador precisa gostar dele antes de saber disso.

## Produção na Unreal
1. Montar primeiro a vista do morro. Se ela não emocionar parada, a cena não funciona.
2. Moradores: 6 principais e 25 com rotina, em roupas de peças trocáveis para variar sem criar 31 roupas inteiras.
3. **PC do usuário (8 GB de vídeo):** gente longe em versão simples; no máximo cerca de 12 moradores com rosto detalhado ao mesmo tempo.
4. Carregar a vila durante a trilha da cena 2, sem tela de carregamento.
5. Rascunho dos dois filmes com bonecos simples; o usuário aprova o ritmo antes do acabamento.

## Pronto quando
- [ ] O usuário aprovou a vista do morro e o ritmo dos filmes.
- [ ] Dá para atravessar a feira em 1 minuto ou ficar 10, e as duas formas funcionam.
- [ ] Ninguém na vila repete a mesma frase em 5 minutos.
- [ ] Kári não aparece na vila.
- [ ] 60 fps no PC do usuário em 1080p no meio da feira; se não, registrar o número real e corrigir.
- [ ] Pular cada filme leva ao mesmo ponto do jogo.
