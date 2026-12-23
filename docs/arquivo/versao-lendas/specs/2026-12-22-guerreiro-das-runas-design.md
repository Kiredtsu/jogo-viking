# O Guerreiro das Runas: design

Status: **direção mudada em 23/12/2026 para "real, com lendas"**, aprovada pelo usuário. A versão de fantasia está guardada em `docs/arquivo/versao-fantasia/`. "Pedido" marca o que foi pedido; "Proposta" marca o que foi preenchido por Claude e pode ser trocado. Os detalhes novos desta mudança são proposta até o usuário aprovar.

## 1. Intenção

Pedido: RPG de ação viking **real, sem fantasia**, em mundo aberto natural e bonito, em Unreal Engine 5, só para PC (teclado/mouse e controle). Combate com peso inspirado em God of War; variedade de combate e movimento inspirada em Crimson Desert; mundo vivo e ritmo inspirados em Red Dead Redemption 2; oito inimigos lendários com um ponto fraco; escolhas com consequência; cutscenes cinematográficas.

**A regra do mundo: real, com lendas**
- Nada sobrenatural acontece na tela: sem monstro, magia, poder, povo fantástico ou morto que anda.
- As pessoas **acreditam** em deuses, draugr e espíritos, como os vikings acreditavam. O jogo mostra a crença com respeito e não zomba dela.
- As oito lendas são sete pessoas e uma loba, com fama aumentada por boatos. Descobrir quem são é parte da diversão.
- **Sem farol:** a Escandinávia viking não tinha torres de farol. Usam-se fogueiras de sinal no alto da costa e pilhas de pedra como marcos. Atrair navios com fogo falso é invenção da nossa história, mas possível na época.
- **Uma única pergunta fica sem resposta:** a voz que o herói ouve no mar. Pode ser trauma, febre ou o mar. Ninguém no jogo, nem no menu, responde.

Pedido: o sombrio fica na história e na natureza. As vilas são normais, vivas e movimentadas, e nunca pagam o preço das escolhas do jogador.

**O jogo falha se:** o combate não tiver peso; os chefes forem injustos; o mapa for grande e vazio; as vozes soarem robóticas; algo mágico aparecer sem explicação possível.

**Fora do escopo:** fantasia, celular, toque, multiplayer. Referências servem para ritmo e pose; nada é copiado de outros jogos.

## 2. Abordagens

| Opção | Troca | Decisão |
|---|---|---|
| Navegador (Three.js) | Reaproveita o protótipo; não chega ao realismo pedido | Recusada |
| Godot | Leve; menos recursos prontos de mundo e animação | Recusada |
| **Unreal Engine 5** | Mais realista; exige o PC do usuário para compilar e testar | **Escolhida** |

O protótipo atual fica como referência de cores, golpes e ritmo. O código dele não é reaproveitado.

## 3. História

Pedido: o guerreiro **foi enganado**, não é culpado. Cada lenda vencida devolve um pedaço da vida dele, ajuda alguém e abre conteúdo novo no mundo. O que segue é proposta.

### Prólogo: "Afogado"
1. Tela preta, água. Uma voz de mulher: *"Você ainda está quente. Que desperdício."*
2. Um navio de escravos afunda na tempestade. O herói acorda dentro da água, afundando, com uma corda cortada no pulso e a mão direita dormente. Nada até a superfície. Não lembra o próprio nome.
3. Antes de apagar, vê **oito fogos** acesos no alto da costa. Eles se apagam, um por um.
4. Chega à praia de areia preta (tutorial de combate). Homens fantasiados de mortos saem da espuma para saquear o naufrágio. Um corvo com argola de bronze na perna o observa.
5. O corvo o leva por uma trilha até **Kári**, que espera ali em toda tempestade há dez anos: *"Dez anos. Você demorou."*
6. Chega a Skarnvik em dia de feira: gente, música, cheiro de peixe e pão. É o primeiro lugar quente do jogo.

Referência: `docs/referencias/prologo-cenario.png` (clima, cor e lugar; ignorar os elementos mágicos).

### O herói (proposta)
- Filho de um construtor de barcos de Skarnvik. Aprendeu a entalhar runas em cascos para proteger quem saía ao mar; daí o título "Guerreiro das Runas". As runas são escrita e fé, não poder.
- Não queria a guerra. Foi porque os amigos foram, e prometeu às famílias trazer todos de volta. Virou capitão de 12 homens e mulheres, com Kári como braço direito.
- Há dez anos, na volta para casa, a nau seguiu uma fogueira de sinal na tempestade e quebrou nas pedras. Quase todos morreram. Ele foi achado vivo, com uma pancada na cabeça, e vendido como escravo de remo para longe.
- Remou dez anos sem saber quem era: daí a magreza, a mão ferida e as costas marcadas. O navio que o trazia passa perto de casa e afunda no mesmo lugar, pelo mesmo truque.
- Personalidade: fala pouco, humor seco, gentil com crianças e animais, teimoso, carrega culpa por algo que não fez.
- Arco: começa querendo vingança, passa a querer a verdade, termina escolhendo quem vai ser.
- **Nome: Halvard** (escolhido pelo usuário). A vila o chama de "Afogado". O nome volta em pedaços e só é dito inteiro no fim.
- **Como o nome volta:** Kári quase o diz e se cala, porque dizer o nome em voz alta pode matá-lo; a mulher do cais canta uma cantiga sobre "Hal"; as runas do casco mostram só o final; um velho o chama pelo nome do pai.
- **Regra:** até lá, menus, legendas e falas usam "Afogado". "Halvard" não pode aparecer na interface, no nome da gravação nem nas conquistas antes da hora. Quem fala do capitão desaparecido diz só "o Capitão".

### A verdade, revelada aos poucos
- **Ranveig, a Mãe da Maré**, é curandeira e líder dos **Filhos da Maré**. Acolhe o herói nos primeiros dias, cuida da mão dele e conta uma história: oito pessoas traíram a tripulação e roubaram a vida dele. Ele acredita.
- A verdade: foi **ela** quem acendeu o fogo falso. Perdeu três filhos no mar em um inverno de fome e passou a crer que o mar só poupa a costa se receber um navio. Acredita que salva todo mundo.
- Os oito sabiam. Uns ajudaram, uns viram, uns tiveram medo. Cada um guardou uma prova e jurou silêncio. Ela usa o herói para calar os oito.
- A traição aparece na metade do jogo, quando ele reconhece o lugar das fogueiras. Dali em diante o jogador escolhe sabendo a verdade.
- **Skarnvik não sabe de nada** e não tem culpa.
- **A voz do mar** às vezes parece a de Ranveig, às vezes a da mãe dele, e às vezes fala quando não há ninguém. Fica sem resposta.

### Kári e o corvo
Pedido: anão, baixo e gordinho, viking, engraçado, com voz de cientista maluco, em trapos no início, sequelas de guerra; o corvo ajuda no jogo. A adaptação para o mundo real é proposta.

- **Kári é um homem vivo.** Sobreviveu ao naufrágio e procura o amigo na praia em toda tempestade. Cuidou do corvo de Halvard durante esses dez anos.
- **Não sabe** que Halvard tem um filho. Lembra só de uma moça, naquele inverno.
- Uns 45 anos, cerca de 1,40 m, barriga grande, braços fortes. Engraçado no jeito de falar, nunca por causa do corpo; é um veterano respeitado.
- **Visual viking, sem nada de pirata** (decisão do usuário: não há piratas no jogo): barba grisalha em duas tranças com argolas, gorro de lã e pele, túnica remendada, calça larga enrolada com faixas, penas de corvo na gola, machado no cinto.
- **Sequelas:** falta a mão esquerda e parte do braço (capa de couro no lugar, onde ele prende um escudo pequeno); tala na perna esquerda, por isso manca; cicatrizes do queixo à orelha e na barriga.
- **Argola de bronze** igual no braço dele e na perna do corvo. **Tatuagem da tripulação:** o mesmo navio no peito de Halvard e na barriga de Kári.
- **O corvo** (pedido: um pet guia comum, como um melhor amigo): um corvo de verdade, sem nada de mágico. Não fala, não vira gente, não entende tudo.
  - Halvard o criou desde filhote. Corvos vivem muito e lembram rostos: **é o primeiro a reconhecê-lo**, quando nem ele sabe quem é.
  - **Guia:** voa até o caminho certo, pousa e espera olhando para trás. Substitui boa parte dos marcadores na tela.
  - **Amigo:** dorme no ombro, traz presentes brilhantes, rouba comida, brinca, fica bravo e fica triste. Carinho, comida e conversa aumentam o vínculo; ele nunca vai embora de vez.
  - Imita sons: a risada de Kári, o martelo do ferreiro, um assobio. Pode aprender uma ou duas palavras, como corvos de verdade.
  - Pode se assustar e se ferir de leve, mas nunca morre.
  - Está sempre com o jogador e não ocupa o lugar do pet. Nome: a escolher pelo usuário; até lá, "o corvo".
- **Silêncio perto do mar:** Kári fica quieto e escondido perto do cais e da praia, porque os Filhos da Maré procuram sobreviventes. O jogador percebe antes de entender.
- **O que ele esconde:** foi ele quem gritou para seguir a luz naquela noite.
- **Exploração:** o corvo voa até o objetivo, marca caça e inimigos e acha coisas brilhantes. Kári conhece trilhas, abre portas que pedem duas pessoas e conta histórias.
- **Combate:** o corvo distrai um inimigo, com tempo de recarga. Kári luta ao lado em missões da história e, com confiança alta, quando chamado: machado, escudo e golpes em dupla.
- **Vila:** o corvo rouba chaves e objetos pequenos.
- **Confiança:** muda com as escolhas. Matar por vingança o afasta; buscar a verdade o aproxima.
- Entrada dele em luta, dificuldade e piadas: ver "As oito lendas".
- **Produção:** esqueleto e animações próprios. As armaduras de Halvard não servem nele. `docs/referencias/kari.png` vale só para rosto, corpo e barba; precisa de imagem nova sem bandana, calça listrada e gancho.
- **Roupas:** Trapos (início), Roupa da Vila (amizade com Skarnvik), Casaco de Penas (confiança alta), Veterano de Guerra (missão da antiga tripulação), Marinheiro (campanha do mar). Só aparência; as sequelas continuam em todas.

### A égua
Pedido: o cavalo tem história e missão. O resto é proposta.

- **Hríma**, égua cinzenta com uma orelha rasgada, que era de Kári antes da guerra e ficou solta nas montanhas. O jogador pode trocar o nome.
- **Missão "A que não se afogou"** (etapa 2): rastros na neve, um bando de lobos, e uma égua que não deixa ninguém chegar perto. Conquista por paciência: parar, esperar, oferecer comida, tocar. Forçar atrasa.
- **Segunda parte:** ela se recusa a passar por uma praia. Seguir até lá revela onde os companheiros foram enterrados em segredo.
- **Terceira parte:** corrida ao lado do Rei sem Sepultura antes da luta montada da lenda 7.
- Vínculo em 4 níveis: vem ao assobio, fica calma perto de lobos, empina e dá coice, pula obstáculos maiores.
- Escovar, alimentar, selas e tranças. Pode se ferir e precisar de cuidado, mas nunca morre de vez.

### As oito lendas
Substituem os colossos. São sete pessoas e uma loba. A fama é enorme, e a verdade é humana.

| # | Lenda | O que o povo conta | O que é de verdade | Lugar | Abertura decisiva |
|---|---|---|---|---|---|
| 1 | **Hrimgar**, o gigante de cinza | Carrega um templo nas costas | Construtor de templos de 2,10 m, coberto de cinza, que salvou as vigas do último templo queimado | Salão Soterrado | A nuca, quando o martelo prende no chão |
| 2 | **Skadvarg**, a loba de gelo | Tem galhada e sopra neve | Loba branca enorme, líder de um bando, criada por uma menina | Bosque Partido | O salto depois do uivo |
| 3 | **Jorunn**, a serpente do porto | Engole navios | Chefe viking que canta para os remadores, com um navio de proa de serpente | Baía das Fogueiras | O leme, quando o navio vira de lado |
| 4 | **Os Gêmeos Ymrsson** | Um corpo e duas vontades | Dois irmãos que lutam costas com costas | Ponte dos Enforcados | Quando os dois discutem e se separam |
| 5 | **Eldmóðir**, a mãe do fogo | O sangue dela é metal | Ferreira das armas da guerra, de armadura quente e óleo em chamas | Forja sem Fogo | A armadura, quando a chuva a racha |
| 6 | **Hrafnkell**, a torre de corvos | Vira mil corvos | Arqueiro cego de um olho, que cria corvos no alto de um penhasco | Mirante Cego | O único corvo branco mostra onde ele está |
| 7 | **O Rei sem Sepultura** | Morreu e não caiu | Rei velho e montado, com os últimos guardas | Cemitério dos Navios | O sol baixo nos olhos dele, ao entardecer |
| 8 | **O Capitão** | O herói que voltou da guerra | Um homem que vive com o nome e a armadura de Halvard | Fortaleza da Maré | O golpe que o jogador menos usou |

| # | O que devolve a Halvard | Quem é ajudado | O que abre no mundo |
|---|---|---|---|
| 1 | O bracelete dele; a mão recupera a força | O menino que não anda | Hrimgar ou os desenhos dele dão ao menino um carrinho e apoios; ele vira aprendiz do ferreiro. Festa do Fogo |
| 2 | O colar da mãe; o olhar volta a ter vida | Curandeira cega | Remédios raros; Grande Caçada |
| 3 | A canção da tripulação; ele volta a cantar | Cantor que parou de falar | Taverna com música; corrida de barcos |
| 4 | A faca do pai; anda de cabeça erguida | Irmãos rivais | Arena de duelos |
| 5 | A chave da casa dele; recupera a saúde | Vila com febre | Forja lendária |
| 6 | O diário do navio; as memórias | Velha que esqueceu a filha | Correio de corvos; contratos raros |
| 7 | A lista dos mortos; a paz | O filho do jarl | Estábulo real; torneio |
| 8 | O nome | O próprio impostor, se for poupado | Define o final |

**Por que cada um se calou**

| Lenda | Culpa ou medo |
|---|---|
| Hrimgar | Construiu a torre de madeira das fogueiras falsas sem saber para quê; queimou o próprio templo de vergonha |
| Skadvarg | Não tem culpa. A menina que a criou viu tudo e sumiu; a loba guarda a cabana e o colar |
| Jorunn | Comprava a carga dos naufrágios |
| Gêmeos Ymrsson | Um quis contar, o outro o impediu; brigam por isso até hoje |
| Eldmóðir | Fez as correntes dos escravos; perdeu os filhos na guerra e parou de perguntar |
| Hrafnkell | Vigia da costa; viu a luz errada e não avisou |
| Rei sem Sepultura | Recebia parte do dinheiro; quer enterrar cada morto antes de morrer |
| O Capitão | Eirik, o último filho vivo de Ranveig. Ela lhe deu o nome de outro homem para o povo ter um herói |

- A vila acredita que o Capitão voltou da guerra há nove anos, com o rosto queimado, e vive longe. Por isso ninguém reconhece Halvard de verdade: o lugar dele já está ocupado.
- Antes da luta, só pistas no cenário e na vila. Depois, cena curta com quem a pessoa era.

**Lutas** (aprovado; adaptado): um ponto fraco e nenhuma barra de vida, em três atos.
1. **Entender:** parece invencível; observar, sobreviver e achar o truque.
2. **Alcançar:** o truque muda o cenário inteiro.
3. **O golpe:** o som some, só o coração; poucos segundos para acertar. Errar empurra longe e a luta segue.

| Lenda | Grande momento |
|---|---|
| Hrimgar | O salão pega fogo e desaba em volta dos dois; as vigas que ele derruba viram caminho |
| Skadvarg | Nevasca cega; achar pelo uivo, a galope na Hríma, com o bando em volta |
| Jorunn | Navio contra navio no redemoinho, depois duelo no barco inclinado |
| Gêmeos Ymrsson | Ponte de corda que arrebenta aos poucos |
| Eldmóðir | Segurar a luta até a tempestade chegar e apagar a forja |
| Hrafnkell | Escalar o penhasco sob flechas, com centenas de corvos em volta |
| Rei sem Sepultura | Carga a cavalo contra a guarda, até o sol baixar |
| O Capitão | Luta com os golpes do jogador; perde para o menos usado |

- Um acerto decide; o Rei e o Capitão pedem **três**, mudando a cada um.
- Todo ataque avisa e pode ser evitado. Morrer devolve à porta da luta em segundos.
- Hrimgar é o teste: se não impressionar, o formato é ajustado antes dos outros.
- `docs/referencias/colosso-1-hrimgar.png` vale só como inspiração de cinza, barba e martelo; ele precisa de desenho novo em tamanho humano.

**Dificuldade** (pedido): duas opções, trocáveis a qualquer momento, sem perder recompensa, história ou final.

| | Fácil | Normal (é a difícil) |
|---|---|---|
| Luta | **Igual**: Halvard aguenta 2 ou 3 golpes; mesmos avisos e mesmo tempo para o golpe final | **Igual** |
| Kári | Faz **piadas** e ajuda: distrai, explica o truque | **Elogia** e ajuda: distrai, sem contar o truque |
| Abertura | Destacada quando aparece | Só destacada com o Sopro Parado |

- Pedido do usuário: a vantagem na luta é a mesma nas duas; só mudam as dicas e o jeito de Kári.
- Vencer uma lenda sem levar golpe deixa Kári sem palavras por alguns segundos; depois, só: "...Certo."
- Piadas são carinhosas, nunca humilham, e param nos momentos tristes. Elogios reagem ao que o jogador fez (aparar, esquivar no último instante, voltar depois de perder).
- Frases variadas, sem repetir a mesma na mesma luta. Perto do mar, Kári continua calado, e só o corvo ajuda.
- Texto no menu: "Normal. (É difícil. Kári avisou.)"

### Matar ou poupar
Pedido: as duas opções existem, e a consequência é expansão, não castigo.

- **Matar:** a verdade daquela pessoa fica incompleta. Abre um golpe agressivo, a armadura dela e um evento.
- **Poupar:** mais difícil, pede desarmar sem o golpe final. A pessoa conta o que sabe e pode reaparecer. Abre um golpe de defesa, outra versão da armadura e outro evento.
- **Skadvarg** é poupada quando o jogador baixa a arma e devolve o que a menina deixou; ela leva o bando para o norte.
- Os dois caminhos têm valor igual. O que muda é o jeito de lutar, a relação com Kári, as falas, os boatos e o final.

### Finais
Os três começam depois do Capitão, diante de Ranveig.
- **Sangue:** ele se vinga. Skarnvik continua bem e nunca sabe o motivo. Ele vira mais uma lenda, contada errado, e parte para o mar.
- **O Nono Juramento:** ele perdoa e se cala. Fica na vila com um nome novo, e os Filhos da Maré acabam em silêncio.
- **O Nome:** com provas e testemunhas poupadas, conta a verdade na assembleia. Ranveig é julgada, e Kári diz o nome dele inteiro diante de todos.

Depois do final, o mundo continua aberto para explorar.

### Cutscenes
Pedido: elaboradas, cinematográficas e detalhadas.

- Em tempo real no motor (Sequencer), com a roupa e a arma que o jogador estiver usando; transição sem corte para o jogo.
- Linguagem: lente longa em conversa, câmera baixa nas lendas, planos longos na mão, luz como narrativa, silêncio antes do impacto.
- Pausar, pular e rever no menu; legendas sempre disponíveis.
- **Prólogo gravado como filme** (aprovado): as cenas principais do prólogo são renderizadas antes, em qualidade máxima (Movie Render Queue), porque a roupa é sempre Trapos. É a exceção à regra do tempo real; as demais cenas continuam no motor, com a roupa do jogador. A passagem do vídeo para o jogo deve casar câmera, luz e pose, sem corte visível.
- **Estilo de cinema** (pedido): tela larga com faixas, fundo desfocado, closes, movimentos lentos, atuação no olhar e na respiração, música própria.
- **Primeira cena a produzir** (aprovado): Halvard acordando dentro da água, afundando, 85 segundos. Começa pelos olhos dele, com a tela pulsando como a visão de alguém desacordado (ideia do usuário); o pulso é o coração dele. Serve de padrão de qualidade para as outras. Legendas até haver vozes. Roteiro (versão real, aguardando aprovação): `docs/roteiros/cena-01-acordar.md`.
- **Cena 2, a praia na tempestade:** roteiro (versão real, aguardando aprovação) em `docs/roteiros/cena-02-praia.md`.
- **Cena 3, a chegada em Skarnvik:** roteiro (versão real, aguardando aprovação) em `docs/roteiros/cena-03-skarnvik.md`.
- **Etapa 1:** o acordar na água; a praia e o reencontro com Kári; a chegada na feira; a revelação de Hrimgar; matar ou poupar (duas versões); o bracelete que volta. Cerca de 8 minutos.

## 4. Personagem

- Fiel ao desenho: elmo de máscara com dois chifres, ombreira de placa rasgada no ombro direito e pele no esquerdo, túnica rasgada sem mangas, abdômen exposto com runas tatuadas, cinto de medalhões, saia de tecido em camadas, braçadeiras de placa afiada, perneiras trançadas com pele, contas e medalhão pendurados.
- **Sem capa.**
- Referências: `docs/referencias/halvard-desenho-original.png` (manda em caso de dúvida) e `docs/referencias/halvard.png` (volume, costas e cores; a mão de água não vale mais). O modelo antigo não é reaproveitado; as tiras em X no peito saem.
- **Cabelo** (pedido): castanho escuro, longo, com tranças gastas.
- **Corpo** (pedido): porte médio, mas começa extremamente desnutrido. Evolução proposta:

| Momento | Aparência | Movimento |
|---|---|---|
| Início | Costelas, clavículas e coluna marcadas; pele pálida; roupa larga, cinto no último furo | Anda normal, sem se apoiar; só a respiração é mais pesada |
| Lendas 1 e 2 | Menos pálido, braços ganham forma | Anda normal; respiração tranquila |
| Lendas 3 a 5 | Magro e definido, como no desenho | Golpes com mais impacto visual |
| Lendas 6 a 8 | Porte médio, saudável, cicatrizes | Passo seguro, ombros abertos |

  - Muda só a aparência e a animação; força, vida e resposta aos comandos nunca parecem punição.
  - Comer bem e descansar melhora cor e postura ao longo da história. Moradores comentam e oferecem comida.
  - Um só modelo com formas mescláveis; as 125 peças de armadura precisam acompanhar do mais magro ao médio.
- **Rosto** (pedido): **visível desde o início**, porque alguém pode se lembrar dele. Elmo é opcional e pode ser escondido no menu. Sugestão: cerca de 38 anos, barba castanha curta, olhos cinza-azulados, olhar cansado e gentil.
  - **Ser reconhecido** (proposta): cerca de 8 pessoas no mundo reagem ao rosto sem elmo. Uma viúva para no meio da feira; um velho o abraça por engano; um rival fica pálido; uma criança viu o rosto em um entalhe. Cada encontro abre uma lembrança ou missão. De elmo, a cena espera outra ocasião.
  - Ninguém passa da dúvida: para a vila, o Capitão já voltou. Quem reconhece de verdade tem motivo para se calar.
- **Tatuagens** (pedido: vikings, nórdicas). Traço preto gasto, com runas, nós, serpentes, lobos, corvos e navios.
  - Início: antebraço esquerdo com o guerreiro e o círculo rúnico do desenho do usuário; peito com o navio da tripulação; costas com a árvore; pescoço e mãos com runas.
  - Cada lenda acrescenta uma, contada em uma cena curta. Matar deixa traço preto; poupar deixa traço azul.
  - Tatuadora em Skarnvik: escolher lugar, desenho e desgaste. Só aparência.
  - Conferir cada símbolo e não usar os apropriados por grupos de ódio.
- **Mão direita:** inteira, mas dormente, com marcas de corda e uma faixa de linho. Treme no começo e melhora com a história; nunca atrapalha os comandos. Substitui a mão de água.
- **Costas:** cicatrizes de dez anos de remo, sem exagero.
- Movimento: motion matching (partidas, freadas, giros, encostas), IK de pés, tecido e contas com física.
- **Estilos** (proposta; substituem as classes, porque a magia saiu): **Peso** (âncora, aparar, fúria), **Lâmina** (rápido, contra-ataque) e **Caça** (arco, armadilha, silêncio). O jogador mistura na árvore de habilidades, sem escolher no começo.

## 5. Combate

- Golpe leve, forte e carregado; aparar no tempo certo; esquiva; atordoar e finalizar; mirar alvo.
- Peso: pausa no impacto, tremor direcional, reação do inimigo pelo lado do golpe.
- Dificuldade justa: todo ataque tem aviso visual e sonoro. Duas dificuldades (Fácil e Normal, ver "As oito lendas") e assistências.
- Variedade: chutes, agarrões, arremessos, golpes de corrida e de queda, contra-ataques, finalizações diferentes por arma e inimigo, e uso do cenário (empurrar contra parede, fogueira, penhasco).
- Inimigos em grupo se coordenam, recuam, chamam ajuda e reagem ao medo.
- Lendas: cenário que muda e quebra, três atos, uma abertura a descobrir.
- **Inimigos comuns** (sem monstros): falsos draugr (Filhos da Maré fantasiados de afogados), saqueadores, guerreiros de clãs rivais, guardas do Rei, lobos, urso e javali. Medo, dor e rendição fazem parte: quem se rende pode ser poupado.
- Sangue e ferimentos realistas, com opção de reduzir.

### Armas
Trocam de forma no meio do combo, sempre de um jeito possível no mundo real. As demais surgem ao longo da história.

`docs/referencias/armas.png` vale só para as silhuetas da Âncora e do arco; precisa de versão nova.

| Arma | Formas | Diferencial |
|---|---|---|
| **Âncora do Afogado** | Cabo curto, como martelo / solta na corrente | Puxa inimigos e a si mesmo |
| **Costela** | Arco de chifre / duas facas longas na bainha do arco | Dispara e saca as facas na esquiva |
| **Língua do Mar** | Lança de baleeiro / arpão com corda | Alcance; prende e puxa |
| **Machado e Escudo** | Escudo na mão / escudo nas costas, machado em duas mãos | Melhor para aparar |

**Guardar e tirar** (aprovado: automático e também por botão)
- Automático: tira quando um inimigo percebe Halvard ou quando o jogador ataca; guarda cerca de 5 s depois do perigo e para escalar, nadar, montar ou conversar.
- O botão manda mais que o automático: arma tirada por botão fica na mão até guardar ou até uma ação que exija mãos livres; arma guardada por botão só volta ao atacar ou defender.
- Na vila não tira sozinho, salvo ataque real. O automático pode ser desligado nas opções.

**Onde ficam no corpo** (proposta), sempre visíveis:

| Arma | Lugar |
|---|---|
| Âncora do Afogado | Costas, na diagonal, corrente enrolada no tronco; faz barulho ao correr e assusta a caça |
| Costela | Arco atrás do quadril; lâminas dos dois lados do cinto |
| Língua do Mar | Costas, corda no ombro |
| Machado e Escudo | Machado no cinto, escudo nas costas |
| Arco de caça | Costas, com a aljava |

- Encaixes ajustados por armadura, para não atravessar galhada, dragão ou peles.
- Quantidade carregada (aprovado): **duas armas por vez**. As demais ficam na sela da Hríma, no baú de casa ou no acampamento, onde se faz a troca. O arco de caça conta como arma.

**Focar no alvo:** câmera e golpes seguem o inimigo; mouse ou analógico direito para o lado troca; se o alvo morre, passa ao próximo ou solta; nas lendas, foca a abertura quando aparece.

**Mirar para atirar** (proposta): com arma de longe na mão, o botão de defender vira mira e o golpe leve dispara. Câmera no ombro com ponto central; segurar o disparo puxa mais a corda; flecha cai com a distância e sofre vento leve; funciona andando devagar, agachado e montado; combina com Sopro Parado; ajuda leve no controle, desligável. Com arco na mão não há bloqueio, só esquiva.

**Os dois arcos** (aprovado)

| | Arco de caça | Costela |
|---|---|---|
| Tipo | Madeira, comum, desde o começo | Chifre e tendão, raro, na etapa 2 |
| Flechas | Pontas finas: fabricar, comprar ou recolher | Pontas pesadas: poucas, e gastam mais fôlego |
| Uso | Caça: silencioso, preserva a pele | Luta: forte, barulhento, estraga a pele |

### Controles
Poucos botões; o resto vem de contexto e de segurar.

| Ação | Teclado e mouse | Controle (Xbox) |
|---|---|---|
| Mover, câmera | WASD, mouse | Analógicos |
| Leve / forte (segurar carrega) | Botão esq. / Ctrl + botão esq. | RB / RT |
| Defender, aparar | Botão dir. | LB |
| Pular | Espaço | A |
| Esquivar (segurar corre) | Shift | B |
| Mudar forma da arma | Q | Y |
| Interagir, escalar, finalizar | E | A, quando houver algo por perto; senão pula |
| Roda: armas e remédios | Tab (segurar) | LT (segurar) |
| Usar item rápido | R | X |
| Sopro Parado | V | L3 |
| Fúria | T | L3 + R3 |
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
  - Cresce com o jogo: cômodos, móveis, lembrança de cada lenda, estábulo, cama de Kári e poleiro do corvo.
  - Moradores visitam, trazem presentes e convites para eventos.
  - Longe de casa: acampamento com fogueira e abrigos de viajante marcados por pedras de runas também permitem descansar e salvar; não dá para salvar em combate.
- **Mercante:** Orm Dente-Podre, só à noite, em becos. Compra máscaras de falso draugr, relíquias e remédios. Paga bem e nunca explica para quem revende.
- **Facções:** Jarlado (ordem), Guilda dos Caçadores (ofício), Filhos da Maré (seguidores de Ranveig; muitos são gente boa enganada). Reputação muda preços, falas, acessos e quem ataca você.
- **Armaduras:** 25 estilos × 5 partes (cabeça, tronco, braços, cintura, pernas) = 125 peças, que podem ser misturadas. Definidas por tabela de dados.

  | Peso | Estilos |
  |---|---|
  | Leve | Trapos do Afogado (inicial), Caçador, Pescador, Corvo, Raposa Branca, Musgo, Andarilho, Couro Vermelho, Völva |
  | Média | Guarda de Skarnvik, Lobo, Velas Negras, Capitão (a antiga de Halvard), Povo do Gelo, Casca, Javali Cicatriz, Escama de Jorunn |
  | Pesada | Mineiro, Pedreiro, Urso, Jarl, Cinza de Hrimgar, Forja de Eldmóðir, Rei sem Sepultura, Loba Branca |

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
  | Lobo | Cabeça de lobo, tiras no peito, saia de pele | Peito, braços, costas | Fúria enche mais rápido |
  | Velas Negras | Meia couraça, meio escudo, vela rasgada | Meio peito, braços | Fôlego na água e no barco |
  | Capitão | Placas de couro, proa de dragão, medalhão | Meio peito, braços | Quem o conheceu reage |
  | Povo do Gelo | Pele de rena clara, madeira curvada, fio de prata | Ombros, laterais | Frio e escalada no gelo |
  | Casca | Casca de árvore nas costas, raízes trançadas no braço | Peito, costas | Armadilhas prendem por mais tempo |
  | Javali Cicatriz | Presas no ombro, crina nas costas, couro costurado | Braços, abdômen | Investida derruba |
  | Escama de Jorunn | Lâminas de bronze em espiral, como serpente | Lado oposto inteiro | Equilíbrio no barco; nada melhor |
  | Mineiro | Placas geométricas, lamparina no peito | Braços | Luz própria; aparar atordoa mais |
  | Pedreiro | Ferro bruto e couro grosso amarrados com corrente | Meio peito | Não cai com golpes leves |
  | Urso | Pele de urso sobre malha, garras de ferro | Um braço | Mais vida |
  | Jarl | Aço e bronze completos, túnica azul | Só rosto | Defesa equilibrada |
  | Cinza de Hrimgar | Ferro queimado e vigas entalhadas | Abdômen | Resiste a fogo |
  | Forja de Eldmóðir | Placas escurecidas com bordas de cobre | Peito, um braço | Arma perde menos o fio |
  | Rei sem Sepultura | Coroa partida, aço antigo, manto curto de pele | Costas | Luta montada mais forte |
  | Loba Branca | Aço claro, pele de lobo branca, presas | Um braço | Lobos demoram a atacar |
  - **Sem elementos mágicos:** os efeitos são de material, peso, som e fama. Crescem com 2, 4 e 5 peças do estilo.
  - **Peso:** leve esquiva mais longe; média equilibra; pesada resiste a ser interrompida. Nenhum é o melhor.
  - **Aprimorar**, 5 níveis por peça: 1 a 3 no ferreiro com couro, metal e moeda; 4 com material raro da região; 5 com lembrança de uma lenda. Cada nível muda o visual.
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
| Lendas | Uma lembrança única cada | Nunca se perde |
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
| Falsos draugr | Filhos da Maré fantasiados, para afastar curiosos da costa | Inimigo comum da etapa 1 |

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

### Mar: "A Rota dos que Não Voltaram"
Pedido: missões debaixo d'água, desafios do mar, travessias, ilhas, história própria com a liberdade de Assassin's Creed Black Flag. O Kraken serve só para um susto e uma guerra. O resto é proposta, adaptado ao mundo real.

**História.** O guerreiro acha, encalhado em uma gruta, o casco da nau que quebrou há dez anos, com o nome apagado pela água, e a reconstrói. Debaixo de uma tábua do fundo há um mapa com sete ilhas, na letra dele mesmo. Era a rota que ele planejava fazer depois da guerra, e ele não lembra. Cada ilha tem uma página do diário de bordo.

| Capítulo | Missão | O que acontece |
|---|---|---|
| 1 | **Madeira Molhada** | Mergulhar no naufrágio, recuperar a quilha, refazer o barco |
| 2 | **Gente sem Porto** | Reunir a tripulação: timoneira cega que navega pelo som, carpinteiro medroso, cozinheira que já fugiu de três jarls, **Nandinho**, o menino clandestino (nome escolhido pelo usuário) |
| 3 | **Ilha do Sino** | Um sino toca debaixo d'água: é um mosteiro engolido pela maré, que aparece na maré baixa. Nas ruínas vive a freira. Primeira missão grande de mergulho |
| 4 | **O Susto** | Noite calma, mar parado. As gaivotas somem. Algo passa por baixo do barco e leva só a lanterna. Sem luta |
| 5 | **Ilha do Sal** | Náufragos que perderam a conta dos anos e juram ter chegado ontem |
| 6 | **As Velas Negras** | O clã de Hakon Meia-Maré, de velas negras, disputa o mapa: perseguição, abordagem, duelo |
| 7 | **A Guerra do Kraken** | O "Kraken" de Hakon: um navio enorme que arrasta correntes e ganchos por baixo da água e puxa os outros. Inimigos dele se unem por uma noite, na tempestade |
| 8 | **Última Página** | A ilha que não está no mapa: ali vivem os sobreviventes que foram vendidos com ele. A última página diz só: "Para o pequeno." |

**Nandinho, o guardião do barco** (aprovado; nome, roupa e função são pedidos do usuário)
- Menino de **11 anos** (pedido), achado dormindo debaixo das peles, entre os barris de maçã, depois que a comida do barco começa a sumir e todos culpam Kári.
- **Roupa** (aprovado): **viking selvagem, limpo e muito bem-feito**, no tamanho dele: colete de couro costurado à mão, manto e saia de pele de lobo, túnica azul com barra bordada, colar de dentes, broches e disco de sol em bronze polido, cinto com runas, botas de pele e pintura azul no rosto. **Só a roupa**: sem escudo, corneta ou elmo à mostra. É a mais caprichada da tripulação; ele cuida dela todo dia e reclama se alguém encosta.
- **Aparência** (pedido): criança magra, sem barba, cabelo bagunçado, corpo inteiro, sem ferimento nem peça faltando. Detalhes propostos: pele morena, cachos escuros com uma trança fina e olhos castanhos. Referência: `docs/referencias/nandinho.png`.
- **Função** (pedido): cuida do barco quando Halvard não está. O barco fica seguro: ninguém rouba nem danifica.
- **Na volta** ele faz um relatório muito sério: o que aconteceu, quem passou, o que pescou. O casco volta um pouco consertado, e às vezes há um peixe, um item achado ou um boato que abre missão.
- **Do barco, chamado ao longe:** Halvard toca uma corneta, e a tripulação traz o barco até o cais mais próximo.
- Vem de uma terra quente do outro lado do mar, acha a neve um absurdo e procura o irmão de criação, que fez a roupa para ele.
- Desenha no mapa os lugares visitados. Briga por comida com Kári, e os dois são grudados.
- **Nunca morre, nem se machuca, nem luta.** Em batalha, esconde-se debaixo das peles, no fundo do barco, com o corvo.

**A história de Nandinho: "Conta até cem"** (pedido: uma história para o menino; ele tem 11 anos e **o pai dele é Halvard**, com suspense muito grande; ele **nunca conheceu o pai, a mãe o abandonou, e ele nunca soube quem era o pai**; **só a freira sabe de tudo**. O resto é proposta)

*A verdade*
- Na guerra, o navio de Halvard passou um inverno no oeste da Ibéria, costa aonde os vikings chegaram de verdade. Ali ele largou as armas, consertou barcos e amou **Aldara**, uma tecelã.
- Nandinho nasceu. O nome é Fernando. Halvard entalhou para ele um **barquinho de madeira**, disse "Conta até cem, e eu volto" e foi levar a tripulação para casa. O navio quebrou.
- **O mapa das sete ilhas é o caminho de volta para o filho.**
- Ele não voltou. Uma noite, Aldara deixou o bebê na porta do convento, com o barquinho, e foi embora.
- **Irmã Comba** (nome proposto) o criou, junto com **Tomé**, outro menino sem família, sete anos mais velho. Os dois se chamam de irmãos.
- Há três anos, vikings levaram Tomé, então com 15. Ele escondeu o menino e repetiu a frase que a freira usava para fazê-lo dormir: "Conta até cem, e eu volto."
- Tomé virou aprendiz de couro no norte e mandou por um mercador a roupa, com um **ponto em cruz** na barra, o bordado que a freira ensinou aos dois. Tentou fugir e foi vendido como remador, por acaso no mesmo banco de Halvard.

*A freira*
- **É a única que sabe de tudo:** quem é o pai, de onde veio a frase, o que está escrito no barquinho e por que a mãe foi embora. Kári, Tomé, Ranveig e a vila não sabem.
- Tem uns 60 anos, é pequena, prática, de humor seco e coragem enorme. Hábito de lã gasto, cruz de madeira, botas de viajante.
- Quando Nandinho fugiu para procurar Tomé, ela atravessou o mar atrás dele. Hoje vive nas ruínas do mosteiro da **Ilha do Sino** (capítulo 3). É ela quem toca o sino: chama pelo menino. Depois do reencontro, segue viagem no barco e cuida dos feridos.
- **Por que não conta:** prometeu a Aldara dizer a verdade só ao pai, e só se ele mesmo dissesse quem é. Ela reconhece Halvard no primeiro olhar e pergunta: "Qual é o seu nome?" Ele não sabe. "Então ainda não posso responder à sua pergunta." "Eu não fiz nenhuma." "Vai fazer."
- **História real:** havia freiras e conventos na Ibéria, na Irlanda e na Inglaterra da época, não na Escandinávia. Uma freira no norte é rara, e as pessoas estranham. A fé dela e a dos vikings são tratadas com o mesmo respeito.

*O que Nandinho sabe*
- Procura só o irmão. **Do pai, não sabe nada:** nem nome, nem rosto, nem de onde era. Uma vez perguntou à freira. Ela respondeu: "Pergunte-me de novo quando for a hora."
- Da mãe, sabe que foi embora. Diz isso sem chorar, como quem fala do tempo: "Ela foi. Eu fiquei."
- Tem o barquinho desde sempre e pensa que é só um brinquedo. No fundo há riscos gastos, cobertos de cera. São runas, e ele não sabe que são letras.
- Não gosta que digam "eu volto já". Quem fala isso, ele espera acordado.

*As missões*

| Missão | O que acontece |
|---|---|
| 1. *Maçã mordida* | A comida some, e todos culpam Kári. O jogador segue as migalhas com o corvo e acha o menino |
| 2. *O ponto em cruz* | A mesma marca aparece em uma luva da feira. Começa a busca por Tomé |
| 3. *O sino* | Na Ilha do Sino, Nandinho reencontra a freira que o criou e leva uma bronca e um abraço. Ela olha para Halvard e deixa cair a cruz de madeira |
| 4. *O mestre do couro* | A oficina de Tomé. O mestre conta que ele foi vendido como remador |
| 5. *Conta até cem* | Nandinho some para procurar sozinho. O jogador o acha em um celeiro, contando. Sem luta: sentar e contar junto. Halvard termina a frase antes dele, sem saber de onde a conhece |
| 6. *Noventa e nove* | Na ilha do capítulo 8, Tomé está vivo. Os irmãos se abraçam, e o menino diz: "Noventa e nove." "Falta um", diz ele. Tomé não entende. A freira, sim, e vira o rosto |
| 7. *Cem* | Depois da lenda 8, com o nome de volta, ele procura a freira. "Qual é o seu nome?" "**Halvard.**" Ela fecha os olhos e conta tudo. Depois ele entalha o próprio nome ao lado do menino. Nandinho olha as runas, busca o barquinho e raspa a cera com a unha. **São os mesmos riscos:** "Halvard, para o pequeno." Ninguém fala nada por um tempo. Então o menino diz: "Cem." |

*O suspense: pistas em camadas*

| Quando | Pista | O que o jogador pensa |
|---|---|---|
| Chegada dele | O corvo, que desconfia de todos, dorme no colo do menino na primeira noite | O bicho gosta de criança |
| Cedo | A freira trata Halvard como se já o conhecesse | Ela é estranha com todos |
| Cedo | O menino segura a faca de entalhe do mesmo jeito que Halvard, com o polegar no fio cego | Está imitando |
| Meio | Os dois dormem na mesma posição e franzem a testa igual | Coincidência |
| Meio | Halvard sonha com uma mulher tecendo e um choro de bebê | A esposa da vila? |
| Meio | O barquinho dele tem a proa entalhada como a do casco de Halvard | Barcos vikings são parecidos |
| Meio | O menino do cais de Skarnvik vê o barquinho: "Igual ao que eu copiei do barco velho!" | Coincidência de criança |
| Tarde | "Para o pequeno", na última página | Para quem? |
| Tarde | Kári lembra: "Naquele inverno tinha uma moça, sim! Você não queria ir embora." Ele nunca soube de criança | Agora ele suspeita |

- **Pista falsa:** no meio do jogo, uma família de Skarnvik acha que o menino é neto dela, e um broche parece confirmar. Não é. Isso desvia quem já desconfia.
- **A mãe:** o jogo não a transforma em vilã nem a desculpa. Só a freira sabe o motivo, e ela o conta no fim. Motivo proposto, a confirmar com o usuário: ninguém na aldeia aceitava o filho de um viking, e Aldara achou que só o convento o manteria vivo.
- **Pista justa:** quem examinar o barquinho antes vê só riscos e cera. A leitura completa só é possível depois da lenda 8, para não revelar o nome.
- **Regras do suspense:** nada em menu, diário, conquista, legenda, nome de arquivo exposto ou texto de loja diz que são pai e filho. Kári nunca faz piada com isso. Cada pista tem uma explicação simples. Testar com jogadores: na missão 6, a maioria deve suspeitar, mas não ter certeza.
- **O reencontro vale nos três finais:** em Sangue, os dois partem juntos no barco; em O Nono Juramento, criam uma vida nova na vila; em O Nome, ele ouve a verdade diante de todos.
- **Raiva também cabe:** depois do "Cem", o menino pergunta por que ele nunca veio. O jogador escolhe a resposta; todas acabam em abraço, umas mais devagar.
- **Tomé** entra na tripulação e conserta velas e roupas. Nandinho continua guardião do barco e manda no irmão.
- Nunca há violência contra o menino em cena. O ataque à aldeia só é contado, com as palavras dele.
- `docs/referencias/nandinho.png` foi feita para uns 9 anos: crescer um pouco a altura e o rosto no modelo final.

**Nome do barco** (pedido: o guerreiro esqueceu que tinha um barco, então o jogador escolhe o nome durante a missão)
- No casco só restam riscos ilegíveis. No fim do capítulo 1, o jogador entalha o nome novo em cutscene; o teclado do jogo aceita até 20 letras e há sugestões prontas.
- O nome aparece no casco, no mapa, no diário e nas legendas. Nas falas gravadas, a tripulação diz "o barco" ou "ela", para nunca soar errado.
- Pode ser trocado depois em qualquer estaleiro.
- No capítulo 8, o diário revela o nome antigo, e o jogador decide: manter o seu, voltar ao antigo ou entalhar os dois.

**Kraken:** aparece só nos capítulos 4 e 7. No 7 é o navio de Hakon. No 4, ninguém sabe o que passou por baixo do barco: talvez uma baleia, talvez as correntes. Nunca é visto inteiro.

**Navegar**
- Vento e onda importam. Remar, içar vela, virar, ancorar; a tripulação canta e comenta.
- Combate: aríete, arpões, flechas de fogo, óleo; quebrar mastro, abordar, saquear ou poupar.
- Melhorar casco, vela, aríete, arpão, figura de proa e cores.
- Achados: garrafas, destroços, ilhotas, baleias, icebergs, neblina, redemoinhos, tempestade com raio.
- Desafios: corrida, pesca lendária, travessia na tempestade, comboio, caça ao tesouro, fogueiras de sinal para acender.
- Viagem rápida entre portos já visitados.

**Debaixo d'água**
- Mergulho de fôlego, como gente de verdade: cerca de 1 minuto no começo, até 3 com treino. O frio limita a profundidade.
- Nadar com inércia, corrente, luz fraca, bolsões de ar em cavernas. Quase sem luta: só faca e fuga.
- Lugares: naufrágios, mosteiro do sino, floresta de algas, gruta alagada.
- Aqui a voz do mar fala mais alto, conforme o fôlego acaba.

**Entrega:** nadar e mergulho raso na etapa 1; barco, pets e capítulos 1 a 4 na etapa 2; capítulos 5 a 8 na etapa 3, para a guerra vir depois de Jorunn.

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
- **Gasta fôlego** (ideia do usuário), a mesma barra da esquiva e da Costela; no código, `Vigor`. Segurar o botão usa, soltar guarda o resto. Barra cheia dura cerca de 4 s; na caça gasta mais devagar.
- Zerar deixa o guerreiro ofegante, 1 s sem esquivar. O primeiro disparo da Costela durante o Sopro não gasta fôlego. Comida e remédios aumentam o fôlego.
- Som: só o coração, mais rápido conforme o fôlego acaba.
- Evolui em 4 níveis: ver; marcar um ponto; marcar até 4 e disparar em sequência; ver rastros, vento e caminho provável do animal. Os níveis vêm de mestres caçadores.
- **Nas lendas** (aprovado): antes da abertura, mostra só pistas, como o olhar e o apoio do pé; na hora certa, destaca o ponto. O adversário fica lento, mas não para.
- No Fácil a abertura já é destacada e o Sopro ajuda a mirar; no Normal, só aparece com o Sopro.

**Cozinha:** 24 pratos. Assar na fogueira, cozinhar na panela, defumar. O tempo no fogo importa: cru, no ponto ou queimado. Pratos recuperam vida e fôlego e dão um bônus longo (frio, vigor, força, faro). Comer com alguém vale mais.

**Remédios:** 20 chás, pomadas e óleos de arma. Curam aos poucos, tiram a dor, aquecem ou dão fôlego. Moer, ferver e misturar. Receitas se aprendem por livro, curandeira, Orm ou tentativa; misturas erradas têm efeito real.

**Acampamento**
- Montar em quase qualquer lugar plano, fora de vila, ruína e combate. O terreno muda o acampamento: floresta, praia, neve, caverna.
- Montagem animada: tenda, fogueira, pele no chão, panela, varal de carne, bancada pequena.
- No acampamento: dormir até a hora escolhida, salvar, cozinhar, fazer remédios, cuidar da arma, trocar de roupa, escovar o cavalo, conversar com Kári.
- Sentar perto do fogo sem fazer nada também é uma opção: Kári conta histórias da guerra, e perto do mar a voz às vezes canta.
- Visitas ao acaso: viajante, músico, caçador, Orm perdido, lobo rondando, ladrão.
- Melhora com peles e materiais: tenda maior, defumador, estandarte, segundo leito.

### Alturas: os santuários da montanha
Substituem os templos suspensos. A ideia de subir muito alto veio do usuário; planar e a metamorfose saíram com a fantasia.

- **A lenda:** templos que voam entre as nuvens. **A verdade:** santuários de pedra em picos tão altos que, com neblina no vale, parecem flutuar. São vistos desde cedo, como promessa.
- **Chegada:** escalada, pontes de corda, correntes presas na rocha e a corrente da Âncora. O frio e o fôlego contam.
- Lá em cima não se ouve o mar: é onde Halvard dorme bem pela primeira vez.

| Santuário | Desafio | Recompensa |
|---|---|---|
| do Vento | Pontes e moinhos no vendaval | Corda e gancho: desce e balança por vãos |
| Virado | Construído por baixo de um penhasco, pendurado em correntes | Golpe raro |
| da Tempestade | Subir durante os raios, longe do ferro | Armadura Mineiro, peça do peito |
| Mirante Cego | Hrafnkell | O diário do navio |

- **Queda:** queda alta machuca de verdade. Nas escaladas da história, Kári segura a corda, com pequena perda de vida.
- **Entrega:** santuário do Vento na etapa 3; os outros na etapa 4.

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
- **Barcos** (decisão do usuário): só barcos vikings, abertos, com remos, uma vela quadrada e escudos na borda. Navio de guerra comprido e rápido, navio de carga largo e barco pequeno de pesca. Sem piratas, canhão, convés fechado ou porão.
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
- **Fôlego** (pedido): só aparece ao gastar (correr, esquivar, bloquear, Sopro Parado, Costela). É um arco fino ao lado do herói; some cerca de 1,5 s depois de encher. Pisca quando falta fôlego para a ação.
- **Fúria, arma e item rápido:** aparecem em luta ou ao usar, e somem depois.
- **Bússola e minimapa** (pedido): só ao explorar. Somem quando a luta começa e voltam cerca de 2 s depois que ela acaba; também ficam ocultos em cutscenes e nas lutas de lenda. Aviso de ataque fora da tela continua na luta.
- **Bússola** no topo, no centro: pontos cardeais, destino da missão com distância, marcadores do jogador, perigo e o que o corvo achou.
- **Minimapa** redondo no canto inferior direito: ruas, NPCs importantes, inimigos vistos, zoom.

**Menu com abas** (LB/RB trocam)

| Aba | Funções |
|---|---|
| Inventário | Categorias, peso, ordenar, comparar, usar, largar, marcar para venda, atalho rápido |
| Equipamento | Herói em 3D girando; troca por parte do corpo; atributos; conjuntos salvos |
| Aparência | Usar o visual de uma peça com os atributos de outra; tinturas |
| Habilidades | Árvores: Peso, Lâmina, Caça, Kári; prévia em vídeo; redistribuir pontos |
| Mapa | Zoom, filtros, marcadores, viagem rápida entre abrigos já visitados |
| Missões | Principal, secundárias, guildas; escolhas feitas; missão ativa |
| Criação | Remédios, comida e forja; receitas conhecidas, o que falta e onde achar |
| Diário | Animais, pessoas, lendas e o que havia por trás delas, cartas, cutscenes |

**Fora do jogo:** menu inicial, continuar, 3 espaços de gravação, autosave. Configurações de vídeo, áudio, controles, idioma, legendas e acessibilidade.

## 8. Som

- Vozes em português do Brasil, com atuação natural.
  - A voz do mar: feminina, sussurrada, íntima. Ranveig usa uma atuação parecida, nunca igual.
  - Guerreiro: masculina, grave, quente e aveludada; fala pouco.
  - Kári: aguda, rouca e elétrica, de cientista maluco. O corvo só imita sons.
- Trilha em camadas que cresce com o combate e um tema por lenda.
- Vozes geradas são aprovadas por amostra antes de gravar o roteiro. Sem crédito, as falas ficam só com legenda; nunca voz sintética provisória na versão entregue.

## 9. Etapas

| Etapa | Entrega jogável |
|---|---|
| **1. Fatia completa** | Prólogo, guerreiro novo, o corvo (guiar, marcar, distrair), Kári, Âncora, controles, Skarnvik com 6 NPCs principais, 25 moradores e Orm, 3 missões, caça ao cervo, lobo e lebre com arco simples e Sopro Parado nível 1, colheita com 3 qualidades, 6 plantas, 5 pratos, 4 remédios, acampamento básico, Salão Soterrado, Hrimgar, clima e dia/noite, 6 cutscenes, vila viva, bússola, minimapa, abas de inventário, equipamento, habilidades, mapa e missões, casa (dormir, salvar, baú, roupas), gravação. Área de 1 km² |
| 2 | Costela, armaduras, aparência, todos os remédios e pratos, acampamento completo, Hríma e a missão dela, Kári lutando ao lado, pets, mar capítulos 1 a 4, lendas 2 e 3, barco |
| 3 | Santuário do Vento, facções, guildas, trabalhos, mar capítulos 5 a 8, lendas 4 e 5 |
| 4 | Yrsa e a Vila das Velas, os outros santuários, lendas 6 a 8 e finais |
| 5 | Mapa completo, desempenho, balanceamento, instalador |

### Imersão: sentir-se o personagem
Pedido: o jogador deve se sentir como o personagem. A lista é proposta, com o ajuste do usuário nos olhos.

| Lenda | O que muda no personagem |
|---|---|
| 1 | A mão para de tremer; ele para e toca as coisas |
| 2 | **A visão do jogador é sempre normal** (decisão do usuário). Só mudam os detalhes dos olhos do personagem, vistos de perto |
| 3 | A voz rouca fica firme; ele canta no barco e no acampamento |
| 4 | Anda de cabeça erguida; velocidade e pulo não mudam |
| 5 | Ganha corpo e cor; volta a sentir prazer em comer |
| 6 | Lugares conhecidos trazem lembranças curtas e jogáveis |
| 7 | Dorme sem pesadelo |
| 8 | Alguém diz quem ele é |

- **O jogo não melhora por vencer lendas** (correção do usuário: isso tiraria a vontade de explorar). Movimento, vibração, cores e som são completos desde a primeira hora. O que volta é história e aparência, nunca vantagem.
- **Força vem da exploração** (proposta): armas, armaduras, receitas, golpes de mestres escondidos, vida, fôlego e lembranças do passado ficam espalhados pelo mundo.
- **Explorar antes muda a lenda** (proposta): história, atalho ou aliado para quem explora. A região muda depois, sem ficar melhor nem pior; nada importante se perde e o jogo avisa antes da luta final.
- **Olhos** (proposta de detalhe): antes da lenda 2, olhos vermelhos de sal, olheiras fundas e olhar parado. Depois, branco limpo, íris nítida e brilho vivo. A cor é sempre a mesma. Ele enxerga bem o tempo todo.
- **Única exceção de tela:** o pulso do coração na cena 1, que some em poucos segundos.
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
Pedido: cada lenda vencida traz um reconhecimento, bom ou mau, mas ninguém da vila reconhece o herói; só correm boatos. Os detalhes são proposta.

- **Ninguém sabe que foi ele.** Não há festa para o herói, título nem agradecimento direto. Quem foi ajudado percebe a mudança na vida, não o autor.
- **Bom ou mau** conforme matar, poupar e como o jogador agiu na região. Mesmo um boato mau não faz a vila sofrer nem ficar hostil.
- **É assim que as lendas nascem:** no fim do jogo, o próprio jogador virou uma, contada errado.
- **Cresce e erra:** cada boato começa perto da verdade e aumenta de boca em boca, em 3 versões ao longo dos dias.
- **Onde se ouve:** taverna, feira, poço, barcos, viajantes no acampamento, canções e brincadeiras de criança. Nunca em aviso na tela.
- **O jogador reage** se quiser: ficar calado, negar, rir ou aumentar a mentira, o que entra na versão seguinte.
- **Boato como mapa:** alguns escondem pista verdadeira de tesouro, bicho raro ou missão.
- Boatos falsos sobre o herói não revelam o nome "Halvard".

### Duração da campanha principal
- **Meta** (pedido): 25 a 50 horas **só de missões principais**, sem contar caça, guildas, pets, exploração e secundárias.
- **Alvo de projeto** (proposta): cerca de 33 horas, em 50 missões.

  | Parte | Missões | Horas |
  |---|---|---|
  | Prólogo e Skarnvik | 2 | 1 |
  | Lendas 1 a 7: um arco de 5 missões para cada | 35 | 21 |
  | A traição, na metade do jogo | 2 | 1,5 |
  | Campanha do mar, 8 capítulos | 8 | 7 |
  | O Capitão e o final | 3 | 2,5 |

- **Arco de uma lenda** (proposta), cerca de 3 horas: (1) conhecer o lugar e quem precisa de ajuda; (2) investigar ou caçar pistas; (3) uma missão diferente de tudo antes: intriga, fuga, barco, disfarce, cerco; (4) o lugar da lenda, com armadilhas e pistas; (5) a luta, matar ou poupar e ver o que mudou.
- **Sem encher linguiça:** nenhuma missão principal pede juntar itens repetidos, andar por andar ou subir de nível para continuar. Se uma missão não tem ideia própria, ela sai, mesmo que a campanha encurte.
- **Campanha do mar:** passa a fazer parte da história principal; fica entre as lendas, para variar o ritmo.
- **Medir jogando:** o tempo real de cada arco é anotado em testes. O arco 1 pronto diz quanto trabalho custa uma hora de jogo; só então a meta final é confirmada.
- **Etapa 1 continua curta** (45 a 60 minutos). As outras missões do arco 1 entram na etapa 2, depois de a luta e a vila estarem aprovadas.

### Missões da etapa 1
1. **Sal na garganta** (principal): ajudar o menino que não anda; a pista de quem sabe construir algo para ele termina na porta do Salão.
2. **O que Orm compra** (secundária): trazer uma máscara de falso draugr. Vender a Orm abre o estoque proibido dele; mostrar ao ferreiro revela de que oficina ela saiu.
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
| Virar "mais um jogo viking" | O que é só nosso: lendas que viram gente, os boatos, o homem que perdeu o nome e a voz sem resposta |
| Escopo enorme | Cada etapa fecha jogável antes da próxima |
