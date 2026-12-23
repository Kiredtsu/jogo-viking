# O Guerreiro das Runas: design

Status: **história nova contada pelo usuário em 23/12/2026, aprovada para escrever**. Versões antigas em `docs/arquivo/`. "Pedido" marca o que o usuário pediu; "Proposta" marca o que foi preenchido por Claude e pode ser trocado.

## 1. Intenção

Pedido: RPG de ação viking **real, sem fantasia**, em mundo aberto natural e bonito, em Unreal Engine 5, só para PC (teclado/mouse e controle). História longa e de impacto, com mundo vivo e ritmo no espírito de Red Dead Redemption 2; combate com peso inspirado em God of War; movimento inspirado em Crimson Desert; cutscenes de cinema.

**Regras do mundo**
- Tudo é possível no mundo real: sem monstro, criatura, magia, voz misteriosa ou poder.
- **Armas reais e melhorias reais** (pedido). Nenhuma arma especial.
- **A única habilidade especial é a de caça** (pedido): o Sopro Parado.
- **Viagem principalmente por terra** (pedido). Barco só em momentos especiais. Só barcos vikings; sem piratas e sem Kraken.
- Deuses e draugr existem só na fé e nas histórias das pessoas, mostrados com respeito.
- **Sem farol nem castelo de pedra:** fogueiras de sinal, pilhas de pedra, salões de madeira e fortalezas redondas de terra e madeira.

Pedido: Skarnvik e as outras vilas são normais, vivas e movimentadas, e nunca pagam o preço das escolhas do jogador.

**O jogo falha se:** o combate não tiver peso; as lutas forem injustas; o mapa for grande e vazio; as vozes soarem robóticas; o jogador não se importar com a caravana.

**Fora do escopo:** fantasia, celular, toque, multiplayer. Referências servem para ritmo e pose; nada é copiado de outros jogos.

## 2. Abordagens

| Opção | Troca | Decisão |
|---|---|---|
| Navegador (Three.js) | Reaproveita o protótipo; não chega ao realismo pedido | Recusada |
| Godot | Leve; menos recursos prontos de mundo e animação | Recusada |
| **Unreal Engine 5** | Mais realista; exige o PC do usuário para compilar e testar | **Escolhida** |

O protótipo atual fica como referência de cores, golpes e ritmo. O código dele não é reaproveitado.

## 3. História

### O que aconteceu antes (pedido, salvo onde diz proposta)
- **Halvard era construtor de barcos.** Um dia, guerreiros de um clã rival atacaram a vila dele de surpresa.
- Ele ficou para proteger a vila. Perdeu muito sangue, ganhou uma cicatriz e foi levado para a fortaleza do clã.
- O chefe queria um barco. **Halvard recusou** e levou uma pancada na cabeça.
- Acordou preso dentro de um barco viking, como escravo, **sem lembrar de nada nem de como foi parar lá**. Ali conheceu Kári.
- **O corvo sempre esteve com ele.** Some e volta, e ele nunca soube por que o corvo o segue.
- Tinha família. Só aparece em pesadelos quebrados, no meio da história.
- Proposta: a vila dele se chamava **Eikvik** e não existe mais; por isso ninguém em Skarnvik o reconhece. Ficou preso cerca de **dez anos**, o que explica a magreza e a idade do filho.
- Proposta: o chefe é **Hakon Meia-Maré**, do clã das velas negras. Queria o navio mais rápido do norte para atacar no inverno, quando ninguém espera.

### O herói
- Fala pouco, humor seco, gentil com crianças e animais, teimoso. Não é um guerreiro famoso: luta porque precisou aprender.
- **As mãos lembram:** ele não sabe quem é, mas olha para um casco quebrado e sabe consertar.
- **Nome: Halvard** (escolhido pelo usuário). Até recuperá-lo, é chamado de "Afogado". Menus, legendas, gravações e conquistas não mostram "Halvard" antes do capítulo 6.
- O título "Guerreiro das Runas" vem das runas que ele entalhava nos cascos. São escrita e fé, não poder.
- Arco: medo, esperança, família, dúvida, raiva, paz.

### Os seis capítulos (aprovado)

| Capítulo | Lugar e clima | O que acontece | Sente | Missões | Horas |
|---|---|---|---|---|---|
| **1. O remo** | Barco, mar cinza | Acorda preso, anos de remo, Kári, tempestade e fuga | Medo | 3 | 2 |
| **2. A praia** | Skarnvik, primavera | Primeiros amigos, casa, conserta um barco sem saber como sabe | Esperança | 9 | 6 |
| **3. A estrada** | Campos e rios, verão | A caravana nasce; Leif; festas e viagens. A parte mais feliz | Família | 14 | 9 |
| **4. A marca** | Floresta e montanha, outono, neblina | A freira, pesadelos piores, a marca nos barcos velhos | Dúvida | 11 | 7 |
| **5. O chefe** | Fortaleza de madeira, inverno | Descobre quem o prendeu e por quê; perde alguém querido | Raiva | 9 | 6 |
| **6. O nome** | Degelo, sol | Luta final, o colar, o filho, o barco | Paz | 4 | 3 |

Total: cerca de 50 missões principais e 33 horas, dentro das 25 a 50 pedidas.

- **Quem se perde no capítulo 5** (proposta, a confirmar): a freira, que conta o segredo antes de morrer. **Leif, Kári, o corvo e Hríma nunca morrem.**
- **O barco abre e fecha a história:** o chefe quis obrigá-lo a construir um; no fim ele constrói um por vontade própria, para o filho.

### Impacto de cinema (aprovado como direção)
- **Imagem:** cada capítulo tem uma estação e uma cor.
- **Música:** o tema começa com um instrumento só e ganha outro a cada capítulo; toca inteiro só no fim.
- **Uma cavalgada cantada:** só ele, a estrada e uma canção com voz, no fim do capítulo 4.
- **Silêncio** na hora mais forte.
- **O corpo conta a história:** cicatriz, barba, peso, postura e olhar mudam.
- **Escolhas voltam:** quem foi ajudado no capítulo 2 aparece no 5.

### Kári
Pedido: anão, baixo e gordinho, viking, engraçado, voz de cientista maluco, em trapos no início, sequelas de guerra. **Conheceu Halvard preso no barco.** O resto é proposta.
- Uns 45 anos, cerca de 1,40 m, barriga grande, braços fortes. Engraçado no jeito de falar, nunca por causa do corpo. Já estava no barco e divide a comida com ele na primeira noite.
- **Visual viking, nada de pirata:** barba grisalha em duas tranças com argolas, gorro de lã e pele, túnica remendada, calça larga com faixas, machado.
- **Sequelas:** falta a mão esquerda e parte do braço (capa de couro, onde prende um escudo pequeno); tala na perna esquerda, por isso manca; cicatrizes do queixo à orelha e na barriga.
- **Inventor:** faz engenhocas possíveis na época para a caravana: molas de couro, panela que não vira, armadilha, freio de carroça. Algumas falham, e ele ri.
- Luta ao lado em missões da história: machado, escudo e golpes em dupla.
- **O que ele esconde:** no barco, viu quem trouxe Halvard e ouviu o nome de Hakon. Conta só no capítulo 5, com vergonha: teve medo de perder o amigo para a vingança.
- **Roupas:** Trapos (início), Roupa da Vila, Casaco de Penas, Veterano de Guerra, Viajante. Só aparência.
- Esqueleto e animações próprios. `docs/referencias/kari.png` vale só para rosto, corpo e barba; precisa de imagem nova.

### O corvo
Pedido: pet guia comum, melhor amigo. Sempre esteve com ele, some e volta; Halvard não sabe por quê.
- Corvo de verdade: não fala e não entende tudo. Imita sons, como o martelo do ferreiro e a risada de Kári.
- **Guia:** voa até o caminho, pousa e olha para trás. Marca caça e perigo; acha coisas brilhantes; distrai um inimigo, com tempo de recarga.
- **Amigo:** dorme no ombro, traz presentes, rouba comida. O vínculo cresce com carinho e comida. Pode se ferir de leve, mas nunca morre.
- **A verdade:** Halvard o criou desde filhote em Eikvik. Ele viu tudo. No fim, o jogador entende que andou o tempo todo com a única testemunha.
- **Quando some**, às vezes volta com um objeto de Eikvik: um prego de barco, um pedaço de pano. São pistas.
- **Sem nome durante a história** (pedido: em uma missão alguém pergunta, e Halvard não sabe). Menus e legendas dizem só "o corvo".
- **Missão "Sei lá"** (capítulo 2; a cena e a fala são do usuário, o resto é proposta): na feira de Skarnvik, Halvard ajuda uma velha que cria galinhas a achar quem rouba os ovos. No meio da conversa, o corvo pousa no ombro dele, e ele se espanta.
  - **Velha:** *"E quem é esse seu grande amigo?"*
  - **Halvard:** *"Aah, sei lá. Ele sempre vem para cima de mim."*
  - **Velha:** *"Bicho não segue quem não conhece."* Ele ri. O corvo, não.
  - O ladrão de ovos é o próprio corvo. Ele devolve um, no colo da velha.
- **Retorno no capítulo 6** (proposta): na lembrança completa, Halvard, mais novo, chama um filhote de corvo pelo nome. De volta ao presente, ele diz o nome em voz alta, e o corvo, que estava longe, vem na hora. Nome sugerido: **Krák**, a confirmar.

### A família e o suspense
Pedido: o filho é **Leif**, 11 anos, que nunca conheceu o pai e foi abandonado pela mãe; **só a freira sabe de tudo**; suspense muito grande; um colar com a marca da família. O resto é proposta.

**A verdade**
- A mulher de Halvard, **Aldara**, veio de uma terra quente do sul com mercadores. Leif tinha poucos meses no dia do ataque.
- Ela fugiu com o bebê para a terra dela, achando que Halvard tinha morrido. Um dia, deixou o menino na porta de um convento, com o colar e uma roupa feita para quando ele crescesse, e foi embora.
- **Irmã Comba** o criou. Prometeu a Aldara contar a verdade só ao pai, e só se ele mesmo dissesse o próprio nome.
- **O destino da mãe nunca é respondido** (decisão do usuário). Ninguém sabe aonde ela foi parar, nem a freira. O jogo não mostra corpo, túmulo, carta de despedida nem reencontro, e nenhum texto confirma se está viva.
  - Proposta: ficam só rastros que não provam nada. Uma mulher cantando a mesma música ao longe, que já foi embora quando se chega; um viajante que "acha" que viu alguém assim. Nenhum vira missão nem marcador.
  - Proposta: depois do fim, Leif ainda olha para a estrada de vez em quando. Halvard senta ao lado dele, sem prometer nada.
  - O motivo de ela ter deixado o menino só a freira conta. Proposta, a confirmar: salvá-lo dos homens de Hakon.

**O colar**
- Halvard fez dois pingentes de bronze com a **marca da família**: a proa de um barco com um corvo em cima. É a mesma marca que ele entalhava nos barcos. Brasão de família só apareceu depois; marca de artesão é da época.
- O dele foi arrancado por Hakon, que o usa como troféu. Halvard às vezes leva a mão ao pescoço sem saber o que procura.
- O do menino fica escondido debaixo da roupa. A freira mandou nunca mostrar.

**Os pesadelos** (pedido: flashbacks mal fragmentados no meio da história, sem conseguir ver tudo)
- De 10 a 30 segundos, ao dormir, dos capítulos 3 a 5. Podem ser pulados. Som e imagem quebrados; acordado, a visão é sempre normal.

| Pesadelo | O que aparece | O que falta |
|---|---|---|
| 1 | Mãos trabalhando madeira, um bebê rindo | Os rostos |
| 2 | Uma mulher de costas, cantando | O rosto, que ela nunca vira |
| 3 | Fogo, gritos, uma porta fechando | Quem está atrás da porta |
| 4 | Um pingente brilhando no fogo | A marca inteira |
| 5 | O mesmo ataque, diferente da outra vez | Qual é o verdadeiro |

- No capítulo 6, uma única cena completa, sem cortes, mostra tudo.

**A freira**
- Uns 60 anos, pequena, prática, humor seco, coragem enorme. Hábito de lã, cruz de madeira, botas de viajante. Havia freiras na Ibéria, na Irlanda e na Inglaterra da época, não na Escandinávia; no norte ela é rara, e as pessoas estranham.
- Entra no capítulo 4, procurando o menino fujão. Reconhece a marca nas mãos de Halvard, que entalha sem pensar.
- *"Qual é o seu nome?" "Não sei." "Então ainda não posso responder à sua pergunta." "Eu não fiz nenhuma." "Vai fazer."*

**Leif, o guardião da caravana**
- **Nome:** Leif, nórdico e comum na época (pedido: um nome viking genérico; antes era Nandinho). Significa "herdeiro" ou "descendente". O jogo não explica isso antes do fim. Ele cresceu no sul com um nome do norte e não sabe por quê: é mais uma pista.
- Magro, sem barba, cabelo bagunçado, corpo inteiro, sem ferimento. Pele morena, cachos escuros com uma trança fina. **Roupa viking selvagem, limpa e muito bem-feita**, só a roupa, sem arma nem elmo. Referência: `docs/referencias/nandinho.png` (imagem antiga, ainda com o nome Nandinho e uns 9 anos; crescer um pouco).
- Achado no capítulo 3, dormindo entre os barris de maçã da carroça. Fugiu para procurar a mãe no norte. Diz sem chorar: *"Ela foi. Eu fiquei."*
- **Cuida da caravana quando o jogador não está.** Na volta, faz um relatório muito sério: quem passou, o que aconteceu, o que consertou. Às vezes há um achado ou um boato que abre missão.
- Briga por comida com Kári, e os dois são grudados. Segura alguma coisa por baixo da roupa quando tem medo: *"Não é nada."*
- Nunca luta, se machuca ou morre. Em perigo, esconde-se na carroça com o corvo.

**Pistas em camadas**, cada uma com explicação simples

| Capítulo | Pista | O que o jogador pensa |
|---|---|---|
| 3 | O corvo, que desconfia de todos, dorme no colo dele | O bicho gosta de criança |
| 3 | Os dois dormem na mesma posição e franzem a testa igual | Coincidência |
| 3 | A marca aparece em um barco velho | De quem é? |
| 4 | O menino segura a faca de entalhe do jeito de Halvard | Está imitando |
| 4 | Pista falsa: uma família de Skarnvik acha que ele é neto dela | Então é isso |
| 5 | A freira morre depois de ouvir o nome, e o jogador ouve só parte do que ela conta | Agora ele suspeita |

- **O nome:** no capítulo 5, em Eikvik queimada, ele lê o próprio nome entalhado em um casco e o diz à freira. A interface só troca "Afogado" por "Halvard" no capítulo 6.
- **O fim:** Halvard recupera o colar de Hakon e abre a mão. Leif para, puxa o cordão de dentro da roupa e mostra o dele. São iguais. Ninguém fala nada. Depois ele pergunta por que o pai nunca veio, e o jogador escolhe a resposta.
- **Regra:** nada em menu, diário, conquista, legenda ou texto de loja diz que são pai e filho antes disso.

### A caravana
Pedido: mais viagens por terra, como lar no lugar do barco. Detalhes são proposta.
- Duas carroças, cavalos, tendas e fogueira. Muda de lugar conforme a história anda, e o jogador escolhe alguns pontos.
- **Quem vive nela:** Kári, Leif, o corvo, Hríma, a timoneira cega que virou contadora de histórias, o carpinteiro medroso, a cozinheira que já fugiu de três jarls e, no capítulo 4, a freira.
- À noite cantam, brigam, cozinham e contam segredos. Conversas mudam com a história e com quem está por perto.
- **Nome da caravana:** o jogador escolhe, entalhado na carroça.
- Melhorias: rodas, cobertura, cozinha, bancada, camas, espaço para peles.
- Ajudar com lenha, água e comida melhora o humor, mas esquecer não castiga.

### A égua
Pedido: o cavalo tem história e missão. O resto é proposta.

- **Hríma**, égua cinzenta com uma orelha rasgada, solta nas montanhas depois do ataque a Eikvik. Era do dono do estábulo de lá. O jogador pode trocar o nome.
- **Missão "A que não se afogou"** (capítulo 2): rastros na neve, um bando de lobos, e uma égua que não deixa ninguém chegar perto. Conquista por paciência: parar, esperar, oferecer comida, tocar. Forçar atrasa.
- **Segunda parte:** ela se recusa a passar por uma trilha. Seguir até lá leva às ruínas de Eikvik.
- **Terceira parte:** a cavalgada cantada, no fim do capítulo 4.
- Vínculo em 4 níveis: vem ao assobio, fica calma perto de lobos, empina e dá coice, pula obstáculos maiores.
- Escovar, alimentar, selas e tranças. Pode se ferir e precisar de cuidado, mas nunca morre de vez.

### Os grandes inimigos
Substituem os colossos e as lendas. São gente do clã de Hakon, mais uma loba. O povo exagera nas histórias; a verdade é humana. Proposta.

| Capítulo | Inimigo | Quem é | Abertura | Grande momento |
|---|---|---|---|---|
| 1 | **O capataz** | Manda nos remadores | Quando o barco vira de lado | Luta no barco que afunda |
| 2 | **Hrimgar** | Ex-construtor de templos, 2,10 m, coberto de cinza, cobra tributo da região | A nuca, quando o martelo prende | O salão pega fogo e desaba |
| 3 | **Skadvarg** | Loba branca, líder do bando | O salto depois do uivo | Nevasca no passo da montanha, a cavalo |
| 4 | **Os Gêmeos Ymrsson** | Dois irmãos rastreadores | Quando discutem e se separam | Ponte de corda que arrebenta aos poucos |
| 5 | **Hrafnkell** | Arqueiro e vigia da fortaleza | O sol baixo nos olhos dele | Escalada sob flechas |
| 6 | **Hakon Meia-Maré** | O chefe | O golpe que o jogador menos usou | O salão, o estaleiro e o gelo que racha |

**Lutas:** um ponto fraco e nenhuma barra de vida, em três atos.
1. **Entender:** observar, sobreviver e achar o truque.
2. **Alcançar:** o truque muda o cenário.
3. **O golpe:** o som some, só o coração; poucos segundos para acertar. Errar empurra longe e a luta segue.

- Todo ataque avisa e pode ser evitado. Morrer devolve à porta da luta em segundos.
- Hrimgar é o teste do formato. Precisa de desenho novo em tamanho humano.
- **Quem ganha com cada um:** ao vencer Hrimgar, o menino que não anda recebe apoios e um carrinho feitos com os desenhos dele e vira aprendiz do ferreiro. Cada região tem uma mudança boa assim.

**Dificuldade** (pedido): duas opções, trocáveis a qualquer momento, sem perder recompensa, história ou final.

| | Fácil | Normal (é a difícil) |
|---|---|---|
| Luta | **Igual**: Halvard aguenta 2 ou 3 golpes; mesmos avisos e mesmo tempo para o golpe final | **Igual** |
| Kári | Faz **piadas** e ajuda: distrai, explica o truque | **Elogia** e ajuda: distrai, sem contar o truque |
| Abertura | Destacada quando aparece | Só destacada com o Sopro Parado |

- Pedido do usuário: a vantagem na luta é a mesma nas duas; só mudam as dicas e o jeito de Kári.
- Vencer um grande inimigo sem levar golpe deixa Kári sem palavras por alguns segundos; depois, só: "...Certo."
- Piadas são carinhosas, nunca humilham, e param nos momentos tristes. Elogios reagem ao que o jogador fez (aparar, esquivar no último instante, voltar depois de perder).
- Frases variadas, sem repetir a mesma na mesma luta. Quando Kári não está, só o corvo ajuda.
- Texto no menu: "Normal. (É difícil. Kári avisou.)"

### Matar ou poupar
Pedido: as duas opções existem, e a consequência é expansão, não castigo.
- **Matar:** a verdade daquela pessoa fica incompleta. Abre um evento e um golpe agressivo ensinado por um mestre.
- **Poupar:** mais difícil. A pessoa conta o que sabe e pode reaparecer. Abre outro evento e um golpe de defesa.
- **Skadvarg** é poupada quando o jogador baixa a arma e deixa o bando passar.
- O que muda é o jeito de lutar, Kári, as falas, os boatos e o final.

### Finais
Mudam o destino de Hakon e o tom. O colar, o filho e o barco acontecem nos três.
- **Sangue:** ele mata Hakon. Pai e filho partem no barco novo.
- **Justiça:** com provas e gente poupada, Hakon é julgado na assembleia. Eles ficam na casa de Skarnvik.
- **Silêncio:** ele tira o colar e deixa Hakon viver sem nada. A caravana segue viagem com os dois.

Depois do final, o mundo continua aberto para explorar.

### Cutscenes
Pedido: elaboradas, cinematográficas e detalhadas.

- Em tempo real no motor (Sequencer), com a roupa e a arma que o jogador estiver usando; transição sem corte para o jogo.
- Linguagem: lente longa em conversa, câmera baixa nos grandes inimigos, planos longos na mão, luz como narrativa, silêncio antes do impacto.
- Pausar, pular e rever no menu; legendas sempre disponíveis.
- **Prólogo gravado como filme** (aprovado): as cenas principais do prólogo são renderizadas antes, em qualidade máxima (Movie Render Queue), porque a roupa é sempre Trapos. É a exceção à regra do tempo real; as demais cenas continuam no motor, com a roupa do jogador. A passagem do vídeo para o jogo deve casar câmera, luz e pose, sem corte visível.
- **Estilo de cinema** (pedido): tela larga com faixas, fundo desfocado, closes, movimentos lentos, atuação no olhar e na respiração, música própria.
- **Primeira cena a produzir:** Halvard acordando preso no barco. Começa pelos olhos dele, com a tela pulsando como a visão de alguém desacordado (ideia do usuário); o pulso é o coração. Roteiros novos, aguardando aprovação: `docs/roteiros/cena-01-acordar.md`, `cena-02-praia.md` e `cena-03-skarnvik.md`.
- **Etapa 1:** o acordar no barco; a tempestade; a praia com Kári; a chegada na feira; Hrimgar; matar ou poupar (duas versões). Cerca de 8 minutos.

## 4. Personagem

- Fiel ao desenho: elmo de máscara com dois chifres, ombreira de placa rasgada no ombro direito e pele no esquerdo, túnica rasgada sem mangas, abdômen exposto com runas tatuadas, cinto de medalhões, saia de tecido em camadas, braçadeiras de placa afiada, perneiras trançadas com pele, contas e medalhão pendurados.
- **Sem capa.**
- Referências: `docs/referencias/halvard-desenho-original.png` (manda em caso de dúvida) e `docs/referencias/halvard.png` (volume, costas e cores; a mão de água não vale mais). O modelo antigo não é reaproveitado; as tiras em X no peito saem.
- **Cabelo** (pedido): castanho escuro, longo, com tranças gastas.
- **Corpo** (pedido): porte médio, mas começa extremamente desnutrido. Evolução proposta:

| Momento | Aparência | Movimento |
|---|---|---|
| Início | Costelas, clavículas e coluna marcadas; pele pálida; roupa larga, cinto no último furo | Anda normal, sem se apoiar; só a respiração é mais pesada |
| Capítulo 2 | Menos pálido, braços ganham forma | Anda normal; respiração tranquila |
| Capítulos 3 e 4 | Magro e definido, como no desenho | Golpes com mais impacto visual |
| Capítulos 5 e 6 | Porte médio, saudável, cicatrizes | Passo seguro, ombros abertos |

  - Muda só a aparência e a animação; força, vida e resposta aos comandos nunca parecem punição.
  - Comer bem e descansar melhora cor e postura ao longo da história. Moradores comentam e oferecem comida.
  - Um só modelo com formas mescláveis; as 125 peças de armadura precisam acompanhar do mais magro ao médio.
- **Rosto** (pedido): **visível desde o início**, porque alguém pode se lembrar dele. Elmo é opcional e pode ser escondido no menu. Sugestão: cerca de 38 anos, barba castanha curta, olhos cinza-azulados, olhar cansado e gentil.
  - Ninguém em Skarnvik o reconhece: a vila dele não existe mais. Duas ou três pessoas na estrada acham o rosto conhecido, e isso abre pistas.
- **Tatuagens** (pedido: vikings, nórdicas). Traço preto gasto, com runas, nós, serpentes, lobos, corvos e navios.
  - Início: antebraço esquerdo com o guerreiro e o círculo rúnico do desenho do usuário; peito com um navio; costas com a árvore; pescoço e mãos com runas.
  - Cada capítulo acrescenta uma, contada em uma cena curta.
  - Tatuadora em Skarnvik: escolher lugar, desenho e desgaste. Só aparência.
  - Conferir cada símbolo e não usar os apropriados por grupos de ódio.
- **Mão direita:** inteira, mas dormente, com marcas de corda e uma faixa de linho. Treme no começo e melhora com a história; nunca atrapalha os comandos. Substitui a mão de água.
- **Cicatriz grande** do dia do ataque, da costela ao quadril, e uma na cabeça, sob o cabelo. Costas com marcas de remo, sem exagero.
- Movimento: motion matching (partidas, freadas, giros, encostas), IK de pés, tecido e contas com física.
- **Estilos** (proposta; substituem as classes, porque a magia saiu): **Peso** (machado longo, derrubar), **Lâmina** (rápido, contra-ataque) e **Caça** (arco, armadilha, silêncio). O jogador mistura na árvore de habilidades, sem escolher no começo.

## 5. Combate

- Golpe leve, forte e carregado; aparar no tempo certo; esquiva; atordoar e finalizar; mirar alvo.
- Peso: pausa no impacto, tremor direcional, reação do inimigo pelo lado do golpe.
- Dificuldade justa: todo ataque tem aviso visual e sonoro. Duas dificuldades (Fácil e Normal, ver "Os grandes inimigos") e assistências.
- Variedade: chutes, agarrões, arremessos, golpes de corrida e de queda, contra-ataques, finalizações diferentes por arma e inimigo, e uso do cenário (empurrar contra parede, fogueira, penhasco).
- Inimigos em grupo se coordenam, recuam, chamam ajuda e reagem ao medo.
- Grandes inimigos: cenário que muda e quebra, três atos, uma abertura a descobrir.
- **Inimigos comuns:** saqueadores do clã de Hakon (alguns com máscara de osso para assustar), ladrões de estrada, guardas da fortaleza, lobos, urso e javali. Medo, dor e rendição fazem parte: quem se rende pode ser poupado.
- Sangue e ferimentos realistas, com opção de reduzir.

### Armas
Pedido: **só armas reais e melhorias reais**. As armas especiais saíram. A lista é proposta.

| Arma | Uso | Diferencial |
|---|---|---|
| **Machado longo** (duas mãos) | Pegada curta ou longa, trocada no meio do combo | A ponta de baixo da lâmina engancha e puxa escudo ou perna |
| **Machado de mão** | Com escudo | Rápido; pode ser arremessado e recolhido |
| **Escudo redondo** | Defender, aparar, empurrar | De madeira; racha e precisa de conserto |
| **Lança** | Uma ou duas mãos | Alcance; boa a cavalo e contra animais |
| **Seax** (faca longa) | Perto, silenciosa | Caça, esfolar e último recurso |
| **Espada** | Com escudo | Rara e cara, no capítulo 4; equilíbrio e fama |
| **Arco de caça** e **arco de guerra** | Longe | Silencioso e preciso / forte e barulhento |

**Melhorias reais**, feitas no ferreiro, no carpinteiro ou na caravana

| Parte | Melhoria | Efeito |
|---|---|---|
| Lâmina | Afiar; soldar fio de aço no ferro | Corta melhor; demora mais a perder o fio |
| Cabo | Freixo, couro trançado, comprimento | Firmeza; alcance |
| Escudo | Borda de couro cru, centro de ferro, tábuas melhores | Aguenta mais golpes |
| Arco | Teixo, corda encerada | Força; funciona melhor na chuva |
| Flecha | Ponta larga, fina ou sem ponta | Caça, armadura ou aves |

- Fio gasta com o uso e volta na pedra de amolar, em animação curta. A arma nunca some nem quebra de vez.
- Entalhes, runas e enfeites são aparência.
- `docs/referencias/armas.png` não vale mais; precisa de imagem nova.

**Guardar e tirar** (aprovado: automático e também por botão)
- Automático: tira quando um inimigo percebe Halvard ou quando o jogador ataca; guarda cerca de 5 s depois do perigo e para escalar, nadar, montar ou conversar.
- O botão manda mais que o automático: arma tirada por botão fica na mão até guardar ou até uma ação que exija mãos livres; arma guardada por botão só volta ao atacar ou defender.
- Na vila não tira sozinho, salvo ataque real. O automático pode ser desligado nas opções.

**Onde ficam no corpo** (proposta), sempre visíveis:

| Arma | Lugar |
|---|---|
| Machado longo, lança | Costas, na diagonal |
| Machado de mão, espada, seax | Cinto |
| Escudo | Costas ou braço esquerdo |
| Arco e aljava | Costas ou sela |

- Encaixes ajustados por armadura, para não atravessar galhada, dragão ou peles.
- Quantidade carregada (aprovado): **duas armas por vez**, mais o seax e o escudo. As demais ficam na sela da Hríma, no baú de casa ou no acampamento, onde se faz a troca. O arco de caça conta como arma.

**Focar no alvo:** câmera e golpes seguem o inimigo; mouse ou analógico direito para o lado troca; se o alvo morre, passa ao próximo ou solta; nos grandes inimigos, foca a abertura quando aparece.

**Mirar para atirar** (proposta): com arma de longe na mão, o botão de defender vira mira e o golpe leve dispara. Câmera no ombro com ponto central; segurar o disparo puxa mais a corda; flecha cai com a distância e sofre vento leve; funciona andando devagar, agachado e montado; combina com Sopro Parado; ajuda leve no controle, desligável. Com arco na mão não há bloqueio, só esquiva.

### Controles
Poucos botões; o resto vem de contexto e de segurar.

| Ação | Teclado e mouse | Controle (Xbox) |
|---|---|---|
| Mover, câmera | WASD, mouse | Analógicos |
| Leve / forte (segurar carrega) | Botão esq. / Ctrl + botão esq. | RB / RT |
| Defender, aparar | Botão dir. | LB |
| Pular | Espaço | A |
| Esquivar (segurar corre) | Shift | B |
| Mudar a pegada, ou sacar e guardar o escudo | Q | Y |
| Interagir, escalar, finalizar | E | A, quando houver algo por perto; senão pula |
| Roda: armas e remédios | Tab (segurar) | LT (segurar) |
| Usar item rápido | R | X |
| Sopro Parado | V | L3 |
| Comando ao corvo | F | Direcional para cima |
| Focar no alvo | Botão do meio | R3 |
| Mirar e atirar (arma de longe) | Segurar botão dir. + botão esq. | Segurar LB + RB |
| Guardar ou tirar a arma | H | Direcional para baixo |
| Menu com abas | I (M abre direto no mapa) | View |
| Pausa e configurações | Esc | Menu |

Todas as teclas podem ser remapeadas.

## 6. Mundo

- Mapa final: World Partition, alvo de 8 × 8 km (64 km²), na escala pedida, entregue **região por região**. Uma região só abre quando tem conteúdo.
- Dia e noite, nascer e pôr do sol, chuva, raio, neve, vento em árvores e tecido, água que reage a passos, mar com ondas e barco navegável, insetos no chão.
- Fauna hostil e mansa com rotina, fuga e bando. Caça: rastrear, abater, tirar pele (a qualidade depende do golpe), vender, cozinhar, forjar.
- **Exploração:** correr, pular, escalar rocha e construção, nadar, mergulhar, montar e navegar. O que se vê ao longe pode ser alcançado, e desvios escondem segredos.
- **Vila viva** (pedido):
  - **Roupa: viking selvagem** (aprovado) para todos que nasceram em vilarejos ou florestas, homens, mulheres e crianças: peles, couro cru costurado à mão, lã grossa, osso, dente, chifre, penas, tranças e pintura no rosto. Vale para Skarnvik e para os outros vilarejos.
    - Variação: vilarejo de pesca usa couro de foca, corda e conchas; de floresta, pele de lobo e cervo, folhas e galhada; de montanha, camadas grossas e pele branca. O ofício aparece na roupa (ferreiro, caçadora, curandeira). Dia de feira tem mais cor e joias.
    - Selvagem não é triste nem sujo: são pessoas orgulhosas do que caçaram e costuraram, em uma vila alegre.
    - Quem nasceu em cidade grande, corte ou terra distante se veste diferente, para o jogador perceber a origem só de olhar.
  - Normal e acolhedora: feira, crianças correndo, obras, animais, música, conversas entre moradores.
  - Esbarrar gera reação: a pessoa se desequilibra, reclama, ri, derruba o que leva. Insistir muda o tom.
  - Parar e olhar também gera reação: ela percebe, encara, cumprimenta, pergunta o que você quer ou se afasta.
  - Falas mudam com hora, clima, roupa, arma na mão, reputação e o que você fez.
  - Cumprimentar, provocar, ajudar, negociar, sentar, beber, jogar dados e braço de ferro.
- Vilas com rotina por hora, mercado, trabalhos leves (pesca, entrega, lenha) e pesados (mina, estaleiro, coveiro).
- **Casa do guerreiro** (pedido: casa, descanso e lugar para salvar; detalhes são proposta): uma cabana à beira de Skarnvik, recebida no fim da missão 1.
  - Dormir recupera vida, passa o tempo até a hora escolhida e salva.
  - Baú sem limite de peso, troca de roupa com espelho, fogão, bancada de remédios.
  - Cresce com o jogo: cômodos, móveis, lembrança de cada capítulo, estábulo, cama de Kári e poleiro do corvo.
  - Moradores visitam, trazem presentes e convites para eventos.
  - Longe de casa: acampamento com fogueira e abrigos de viajante marcados por pedras de runas também permitem descansar e salvar; não dá para salvar em combate.
- **Mercante:** Orm Dente-Podre, só à noite, em becos. Compra coisas do clã de Hakon, relíquias e remédios. Paga bem e nunca explica para quem revende.
- **Facções:** Jarlado (ordem), Guilda dos Caçadores (ofício), clã de Hakon (muitos são gente comum com medo dele). Reputação muda preços, falas, acessos e quem ataca você.
- **Armaduras:** 25 estilos × 5 partes (cabeça, tronco, braços, cintura, pernas) = 125 peças, que podem ser misturadas. Definidas por tabela de dados.

  | Peso | Estilos |
  |---|---|
  | Leve | Trapos do Afogado (inicial), Caçador, Pescador, Corvo, Raposa Branca, Musgo, Andarilho, Couro Vermelho, Völva |
  | Média | Guarda de Skarnvik, Lobo, Velas Negras, Capitão, Povo do Gelo, Casca, Javali Cicatriz, Escama |
  | Pesada | Mineiro, Pedreiro, Urso, Jarl, Cinza de Hrimgar, Ferreira, Rei Antigo, Loba Branca |

  - **Direção visual** (pedido do usuário): nórdica, criativa e com partes do corpo à mostra; mesma ideia de camadas, couro gasto, peles, tiras e assimetria de Crimson Desert, com desenho próprio (não copiar peças).
    - Leve: lã, linho, couro, pele, penas, osso. Sem ferro nem aço.
    - Média: couro, pele e madeira, com **alguns** detalhes de aço ou bronze.
    - Pesada: ferro e aço. Braços ou costas podem aparecer.
    - Cada estilo precisa ser reconhecido só pela silhueta. Tatuagens e evolução do corpo ficam visíveis. Sem capa.
  - Referências: `docs/referencias/armaduras-leves-e-medias.png` (Caçador, Corvo, Raposa Branca, Lobo, Capitão, Velas Negras) e `docs/referencias/armaduras-trapos-e-jarl.png` (Trapos do Afogado, Jarl). Valem para forma, peças e cores; o acabamento final é realista.

  | Estilo | Ideia visual | Corpo à mostra | Efeito do conjunto (a equilibrar) |
  |---|---|---|---|
  | Trapos do Afogado | Camisa rasgada, corda, algas, concha | Peito, braço | Fôlego maior na água |
  | Caçador | Galhada no ombro, pele de cervo, saia de folhas | Peito, braços | Animais demoram a notar |
  | Pescador | Rede como manga, couro de foca, anzóis de osso | Um ombro, abdômen | Pesca e mergulho melhores |
  | Corvo | Penas em um braço, crânio de corvo, cauda de penas | Peito, um braço | Passos silenciosos em telhado e galho |
  | Raposa Branca | Capuz com orelhas, casaco aberto, cauda | Peito, um braço | Protege do frio, abafa passos |
  | Musgo | Musgo e casca de bétula presos em linho verde | Ombros, abdômen | Some na mata; plantas rendem mais |
  | Andarilho | Faixas cruzadas, manta enrolada, amuletos de cada vila | Braços, laterais | Mercadores dão preço melhor |
  | Couro Vermelho | Couro vermelho fino, gargantilha de prata, laços | Costas, peito | Nobres confiam mais; melhor em intriga |
  | Völva | Ossos de pássaro, faixas de linho escuro, runas pintadas na pele | Braços, abdômen, costas | Inimigos supersticiosos hesitam |
  | Guarda de Skarnvik | Couro da vila, faixa azul, ombreira de escudo | Braços | Moradores ajudam na luta |
  | Lobo | Cabeça de lobo, tiras no peito, saia de pele | Peito, braços, costas | Lobos e cães hesitam |
  | Velas Negras | Meia couraça, meio escudo, vela rasgada | Meio peito, braços | Fôlego na água e no barco |
  | Capitão | Placas de couro, proa de dragão, medalhão | Meio peito, braços | Construtores e pescadores confiam mais |
  | Povo do Gelo | Pele de rena clara, madeira curvada, fio de prata | Ombros, laterais | Frio e escalada no gelo |
  | Casca | Casca de árvore nas costas, raízes trançadas no braço | Peito, costas | Armadilhas prendem por mais tempo |
  | Javali Cicatriz | Presas no ombro, crina nas costas, couro costurado | Braços, abdômen | Investida derruba |
  | Escama | Lâminas de bronze em espiral, como serpente | Lado oposto inteiro | Equilíbrio no barco; nada melhor |
  | Mineiro | Placas geométricas, lamparina no peito | Braços | Luz própria; aparar atordoa mais |
  | Pedreiro | Ferro bruto e couro grosso amarrados com corrente | Meio peito | Não cai com golpes leves |
  | Urso | Pele de urso sobre malha, garras de ferro | Um braço | Mais vida |
  | Jarl | Aço e bronze completos, túnica azul | Só rosto | Defesa equilibrada |
  | Cinza de Hrimgar | Ferro queimado e vigas entalhadas | Abdômen | Resiste a fogo |
  | Ferreira | Placas escurecidas com bordas de cobre | Peito, um braço | Arma perde menos o fio |
  | Rei Antigo | Coroa partida, aço antigo, manto curto de pele | Costas | Luta montada mais forte |
  | Loba Branca | Aço claro, pele de lobo branca, presas | Um braço | Lobos demoram a atacar |
  - **Sem elementos mágicos:** os efeitos são de material, peso, som e fama. Crescem com 2, 4 e 5 peças do estilo.
  - **Peso:** leve esquiva mais longe; média equilibra; pesada resiste a ser interrompida. Nenhum é o melhor.
  - **Aprimorar**, 5 níveis por peça: 1 a 3 no ferreiro com couro, metal e moeda; 4 com material raro da região; 5 com obra de um mestre. Cada nível muda o visual.
  - **Alterar:** até 3 entalhes por peça (runas de proteção e sorte, só fé e enfeite), reforço (pele contra frio, placa contra corte), tintura, desgaste, peles e enfeites.
  - Aprimoramento pode ser transferido para outra peça do mesmo tipo; nada é perdido ao trocar de estilo.
  - Peças quebram visualmente em lutas longas e se consertam no acampamento, sem perder o item.
- **Remédios:** base + parte de animal + erva; misturas erradas têm efeito real.

### Colheita, cozinha, remédios e acampamento
Pedido: colher peles de animais, carne para vários pratos, plantas para remédios, e acampar com a liberdade de Red Dead Redemption 2. Números e nomes são proposta.

**Colheita**

| Origem | O que dá | Regra |
|---|---|---|
| Animais | Pele, carne, osso, gordura, chifre, pena | Qualidade ruim, boa ou perfeita, conforme a arma, o lugar do golpe e a saúde do animal |
| Inimigos | Máscara, arma, moeda, carta | Nada é tirado do corpo de pessoas |
| Plantas | Folha, raiz, flor, fungo, alga | Lugar, hora e clima mudam o que nasce; algumas só abrem à noite ou na chuva |

- Animação própria de esfolar, cortar e colher. Pele grande vai no ombro ou no cavalo.
- Carne estraga com o tempo; sal e defumação conservam. A carcaça atrai lobos e corvos.
- A natureza se repõe. Caçar demais em um lugar afasta os animais por alguns dias, sem extinção.

**Fauna** (proposta, 37 espécies e 3 lendários; M = etapa 1)
- **Hostis:** lobo (M), urso-pardo, urso-polar, javali, lince, glutão, morsa.
- **Caça:** cervo-vermelho (M), lebre-da-neve (M), alce, rena, raposa-do-ártico, castor, foca, boi-almiscarado.
- **Aves:** gaivota (M), corvo (M), águia-marinha, coruja-das-neves, perdiz-branca, ganso, papagaio-do-mar.
- **Mar e rio:** bacalhau (M), salmão, truta, arenque, orca, baleia-jubarte, tubarão-da-groenlândia.
- **Vila:** galinha (M), cabra (M), cachorro (M), gato, ovelha, porco, vaca, cavalo.
- **Lendários**, um por região, com missão e pele única: Urso Cinza-de-Forja, Cervo de Galhada Branca, Javali Cicatriz.
- Insetos de ambiente à parte: besouro, formiga, mariposa, vaga-lume, abelha.
- Cachorros, gatos e a égua não podem ser caçados. Baleias não são caça: aparecem perto do barco.

**Povos das regiões** (pedido: como em Red Dead Redemption 2, sem vampiros, fadas, trolls nem outras criaturas)

São só pessoas, cada uma com seu ofício e seu jeito. Criatura aparece apenas em história de taverna e fogueira.

| Povo | Quem são | Papel |
|---|---|---|
| Gente da mata | Caçadores e coletores que andam à noite com lanternas | Trilhas escondidas; troca de favores |
| Pedreiros | Família grande que corta pedra no desfiladeiro | Pedágio na ponte; ajuda com peso |
| Mineiros | Vivem perto da forja e quase não veem o sol | Metal e trabalho pesado bem pago |
| Pastores de renas | Vivem na geleira, falam pouco | Ensinam a viver no frio |
| Fabricantes de velas | Vila rica do pântano, cheia de segredos de família | Missões de intriga |
| Músico do rio | Vive em uma balsa | Dueto e boatos |

- Nenhum povo é só vilão: todos têm alguém para conversar, uma missão e um motivo.

**Ritmo de mundo** (pedido: dinâmica semelhante à de Red Dead Redemption 2; a lista é proposta e o conteúdo é próprio)
- **Encontros na estrada:** carroça quebrada, alguém pedindo ajuda, uma emboscada, um viajante com fome, uma briga de vizinhos. Ignorar também é resposta.
- **Honra:** ajudar, roubar, poupar e mentir mudam como as pessoas tratam o jogador. Nunca castiga a vila.
- **Conversar com qualquer pessoa:** cumprimentar, provocar ou acalmar.
- **Tudo pelas mãos:** esfolar, cozinhar, limpar arma, remar, com calma.
- **Animais vivem sozinhos:** lobo caça cervo, urso pesca, corvo segue carcaça, com ou sem o jogador por perto.
- **Tempo e corpo:** barba e cabelo crescem, roupa suja e molha, peso muda com a comida.
- **Pequenas histórias** de estranhos, em 2 ou 3 encontros espalhados pelo mundo.

**Yrsa, a Völva do Pântano** (aprovada como aliada estranha; adaptada ao mundo real)
- **A lenda:** jovem de manhã, velha à noite. **A verdade:** são duas, avó e neta, com o mesmo nome, o mesmo manto e os mesmos olhos verde-água. Uma atende de dia, a outra à noite, e as duas se divertem com o boato. O jogador descobre aos poucos.
- Referência: `docs/referencias/yrsa.png` (as duas idades e a casa). Vestido de lã verde, manto azul com pedras na barra e gola de pele preta, coroa de ossos de pássaro, pintura azul no rosto, cajado de ferro com vela.
- A casa parece andar porque é uma balsa sobre o pântano. Achá-la exige seguir velas na água.
- Conhece ervas, ossos e gente. Nunca mente, mas não avisa do perigo. Não é inimiga e não pode ser morta.
- **Destino:** joga ossos e diz algo vago que costuma acertar. É observação ou sorte; o jogo não diz.
- **Troca, não vende:** pede um segredo, uma história ou um favor.
- **Yrsa e Kári** (aprovado): já se conheciam e não se suportam. Ela o chama de "galinha". É humor leve, e um defende o outro quando importa.
- **Falas de referência:** "Você chegou tarde. Ou eu cheguei cedo. Com esta casa, nunca sei." / "Não minto, afogado. Você é que não perguntou."
- **Remédios fortes**, com efeito colateral: chá que tira a dor e embaralha a vista. Visões só acontecem com chá, febre ou sono, e o jogo deixa claro.
- **Missões:** 1. *Três velas*, achar a casa sem afundar. 2. *O que você me daria?*, contar um segredo verdadeiro. 3. *As irmãs*, resolver a briga antiga da Yrsa mais velha com a irmã.
- **Recompensa:** armadura Völva. **Entrega:** etapa 4.

**Regiões e recompensas de vila** (pedido: regiões próprias e missões secundárias; cada vila recompensa com espaço, item, moeda ou moradia. Tabela aprovada; adaptada ao mundo real)

| Região | Quem vive lá | Missão secundária | Moradia | Recompensa única |
|---|---|---|---|---|
| **Skarnvik**, costa | Pescadores | Reerguer o cais | Cabana | +1 espaço de item rápido |
| **Musgo Velho**, floresta | Gente da mata | Achar a menina que se perdeu com a lanterna | Casa na árvore | +1 espaço de remédio |
| **Queixo de Pedra**, desfiladeiro | Pedreiros | Resolver a briga entre dois irmãos por uma ponte | Caverna mobiliada | +20 de carga |
| **Fundoforja**, minas | Mineiros | Reacender o forno e tirar mineiros presos | Quarto sobre a forja | +1 melhoria na arma |
| **Alvheim Baixa**, geleira | Pastores de renas | Juntar os versos de uma canção que ninguém lembra inteira | Cabana na geleira | +1 espaço de golpe especial |
| **Vila das Velas**, pântano | Fabricantes de velas | Descobrir quem apaga o fogo dos vizinhos, e por quê | Solar no pântano | +1 espaço de amuleto |
| **Rio da Lira**, vale | Músico do rio, lavradores | Dueto com o músico do rio | Casa-barco | Barco melhor e +1 vara de pesca |

- **Amizade em 5 níveis por região:** 1 moedas e desconto; 2 receita ou item raro; 3 moradia; 4 recompensa única; 5 armadura do povo, uma festa e um aliado para chamar em luta.
- Cada região tem de 5 a 8 missões secundárias e um evento próprio.
- Toda moradia permite dormir, salvar, trocar de roupa e viajar; o baú é o mesmo em todas. Aluguel de quartos rende moedas.
- Recompensa nunca se perde, e nenhuma missão trava outra região.
- Etapa 1 entrega só Skarnvik, até o nível 3.

**Pets** (pedido: poder ter pet; detalhes são proposta)
- Um por vez acompanha; os outros ficam nas moradias. O corvo e Hríma não contam como pet.
- **Cachorro** (fareja caça e tesouro), **gato** (acha segredos em casas, sobe no barco), **raposa-do-ártico** (rouba item de inimigo distraído), **cabra** (carrega peso e dá cabeçadas), **filhote de urso órfão** (lendário; é solto na natureza no fim da missão e volta para visitar).
- Cada um chega por uma missão curta, nunca por compra. Dar nome, carinho, comida, brincar, coleiras.
- Pet pode se assustar e fugir para casa, mas não morre.

### Água
Pedido: viagem principal por terra, sem Kraken. O barco aparece no começo (prisão e fuga), no conserto do capítulo 2, em uma travessia no meio e no final, quando ele constrói o próprio barco.

- **Barco pequeno** para rios, lagos e costa perto: pescar, atravessar e explorar. Vento, onda e remo importam.
- **Duas missões de mar opcionais** (proposta): *Ilha do Sal*, náufragos que perderam a conta dos anos; *O sino*, mosteiro antigo que aparece na maré baixa.
- **Mergulho de fôlego:** cerca de 1 minuto no começo, até 3 com treino. O frio limita. Quase sem luta.

**Easter eggs** (aprovado). Homenagens sempre indiretas: sem nome, personagem, música ou marca de outros jogos.

| Onde | O que acontece | Etapa |
|---|---|---|
| Praia ou floresta fria | Machado congelado preso em uma árvore; ninguém tira. Kári tenta e culpa a árvore | 1 |
| Skarnvik | Bater muito em uma galinha: Kári toma o lado dela e fica um dia sem falar | 1 |
| Caverna perto de Skarnvik | O primeiro desenho do herói, feito pelo usuário, como pintura antiga na parede (`docs/referencias/halvard-desenho-original.png`) | 1 |
| Mesa da taverna | Jogo de tabuleiro que imita o primeiro protótipo | 1 |
| Penhasco alto | Monte de feno embaixo; pular nele funciona uma vez só | 2 |
| Mirante ao pôr do sol | Caçador com tosse, sozinho; sentar ao lado dele, em silêncio | 2 |
| Perto do caçador do mirante | **Chapéu de cowboy** (pedido): couro gasto, pendurado em um galho. Item colecionável e **equipável** no lugar do elmo, com qualquer armadura. Só aparência, sem força extra. Desenho próprio, sem copiar o de outro jogo | 2 |
| Descanso no acampamento | Raramente, Halvard acorda com uma pena do corvo no nariz | 1 |
| Santuário no alto da montanha | Jardim com cavalo de pedra e frutas brancas | 3 |
| Arena vazia | Uma flecha antiga cravada no centro, e ninguém consegue tirar | 4 |
| Bem escondida | Pedra de runas com o nome do criador, **Kiredtsu** (escolhido pelo usuário), entalhado em runas: ᚲᛁᚱᛖᛞᛏᛊᚢ. O sol da manhã bate nas runas, e ao chegar perto a legenda mostra "Kiredtsu" | 1 |

- **Chapéu de cowboy, detalhes** (aprovado): fica no galho só depois que o jogador se senta com o caçador até o sol se pôr; na manhã seguinte o caçador foi embora e o chapéu ficou. Aparece na coleção como "Chapéu de Terra Distante". Com ele, Halvard toca a aba ao cumprimentar, os moradores estranham, e ele voa em queda forte ou golpe pesado, mas sempre volta ao inventário. Pode ser usado em cutscenes, menos no prólogo gravado.
- **Easter eggs secretos** (pedido: o usuário quer descobrir jogando): em `docs/segredos/NAO-ABRIR-spoilers.md`, com a mesma regra do segredo dos povos. Só citar pelos códigos (S1, S2...) e nunca contar o conteúdo.

**Segredo dos povos** (pedido: a relação entre os povos deve ser surpresa, descoberta só jogando)
- Regra para agentes: o usuário **não quer saber** o conteúdo. Não contar em conversa, resumo, pergunta, título de tarefa nem mensagem de commit. Dizer apenas "segredo dos povos: pronto" ou "com problema".
- Escrever no plano da etapa 3, em uma seção própria de `docs/segredos/NAO-ABRIR-spoilers.md`, que já existe com os easter eggs secretos.
- Precisa: ser possível no mundo real, ligar pelo menos quatro povos, ter pistas espalhadas desde a etapa 2, mudar o que o jogador pensava de alguém, ter mais de uma solução e não tirar nenhuma recompensa já ganha.
- Outro agente testa essa parte. Ao usuário, pedir só opinião depois de jogar.

**Sopro Parado** (pedido: habilidade de caça em câmera lenta que mostra o ponto fraco; nome e regras são proposta)
- Não é magia: é a calma de quem quase morreu e aprendeu a prender o fôlego. O som abafa e o tempo parece cair a 25%.
- Mostra com um destaque leve o coração, o pulmão e a cabeça nos animais, e as falhas da armadura nas pessoas.
- **Gasta fôlego** (ideia do usuário), a mesma barra da esquiva; no código, `Vigor`. Segurar o botão usa, soltar guarda o resto. Barra cheia dura cerca de 4 s; na caça gasta mais devagar.
- Zerar deixa o guerreiro ofegante, 1 s sem esquivar. Comida e remédios aumentam o fôlego.
- Som: só o coração, mais rápido conforme o fôlego acaba.
- Evolui em 4 níveis: ver; marcar um ponto; marcar até 4 e disparar em sequência; ver rastros, vento e caminho provável do animal. Os níveis vêm de mestres caçadores.
- **É a única habilidade especial do jogo** (pedido). A fúria saiu.
- **Nos grandes inimigos** (aprovado): antes da abertura, mostra só pistas, como o olhar e o apoio do pé; na hora certa, destaca o ponto. O adversário fica lento, mas não para.
- No Fácil a abertura já é destacada e o Sopro ajuda a mirar; no Normal, só aparece com o Sopro.

**Cozinha:** 24 pratos. Assar na fogueira, cozinhar na panela, defumar. O tempo no fogo importa: cru, no ponto ou queimado. Pratos recuperam vida e fôlego e dão um bônus longo (frio, vigor, força, faro). Comer com alguém vale mais.

**Remédios:** 20 chás, pomadas e óleos de arma. Curam aos poucos, tiram a dor, aquecem ou dão fôlego. Moer, ferver e misturar. Receitas se aprendem por livro, curandeira, Orm ou tentativa; misturas erradas têm efeito real.

**Acampamento**
- Montar em quase qualquer lugar plano, fora de vila, ruína e combate. O terreno muda o acampamento: floresta, praia, neve, caverna.
- Montagem animada: tenda, fogueira, pele no chão, panela, varal de carne, bancada pequena.
- No acampamento: dormir até a hora escolhida, salvar, cozinhar, fazer remédios, cuidar da arma, trocar de roupa, escovar o cavalo, conversar com Kári.
- Sentar perto do fogo sem fazer nada também é uma opção: Kári conta histórias da guerra.
- Visitas ao acaso: viajante, músico, caçador, Orm perdido, lobo rondando, ladrão.
- Melhora com peles e materiais: tenda maior, defumador, estandarte, segundo leito.

### Alturas: os santuários da montanha
Substituem os templos suspensos. A ideia de subir muito alto veio do usuário; planar e a metamorfose saíram com a fantasia.

- **A lenda:** templos que voam entre as nuvens. **A verdade:** santuários de pedra em picos tão altos que, com neblina no vale, parecem flutuar. São vistos desde cedo, como promessa.
- **Chegada:** escalada, pontes de corda, e correntes presas na rocha. O frio e o fôlego contam.
- Lá em cima ele dorme sem pesadelo pela primeira vez.

| Santuário | Desafio | Recompensa |
|---|---|---|
| do Vento | Pontes e moinhos no vendaval | Corda e gancho: desce e balança por vãos |
| Virado | Construído por baixo de um penhasco, pendurado em correntes | Golpe raro |
| da Tempestade | Subir durante os raios, longe do ferro | Armadura Mineiro, peça do peito |

- **Queda:** queda alta machuca de verdade. Nas escaladas da história, Kári segura a corda, com pequena perda de vida.
- **Entrega:** santuário do Vento na etapa 3; os outros na etapa 4. São opcionais.

### Vozes
- Pedido do usuário: Halvard **bem grave**, quente e calmo; Kári com voz de **cientista maluco**: aguda, rouca, elétrica, que acelera e ri sozinha.
- **Só legendas até 11 de janeiro de 2027** (aprovado), quando os créditos do ElevenLabs voltam. Vozes gratuitas foram testadas e recusadas: robóticas demais.
- Depois: teste curto de uma conversa dos dois, com 2 ou 3 vozes para cada um; o usuário escolhe.
- Opção para Kári: uma pessoa atua e a IA troca só o timbre. Nunca copiar a voz de alguém sem autorização.

### Direção visual
Pedido: realismo natural, mundo menos sombrio, **sem efeito de tinta ou desenho**. Detalhes são proposta.

- Referência: natureza real da Noruega e da Islândia. Fiordes, prados floridos, bosques de bétula, cachoeiras, praias de areia preta, montanhas nevadas.
- Dias claros são o normal. Céu azul, sol entre nuvens, noites com lua, estrelas e aurora. Chuva e tempestade são acontecimentos, não o padrão.
- Cores naturais, contraste moderado, sombra sempre legível. Nada de filtro cinza permanente.
- Quatro estações por região e altitude: prado verde, outono dourado, costa ventosa, neve no alto.
- Runas são entalhadas, pintadas ou tatuadas; nunca acendem sozinhas.
- Efeitos fortes vêm da natureza e do peso: faísca, lama, neve, fumaça, respingo, lasca de madeira.
- O sombrio fica em momentos: ruínas, naufrágios, algumas cenas da história. O contraste com o mundo claro dá força a eles.
- Roupas, barcos, casas e ferramentas partem de achados da era viking. O que foge disso de propósito: o chapéu e outros easter eggs.
- **Barcos:** só vikings, abertos, com remos, uma vela quadrada e escudos na borda. Sem canhão, convés fechado ou porão.
- Menus limpos, de madeira, couro e metal, com leitura fácil.

## 7. Interface

**Na tela** (cada item pode ser ligado, desligado ou automático)
```
 [vida: sempre]      N . . | . . O . . <> . . S        [relógio/clima]
                          bússola com destino e distância

                      (herói) ) fôlego: só ao gastar

 [arma] [item rápido]                              ( minimapa )
```
- **Vida** (pedido): a única barra sempre visível, pequena, no canto superior esquerdo.
- **Fôlego** (pedido): só aparece ao gastar (correr, esquivar, bloquear, Sopro Parado). É um arco fino ao lado do herói; some cerca de 1,5 s depois de encher. Pisca quando falta fôlego para a ação.
- **Arma, fio e item rápido:** aparecem em luta ou ao usar, e somem depois.
- **Bússola e minimapa** (pedido): só ao explorar. Somem quando a luta começa e voltam cerca de 2 s depois que ela acaba; também ficam ocultos em cutscenes e nas lutas grandes. Aviso de ataque fora da tela continua na luta.
- **Bússola** no topo, no centro: pontos cardeais, destino da missão com distância, marcadores do jogador, perigo e o que o corvo achou.
- **Minimapa** redondo no canto inferior direito: ruas, NPCs importantes, inimigos vistos, zoom.

**Menu com abas** (LB/RB trocam)

| Aba | Funções |
|---|---|
| Inventário | Categorias, peso, ordenar, comparar, usar, largar, marcar para venda, atalho rápido |
| Equipamento | Herói em 3D girando; troca por parte do corpo; atributos; conjuntos salvos |
| Aparência | Usar o visual de uma peça com os atributos de outra; tinturas |
| Habilidades | Árvores: Peso, Lâmina, Caça, Caravana; prévia em vídeo; redistribuir pontos |
| Mapa | Zoom, filtros, marcadores, viagem rápida entre abrigos já visitados |
| Missões | Principal, secundárias, guildas; escolhas feitas; missão ativa |
| Criação | Remédios, comida e forja; receitas conhecidas, o que falta e onde achar |
| Diário | Animais, pessoas, boatos, cartas, cutscenes |

**Fora do jogo:** menu inicial, continuar, 3 espaços de gravação, autosave. Configurações de vídeo, áudio, controles, idioma, legendas e acessibilidade.

## 8. Som

- Vozes em português do Brasil, com atuação natural.
  - Aldara: só canta, nos pesadelos; quente e distante.
  - Freira: seca, firme, carinhosa sem admitir.
  - Guerreiro: masculina, grave, quente e aveludada; fala pouco.
  - Kári: aguda, rouca e elétrica, de cientista maluco. O corvo só imita sons.
- Trilha em camadas que cresce com o combate e um tema por grande inimigo.
- Vozes geradas são aprovadas por amostra antes de gravar o roteiro. Sem crédito, as falas ficam só com legenda; nunca voz sintética provisória na versão entregue.

## 9. Etapas

| Etapa | Entrega jogável |
|---|---|
| **1. Fatia completa** | Prólogo no barco, praia, guerreiro novo, corvo (guiar, marcar, distrair), Kári, machado longo, machado e escudo, controles, Skarnvik com 6 NPCs principais, 25 moradores e Orm, 3 missões, caça ao cervo, lobo e lebre com arco e Sopro Parado nível 1, colheita com 3 qualidades, 6 plantas, 5 pratos, 4 remédios, acampamento básico, Salão Soterrado, Hrimgar, clima e dia/noite, 6 cutscenes, bússola, minimapa, abas de inventário, equipamento, habilidades, mapa e missões, casa, gravação. Área de 1 km² |
| 2 | Resto do capítulo 2 e capítulo 3: Hríma, caravana, Leif, Skadvarg, lança e melhorias de armas, armaduras, aparência, todos os remédios e pratos, pets, primeiros pesadelos |
| 3 | Capítulo 4: freira, marca, Gêmeos, espada, santuário do Vento, facções, guildas, trabalhos, missões de mar opcionais |
| 4 | Capítulos 5 e 6: Eikvik, fortaleza, Hrafnkell, Hakon, finais; Yrsa e a Vila das Velas; os outros santuários |
| 5 | Mapa completo, desempenho, balanceamento, instalador |

### Imersão: sentir-se o personagem
Pedido: o jogador deve se sentir como o personagem. A lista é proposta, com o ajuste do usuário nos olhos.

| Capítulo | O que muda no personagem |
|---|---|
| 2 | A mão para de tremer; para e toca as coisas; volta a sentir prazer em comer |
| 3 | Ganha corpo e cor; ri; canta na fogueira. **A visão do jogador é sempre normal** (decisão do usuário); só mudam os detalhes dos olhos do personagem |
| 4 | Dorme mal; olheiras; leva a mão ao pescoço |
| 5 | Postura dura, fala menos, golpes mais secos |
| 6 | Ombros soltos; dorme em paz |

- **O jogo não melhora por vencer inimigos** (correção do usuário). Movimento, vibração, cores e som são completos desde a primeira hora. O que muda é história e aparência, nunca vantagem.
- **Força vem da exploração** (proposta): armas, armaduras, receitas, golpes de mestres escondidos, vida, fôlego e lembranças do passado ficam espalhados pelo mundo.
- **Explorar antes muda a luta grande** (proposta): história, atalho ou aliado para quem explora. A região muda depois, sem ficar melhor nem pior; nada importante se perde e o jogo avisa antes da luta final.
- **Olhos** (proposta de detalhe): no começo, olhos vermelhos de sal, olheiras fundas e olhar parado. Depois, branco limpo, íris nítida e brilho vivo. A cor é sempre a mesma. Ele enxerga bem o tempo todo.
- **Única exceção de tela:** o pulso do coração na cena 1 e os pesadelos, que acontecem dormindo.
- **Corpo vivo:** treme no frio, protege o rosto do vento, manca ferido, passa a mão nas flores. Frio e fome mudam o jeito dele, mas não matam.
- **Mãos fazem tudo:** abrir porta, acender fogo, costurar, afiar; animações curtas e puláveis.
- **O mundo lembra** o que o jogador fez; som posicional; momentos calmos sem missão.
- **Modo Imersão** no menu: esconde toda a interface.

### Movimento com impulso
Pedido: impulso para correr e realismo ao correr, pular e esquivar. Números iniciais, a ajustar jogando.

- **Correr:** o corpo inclina, empurra o chão e ganha velocidade em cerca de 0,7 s; não sai correndo do nada. Andar 1,8 m/s, trote 4 m/s, corrida 6,5 m/s.
- **Parar e virar:** freia em cerca de 1 m; virada brusca finca o pé e joga o peso. Terreno muda o passo: lama, neve, ladeira, água rasa.
- **Pular:** usa a velocidade que já tem: cerca de 2,5 m parado ou andando, até 5 m correndo. Dobra o joelho ao cair; queda acima de 4 m vira rolamento.
- **Esquivar:** passo curto parado, mergulho ou rolamento correndo. A direção e o peso da armadura mudam o gesto.
- **Realista sem ser lento:** o personagem reage em até 0,1 s. Esquiva, defesa e golpe interrompem a corrida e a freada a qualquer momento.

### Aparar e contra-atacar
Pedido: oportunidade de aparar os golpes. O aparar já existia; o resto detalha.

- Apertar defender logo antes do golpe acertar (janela de 0,18 s). O inimigo mostra o golpe com o corpo e com som, sem texto na tela.
- **Aparou:** pausa curta, faísca, som de metal, e o inimigo fica aberto por 0,9 s. Golpe leve vira contra-ataque com 50% a mais de dano; golpe forte derruba os menores.
- Cada golpe de uma sequência pode ser aparado. Flechas também. Golpe com brilho vermelho não: é para esquivar.
- Errar o tempo vira bloqueio comum. Apertar sem parar não funciona: apertar de novo em menos de 0,35 s só bloqueia.
- Igual nas dificuldades Fácil e Normal.

### Som perto e longe
Pedido: dinâmica de som por distância.

- Cada som tem alcance próprio: sussurro 4 m, conversa 12 m, grito 40 m, martelo do ferreiro 60 m, corneta 400 m.
- Longe, o som perde os agudos e ganha eco. Parede e porta abafam; caverna, floresta e fiorde soam diferentes. O trovão chega depois do raio.
- Com fone, dá para saber a direção e a altura do som. Legendas podem mostrar quem fala e de que lado (opção).
- Chegando perto da feira, o jogador ouve primeiro o tambor, depois as vozes, depois as palavras.

### Dar atenção a quem chama
Pedido: quando um NPC chama ("fale comigo"), o personagem olha para ele.

- NPC com algo a dizer chama com voz e gesto: "Ei, você!", "Afogado!". Nunca com o nome verdadeiro.
- A até 6 m, o personagem vira os olhos, depois a cabeça e um pouco o ombro, por cerca de 2 s, e pode continuar andando. **A câmera não se mexe sozinha.**
- Se o jogador conversa, os dois ficam de frente e se olham nos olhos. Se ignora, o NPC reage uma vez e desiste.
- Prioridade do olhar: perigo, quem chama, Kári, lugar interessante. Em luta ou mirando, só o perigo.

### Boatos
Pedido: cada grande luta traz um reconhecimento, bom ou mau, mas ninguém da vila reconhece o herói; só correm boatos. Os detalhes são proposta.

- **Ninguém sabe que foi ele.** Não há festa para o herói, título nem agradecimento direto. Quem foi ajudado percebe a mudança na vida, não o autor.
- **Bom ou mau** conforme matar, poupar e como o jogador agiu na região. Mesmo um boato mau não faz a vila sofrer nem ficar hostil.
- No fim do jogo, o jogador ouve a própria história contada toda errada.
- **Cresce e erra:** cada boato começa perto da verdade e aumenta de boca em boca, em 3 versões ao longo dos dias.
- **Onde se ouve:** taverna, feira, poço, barcos, viajantes no acampamento, canções e brincadeiras de criança. Nunca em aviso na tela.
- **O jogador reage** se quiser: ficar calado, negar, rir ou aumentar a mentira, o que entra na versão seguinte.
- **Boato como mapa:** alguns escondem pista verdadeira de tesouro, bicho raro ou missão.
- Boatos falsos sobre o herói não revelam o nome "Halvard".

### Duração da campanha principal
- **Meta** (pedido): 25 a 50 horas **só de missões principais**, sem contar caça, guildas, pets, exploração e secundárias.
- **Alvo:** cerca de 33 horas, em 50 missões; divisão em "Os seis capítulos".
- **Dentro de um capítulo:** missões de tipos diferentes (conversa, caça, fuga, disfarce, cerco, festa, conserto), com momentos calmos entre as fortes.
- **Sem encher linguiça:** nenhuma missão principal pede juntar itens repetidos, andar por andar ou subir de nível para continuar. Se uma missão não tem ideia própria, ela sai, mesmo que a campanha encurte.
- **Medir jogando:** o tempo real de cada capítulo é anotado em testes. O capítulo 2 pronto diz quanto trabalho custa uma hora de jogo; só então a meta final é confirmada.
- **Etapa 1 continua curta** (45 a 60 minutos). As outras missões dos capítulos 1 e 2 entram na etapa 2, depois de a luta e a vila estarem aprovadas.

### Missões da etapa 1
1. **Sal na garganta** (principal): ajudar o menino que não anda; a pista de quem sabe construir algo para ele termina na porta do Salão.
2. **O que Orm compra** (secundária): trazer uma máscara de osso dos saqueadores. Vender a Orm abre o estoque proibido dele; mostrar ao ferreiro revela que vieram do clã de Hakon.
3. **Pele limpa** (Caçadores): abater um cervo sem estragar a pele; entregar à guilda abre contratos de caça; dar a uma família abre um banquete com receita e amigos novos.

### Pronto quando
- Um jogador novo termina a etapa em 45 a 60 minutos.
- Hrimgar é vencido sem dano injusto: todo golpe pode ser evitado.
- Tudo jogável só no controle e só no teclado/mouse.
- 60 fps em 1080p no PC do usuário, com ajuste automático de qualidade.
- Sair e voltar mantém o progresso e as consequências.

## 10. Técnica (decisões de Claude)

- Unreal 5.9 (instalada: 5.9.0), com o servidor MCP oficial, ainda experimental.
- C++ para sistemas (combate, atributos, missões, gravação, reputação); Blueprints para montagem; tabelas de dados para armas, armaduras, itens e missões.
- Gameplay Ability System para golpes e atributos; Enhanced Input; StateTree para IA; Niagara para efeitos; PCG para vegetação.
- Base de animação: Game Animation Sample, gratuito da Epic. Golpes de arma precisam de outra fonte; escolher antes de produzir o combate.
- Modelos: conteúdo gratuito cuja licença permita uso em jogo. Conferir preço e licença um a um; registrar em `docs/creditos.md`.
- Conteúdo baixado do Fab não vai para o GitHub; o repositório guarda código, dados e a lista do que instalar. Arquivos binários próprios usam Git LFS.
- Regras de jogo com testes automáticos; combate e visual verificados jogando no editor.

## 11. Riscos

| Risco | Resposta |
|---|---|
| O editor só existe no PC do usuário | Nada é declarado pronto sem compilar e rodar lá |
| Herói fiel ao desenho é o item visual mais difícil | Primeiro modelo aprovado por imagem antes de animar |
| Sem créditos de voz e 3D em 22/12/2026 | Legendas e modelos gratuitos até a renovação |
| Vila cheia pesa no processador | Moradores distantes simplificados; o limite sai de medição no PC do usuário |
| Virar "mais um jogo viking" | O que é só nosso: um construtor de barcos sem memória, o corvo que sabe tudo, a caravana e o segredo do filho |
| Escopo enorme | Cada etapa fecha jogável antes da próxima |
