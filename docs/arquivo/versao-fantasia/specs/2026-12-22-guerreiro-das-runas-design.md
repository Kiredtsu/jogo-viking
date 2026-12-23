# O Guerreiro das Runas: design

Status: **aprovado em 22/12/2026**. "Pedido" marca o que foi pedido; "Proposta" marca o que foi preenchido por Claude e pode ser trocado.

## 1. Intenção

Pedido: RPG de ação nórdico, de história sombria em um mundo natural e bonito, em mundo aberto, em Unreal Engine 5, só para PC (teclado/mouse e controle). Combate com peso inspirado em God of War; variedade de combate, movimento, interação e exploração inspirada em Crimson Desert; bosses colossais com ponto fraco; escolhas com consequência; cutscenes cinematográficas; efeitos exagerados com movimento suave.

Pedido: o sombrio fica na história, nos templos e na natureza. As vilas são normais, vivas e movimentadas, e nunca pagam o preço das escolhas do jogador.

**O jogo falha se:** o combate não tiver peso; os bosses forem injustos; o mapa for grande e vazio; as vozes soarem robóticas.

**Fora do escopo:** celular, toque, multiplayer. Referências servem para ritmo e pose; nada é copiado de outros jogos.

## 2. Abordagens

| Opção | Troca | Decisão |
|---|---|---|
| Navegador (Three.js) | Reaproveita o protótipo; não chega ao realismo pedido | Recusada |
| Godot | Leve; menos recursos prontos de mundo e animação | Recusada |
| **Unreal Engine 5** | Mais realista; exige o PC do usuário para compilar e testar | **Escolhida** |

O protótipo atual fica como referência de cores, runas, golpes e ritmo. O código dele não é reaproveitado.

## 3. História

Escolhida: mistura das três ideias. Cada boss devolve uma parte do corpo, ajuda alguém e abre conteúdo novo no mundo. Pedido: o guerreiro **foi enganado**, não é culpado. O que segue é proposta.

### Prólogo: "Afogado"
1. Tela preta, água. Uma voz de mulher sussurra: *"Você ainda está quente. Que desperdício."*
2. O guerreiro acorda no fundo de um fiorde. O corpo está pálido e magro, e a mão direita é só água escura e runas (aprovado; substitui a ideia antiga de não haver corpo, que não combina com o rosto visível). Ele não lembra o próprio nome.
3. A voz oferece um trato: *"Oito me roubaram. Oito têm pedaços de você. Vá buscar, e eu costuro você de volta."*
4. Ele anda no fundo do mar entre barcos afundados (tutorial de movimento) e sai na praia de areia preta sob tempestade (tutorial de combate). Um corvo com argola de bronze o espera e não fala nada, porque a água escuta. Só longe do mar ele diz a primeira frase (proposta): *"Dez anos. Você demorou."*
5. Chega a Skarnvik em dia de feira: gente, música, cheiro de peixe e pão. Depois do silêncio do mar, é o primeiro lugar quente do jogo. A chegada é do alto de um morro florido, com a vila, o fiorde e as montanhas à vista.

Referência: `docs/referencias/prologo-cenario.png` (clima, cor e lugar das três cenas; acabamento final realista).

### O herói (proposta)
- Filho de um construtor de barcos de Skarnvik. Aprendeu a entalhar runas em cascos para proteger quem saía ao mar; daí o título "Guerreiro das Runas".
- Não queria a guerra. Foi porque os amigos foram, e prometeu às famílias trazer todos de volta. Virou capitão de 12 homens e mulheres, com Kári como braço direito.
- Na última noite, a nau quebrou na tempestade. A voz da água ofereceu salvar a tripulação. Ele jurou. Ela afogou todos.
- Acorda dez anos depois. Em Skarnvik quase todos o acham só parecido com alguém; magro e pálido, poucos o reconhecem de verdade.
- Personalidade: fala pouco, humor seco, gentil com crianças e animais, teimoso, carrega culpa por algo que não fez.
- Arco: começa querendo o corpo de volta, passa a querer a verdade, termina escolhendo quem vai ser.
- **Nome: Halvard** (escolhido pelo usuário). No começo a vila o chama de "Afogado". O nome volta em pedaços e só é dito inteiro no fim.
- **Como o nome volta** (proposta): Kári quase o diz e se cala; a mulher do cais canta uma cantiga sobre "Hal"; as runas do casco mostram só o final; um velho o chama pelo nome do pai. Depois do colosso 8, Kári o diz inteiro pela primeira vez.
- **Regra:** até lá, menus, legendas e falas usam "Afogado". "Halvard" não pode aparecer na interface, no nome da gravação nem nas conquistas antes da hora.

### A verdade, revelada aos poucos
- A voz é **Rán-Mor**, a Mãe Afogada, presa no fundo do mar e sem corpo.
- Na última noite da guerra, ela prometeu salvar os companheiros do guerreiro em troca de um juramento. Ele aceitou por eles. Ela afogou todos: o que queria era o corpo dele.
- Os oito colossos partiram esse corpo em oito e guardaram os pedaços, para ela nunca poder vesti-lo.
- O guerreiro não lembra de nada disso. Ela conta que os colossos são ladrões, e ele acredita.
- A traição aparece na metade do jogo. Dali em diante o jogador escolhe sabendo a verdade.

### O corvo
Pedido: a água continua como voz misteriosa; o corvo é um amigo antigo de guerra, ajuda em alguns momentos e é útil no jogo. O resto é proposta.

- **Kári** lutou ao lado do guerreiro e morreu na mesma noite. Voltou como corvo e lembra o que o guerreiro esqueceu.
- A água mente com doçura; Kári diz a verdade, mas esconde uma parte: foi ele quem insistiu para o amigo aceitar o juramento.
- Ele não fala perto da água, porque ela escuta. Esse silêncio também avisa o jogador do perigo.
- **Exploração:** voa até o objetivo, marca caça, ervas e inimigos vistos do alto, e acha segredos.
- **Combate:** distrai um inimigo ou bica os olhos para abrir a guarda; tem tempo de recarga.
- **Bosses:** circula perto do ponto fraco se o jogador demorar a descobrir. Pode ser desligado.
- **Vila:** rouba chaves e objetos pequenos, e avisa quando alguém o segue.
- **Evolução:** a confiança dele muda com as escolhas. Matar muitos colossos o afasta; selar o aproxima e libera ajudas novas.
- **Colosso 6:** a torre de corvos é feita dos companheiros mortos dos dois; Kári se recusa a atacar.
- **Finais:** em O Vaso, só ele percebe que não é mais você. Em O Nono Selo, fica de guarda. Em A Maré, luta ao seu lado.

**Forma humana de Kári** (pedido: transformação animada, aparência humana com sequelas de guerra, nada bizarro ou medonho; detalhes são proposta)
- **Anão, baixo e gordinho, pirata e viking** (pedido do usuário): uns 45 anos, cerca de 1,40 m, barriga grande, braços fortes. Engraçado no jeito de falar, nunca por causa do corpo; é um veterano respeitado.
- **Pirata:** bandana vermelha, brincos, colete rasgado, calça listrada, gancho. **Viking:** barba grisalha em duas tranças, machado, runas, penas de corvo na gola.
- **Sequelas:** falta a mão esquerda e parte do braço (gancho no lugar); tala na perna esquerda, por isso manca; cicatrizes do queixo à orelha e na barriga.
- **Produção:** esqueleto e animações próprios para as proporções dele; não reaproveitar as de Halvard sem ajuste. As armaduras de Halvard não servem nele.
- Referência: `docs/referencias/kari.png` (corvo e homem; forma e cores, acabamento final realista).
- **Mesma ferida nas duas formas:** gancho no braço esquerdo como homem, penas faltando na asa esquerda como corvo. **Argola de bronze** (proposta) no braço direito do homem e na perna direita do corvo, para o jogador ligar os dois antes da revelação.
- **Tatuagem da tripulação:** o mesmo navio no peito de Halvard e na barriga de Kári (proposta).
- **Roupas de Kári** (pedido: começa em trapos, com opções para trocar depois; a lista é proposta). Halvard também começa em trapos.

  | Roupa | Como se consegue |
  |---|---|
  | Trapos de pirata | Início; sequelas à mostra |
  | Roupa da Vila | Amizade com Skarnvik |
  | Manto de Penas | Confiança alta de Kári |
  | Veterano de Guerra | Missão da antiga tripulação |
  | Marinheiro | Campanha do mar |

  - Troca na casa ou no acampamento. Só aparência, sem mudar força. As sequelas continuam em todas.
  - Cada roupa muda um detalhe no corvo (fita, pena clara, colar), para o jogador ver a escolha também quando ele voa.
- Transformação de cerca de 3 s: ele pousa, as penas giram com cinza e brasa, a silhueta cresce e ele sai andando. Sem ossos quebrando nem pele rasgando. Versão de 1 s em combate.
- Só longe da água e por pouco tempo. Primeira vez em cutscene, na primeira noite de acampamento; na etapa 1, só ali e junto ao fogo.
- Com a confiança: luta ao lado por 15 s com machado e gancho, faz golpes em dupla e abre portas que pedem duas pessoas.

### A égua
Pedido: o cavalo tem história e missão. O resto é proposta.

- **Hríma**, égua cinzenta com uma orelha rasgada, sobrevivente da mesma noite. Era de Kári. O jogador pode trocar o nome.
- **Missão "A que não se afogou"** (etapa 2): rastros na neve, um bando de lobos, e uma égua que não deixa ninguém chegar perto. Conquista por paciência: parar, esperar, oferecer comida, tocar. Forçar atrasa.
- **Segunda parte:** ela se recusa a passar por uma praia. Seguir até lá revela o lugar onde os companheiros morreram.
- **Terceira parte:** corrida ao lado do Rei sem Sepultura antes da luta montada do colosso 7.
- Vínculo em 4 níveis: vem ao assobio, fica calma perto de lobos, empina e dá coice, pula obstáculos maiores.
- Escovar, alimentar, selas e tranças. Pode se ferir e precisar de cuidado, mas nunca morre de vez.

### Os oito colossos

| # | Colosso | Templo | Ponto fraco | Parte do corpo | Quem é ajudado | O que abre no mundo |
|---|---|---|---|---|---|---|
| 1 | **Hrimgar**, gigante de cinza com um templo nas costas | Salão Soterrado | Brasa na nuca, exposta quando o martelo prende no chão | Mão direita | Menino que não andava | Ele vira aprendiz do ferreiro; Festa do Fogo |
| 2 | **Skadvarg**, loba de galhada e gelo | Bosque Partido | Runa na língua, visível só no uivo | Olhos | Curandeira cega | Poções raras; Grande Caçada |
| 3 | **Jorunn**, serpente do porto | Farol Afundado | Escama virada, só de barco | Voz | Cantor mudo | Taverna com música; corrida de barcos |
| 4 | **Os Gêmeos Ymrsson**, um corpo e duas vontades | Ponte dos Enforcados | O reflexo na água, não o corpo | Pernas | Irmãos rivais | Arena de duelos |
| 5 | **Eldmóðir**, forja viva | Forja sem Fogo | Resfriada pela chuva, trinca no peito | Sangue | Vila com febre | Forja lendária; armas elementais |
| 6 | **Hrafnkell**, torre de corvos | Mirante Cego, no céu | O único corvo branco | Memórias | Velha que esqueceu a filha | Correio de corvos; contratos raros |
| 7 | **O Rei sem Sepultura**, cavaleiro montado | Cemitério dos Navios | A sombra dele ao pôr do sol | Coração | O filho do jarl | Estábulo real; torneio |
| 8 | **O Vaso**, seu próprio corpo vestido por ela | Fundo do mar | Os golpes que você menos usou | Nome | Ninguém | Define o final |

**Hrimgar, referência visual:** `docs/referencias/colosso-1-hrimgar.png`. Cerca de 13 m, placas de cinza endurecida com brasa por dentro, barba de cinza, templo de madeira com telhado em camadas preso por correntes, martelo de pedra e ferro. Subir pelo braço quando o martelo prende é proposta. O acabamento final é realista.

**Quem eram** (proposta apresentada ao usuário). Não são ladrões, são guardiões; todos perderam alguém para o mar.

| Colosso | Antes | Por que guarda |
|---|---|---|
| Hrimgar | Construtor de templos; salvou só o último, nas costas | Ainda ouve as orações de quem morreu lá dentro |
| Skadvarg | Loba que criou uma menina, levada por uma voz até o lago | Uiva para ela achar o caminho |
| Jorunn | Cantora que chamava os barcos ao porto | Rán-Mor roubou sua canção para enganar marinheiros |
| Gêmeos Ymrsson | Irmãos que se odiavam; um pulou na água pelo outro | Presos em um corpo, nunca pararam de discutir |
| Eldmóðir | Ferreira das armas da guerra; perdeu os filhos nela | Mantém o fogo para eles não sentirem frio |
| Hrafnkell | Guardião das memórias da vila | Cada corvo leva a lembrança de um morto |
| Rei sem Sepultura | Rei que mandou todos à guerra | Só descansa após enterrar o último soldado |
| O Vaso | Guardião do nome, o único que Rán-Mor venceu | Ela veste o corpo que ele protegia |

- Antes da luta, só pistas no cenário e na vila. Depois, cena curta com quem ele era: selado, fala em paz; morto, a lembrança se apaga.

**Lutas** (aprovado): desafio no espírito de Titan Souls, um ponto fraco e nenhuma barra de vida, em três atos.
1. **Entender:** parece invencível; observar, sobreviver e achar o truque.
2. **Alcançar:** o truque muda o cenário inteiro; subir, voar ou navegar até o ponto fraco.
3. **O golpe:** o som some, só o coração; poucos segundos para acertar. Errar joga longe e a luta segue.

| Colosso | Grande momento |
|---|---|
| Hrimgar | O chão desaba; luta-se dentro do templo nas costas dele enquanto ele anda |
| Skadvarg | Nevasca cega; achar pelo uivo, a galope na Hríma |
| Jorunn | Ela ergue o mar e o barco navega pelo corpo dela |
| Gêmeos Ymrsson | O mundo vira; luta dentro do reflexo |
| Eldmóðir | Trazer a tempestade até ela; a chuva racha a montanha de fogo |
| Hrafnkell | Gigante de corvos no céu; planar entre eles atrás do branco |
| Rei sem Sepultura | Exército de sombras e tempo até o sol se pôr |
| O Vaso | Luta com os golpes do jogador; perde para o menos usado |

- Um acerto decide; o Rei e O Vaso pedem **três**, mudando a cada um.
- Todo ataque avisa e pode ser evitado. Morrer devolve à porta da luta em segundos.
- Hrimgar é o teste: se não impressionar, o formato é ajustado antes dos outros.

**Dificuldade** (pedido): duas opções, trocáveis a qualquer momento, sem perder recompensa, história ou final.

| | Fácil | Normal (é a difícil) |
|---|---|---|
| Luta | **Igual**: Halvard aguenta 2 ou 3 golpes; mesmos avisos e mesmo tempo para o golpe final | **Igual** |
| Kári | Faz **piadas** e ajuda: distrai, explica o truque | **Elogia** e ajuda: distrai, sem contar o truque |
| Ponto fraco | Brilha quando exposto | Só brilha com o Sopro Parado |

- Pedido do usuário: a vantagem na luta é a mesma nas duas; só mudam as dicas e o jeito de Kári.
- Vencer um colosso sem levar golpe deixa Kári sem palavras por alguns segundos; depois, só: "...Certo."
- Piadas são carinhosas, nunca humilham, e param nos momentos tristes. Elogios reagem ao que o jogador fez (aparar, esquivar no último instante, voltar depois de perder).
- Frases variadas, sem repetir a mesma na mesma luta. Perto da água, Kári continua calado e ajuda só com gestos e voo.
- Texto no menu: "Normal. (É difícil. Kári avisou.)"

### Matar ou selar
Pedido: as duas opções existem, e a consequência é expansão, não castigo.

- **Matar:** devolve a parte em carne e abre um estilo de luta agressivo, a armadura do colosso e um evento.
- **Selar:** mais difícil; devolve a parte em forma de runa e abre um estilo de luta rúnico, outra armadura e outro evento.
- Os dois caminhos têm valor igual. O que muda é o jeito de lutar, a relação com Kári, as falas e o final.

### Finais
- **O Vaso:** corpo completo em carne; ela veste o guerreiro e sobe à superfície. Só Kári percebe.
- **O Nono Selo:** corpo em runa; ele fica no fundo e a prende para sempre.
- **A Maré:** caminho misto e verdade completa; ele a enfrenta e quebra o juramento.

Depois do final, o mundo continua aberto para explorar.

### Cutscenes
Pedido: elaboradas, cinematográficas e detalhadas.

- Em tempo real no motor (Sequencer), com a roupa e a arma que o jogador estiver usando; transição sem corte para o jogo.
- Linguagem: lente longa em conversa, câmera baixa nos colossos, planos longos na mão, luz como narrativa, silêncio antes do impacto.
- Pausar, pular e rever no menu; legendas sempre disponíveis.
- **Prólogo gravado como filme** (aprovado): as cenas principais do prólogo são renderizadas antes, em qualidade máxima (Movie Render Queue), porque a roupa é sempre Trapos. É a exceção à regra do tempo real; as demais cenas continuam no motor, com a roupa do jogador. A passagem do vídeo para o jogo deve casar câmera, luz e pose, sem corte visível.
- **Estilo de cinema** (pedido): tela larga com faixas, fundo desfocado, closes, movimentos lentos, atuação no olhar e na respiração, música própria.
- **Primeira cena a produzir** (aprovado): Halvard acordando no fundo do mar, 85 segundos. Começa pelos olhos dele, com a tela pulsando como a visão de alguém desacordado (ideia do usuário); o pulso é do mar, não do coração dele. Serve de padrão de qualidade para as outras. Legendas até haver vozes. Roteiro (aprovado): `docs/roteiros/cena-01-acordar.md`.
- **Cena 2, a praia na tempestade:** roteiro (aprovado) em `docs/roteiros/cena-02-praia.md`.
- **Cena 3, a chegada em Skarnvik:** roteiro (aprovado) em `docs/roteiros/cena-03-skarnvik.md`.
- **Etapa 1:** o acordar no fundo do mar; a saída na tempestade com o reencontro com Kári; a chegada na feira; a revelação de Hrimgar; matar ou selar (duas versões); a mão que volta. Cerca de 8 minutos.

## 4. Personagem

- Fiel ao desenho: elmo de máscara com dois chifres, ombreira de placa rasgada no ombro direito e pele no esquerdo, túnica rasgada sem mangas, abdômen exposto com runas, cinto de medalhões, saia de tecido em camadas, braçadeiras de placa afiada, perneiras trançadas com pele, contas e medalhão pendurados.
- **Sem capa.**
- Referências: `docs/referencias/halvard-desenho-original.png` (manda em caso de dúvida) e `docs/referencias/halvard.png` (volume, costas e cores). O modelo antigo não é reaproveitado; as tiras em X no peito saem.
- **Cabelo** (pedido): castanho escuro, longo, com tranças gastas.
- **Corpo** (pedido): porte médio, mas começa extremamente desnutrido. Evolução proposta:

| Momento | Aparência | Movimento |
|---|---|---|
| Início | Costelas, clavículas e coluna marcadas; pele pálida; roupa larga, cinto no último furo | Anda normal, sem se apoiar; só a respiração é mais pesada |
| Colossos 1 e 2 | Menos pálido, braços ganham forma | Anda normal; respiração tranquila |
| Colossos 3 a 5 | Magro e definido, como no desenho | Golpes com mais impacto visual |
| Colossos 6 a 8 | Porte médio, saudável, cicatrizes | Passo seguro, ombros abertos |

  - Muda só a aparência e a animação; força, vida e resposta aos comandos nunca parecem punição.
  - Comer bem e descansar melhora cor e postura entre os colossos. Moradores comentam e oferecem comida.
  - Um só modelo com formas mescláveis; as 125 peças de armadura precisam acompanhar do mais magro ao médio.
- **Rosto** (pedido): **visível desde o início**, porque alguém pode se lembrar dele. Elmo é opcional e pode ser escondido no menu. Sugestão: cerca de 38 anos, barba castanha curta, olhos cinza-azulados, olhar cansado e gentil.
  - **Ser reconhecido** (proposta): cerca de 8 pessoas no mundo reagem ao rosto sem elmo. Uma viúva para no meio da feira; um velho o abraça por engano; um rival fica pálido; uma criança viu o rosto em um entalhe. Cada encontro abre uma lembrança ou missão. De elmo, a cena espera outra ocasião.
  - Quem tenta dizer o nome não consegue: o som falha como dentro d'água. Rán-Mor o guardou. Assim o segredo continua até o final.
- **Tatuagens** (pedido: vikings, nórdicas). Traço preto gasto, com runas, nós, serpentes, lobos, corvos e navios.
  - Início: antebraço esquerdo com o guerreiro e o círculo rúnico do desenho do usuário; peito com o navio da tripulação; costas com a árvore; pescoço e mãos com runas.
  - Cada colosso acrescenta uma, contada em uma cena curta. Matar deixa traço escuro; selar deixa traço que acende.
  - Tatuadora em Skarnvik: escolher lugar, desenho e desgaste. Só aparência.
  - Conferir cada símbolo e não usar os apropriados por grupos de ódio.
- As partes vazias aparecem como água escura com runas; cada boss vencido devolve pele visível (morto) ou runa acesa (selado).
- Movimento: motion matching (partidas, freadas, giros, encostas), IK de pés, tecido e contas com física.
- **Classes** no início: **Guerreiro** (peso, aparar, fúria) ou **Mago das runas** (distância, mana, desenhar runas em sequência). Mesma história, falas e reações próprias.

## 5. Combate

- Golpe leve, forte e carregado; aparar no tempo certo; esquiva; atordoar e finalizar; mirar alvo.
- Peso: pausa no impacto, tremor direcional, reação do inimigo pelo lado do golpe.
- Dificuldade justa: todo ataque tem aviso visual e sonoro. Duas dificuldades (Fácil e Normal, ver "Os oito colossos") e assistências.
- Variedade: chutes, agarrões, arremessos, golpes de corrida e de queda, contra-ataques, finalizações diferentes por arma e inimigo, e uso do cenário (empurrar contra parede, fogueira, penhasco).
- Inimigos em grupo se coordenam, recuam, chamam ajuda e reagem ao medo.
- Bosses: escalar partes do corpo, quebrar o cenário, três fases, um ponto fraco a descobrir. Dano forte só no ponto fraco.

### Armas
Trocam de forma no meio do combo. As demais surgem de cada colosso.

Esboço de referência: `docs/referencias/armas.png`.

| Arma | Formas | Diferencial |
|---|---|---|
| **Âncora do Afogado** | Martelo / âncora com corrente | Puxa inimigos e a si mesmo |
| **Costela** | Arco / duas lâminas | Dispara e parte ao meio na esquiva |
| **Língua de Rán** | Chicote de água / lança de gelo | Congela no golpe final |
| **Livro de Pele** (mago) | Runas soltas / círculo | A ordem das runas muda a magia |

**Guardar e tirar** (aprovado: automático e também por botão)
- Automático: tira quando um inimigo percebe Halvard ou quando o jogador ataca; guarda cerca de 5 s depois do perigo e para escalar, nadar, montar ou conversar.
- O botão manda mais que o automático: arma tirada por botão fica na mão até guardar ou até uma ação que exija mãos livres; arma guardada por botão só volta ao atacar ou defender.
- Na vila não tira sozinho, salvo ataque real. O automático pode ser desligado nas opções.

**Onde ficam no corpo** (proposta), sempre visíveis:

| Arma | Lugar |
|---|---|
| Âncora do Afogado | Costas, na diagonal, corrente enrolada no tronco; faz barulho ao correr e assusta a caça |
| Costela | Arco atrás do quadril; lâminas dos dois lados do cinto |
| Língua de Rán | Enrolada no antebraço direito, como bracelete de água |
| Livro de Pele | Cinto, por corrente; flutua ao abrir |
| Arco de caça | Costas, com a aljava |

- Encaixes ajustados por armadura, para não atravessar galhada, dragão ou peles.
- Quantidade carregada (aprovado): **duas armas por vez**. As demais ficam na sela da Hríma, no baú de casa ou no acampamento, onde se faz a troca. O Livro de Pele e o arco de caça contam como arma.

**Focar no alvo:** câmera e golpes seguem o inimigo; mouse ou analógico direito para o lado troca; se o alvo morre, passa ao próximo ou solta; nos colossos, foca o ponto fraco quando exposto.

**Mirar para atirar** (proposta): com arma de longe na mão, o botão de defender vira mira e o golpe leve dispara. Câmera no ombro com ponto central; segurar o disparo puxa mais a corda; flecha cai com a distância e sofre vento leve; funciona andando devagar, agachado e montado; combina com Sopro Parado; ajuda leve no controle, desligável. Com arco na mão não há bloqueio, só esquiva.

**Os dois arcos** (aprovado)

| | Arco de caça | Costela |
|---|---|---|
| Tipo | Madeira, comum, desde o começo | Osso de colosso, mágica, depois de um colosso |
| Flechas | Limitadas: fabricar, comprar ou recolher | Formadas por osso e runa; sem munição, gastam fôlego |
| Uso | Caça: silencioso, preserva a pele | Luta: forte, brilha, assusta animais e estraga a pele |

### Controles
Poucos botões; o resto vem de contexto e de segurar.

| Ação | Teclado e mouse | Controle (Xbox) |
|---|---|---|
| Mover, câmera | WASD, mouse | Analógicos |
| Leve / forte (segurar carrega) | Botão esq. / Ctrl + botão esq. | RB / RT |
| Defender, aparar | Botão dir. | LB |
| Pular (segurar no ar plana, depois do Templo do Vento) | Espaço | A |
| Esquivar (segurar corre) | Shift | B |
| Mudar forma da arma | Q | Y |
| Interagir, escalar, finalizar | E | A, quando houver algo por perto; senão pula |
| Roda: armas, poções, magias | Tab (segurar) | LT (segurar) |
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
  - Baú sem limite de peso, troca de roupa com espelho, fogão, bancada de poções.
  - Cresce com o jogo: cômodos, móveis, troféu de cada colosso, estábulo, poleiro de Kári.
  - Moradores visitam, trazem presentes e convites para eventos.
  - Longe de casa: acampamento com fogueira e pedras rúnicas despertas também permitem descansar e salvar; não dá para salvar em combate.
- **Mercante:** Orm Dente-Podre, só à noite, em becos. Compra partes de monstros e remédios. Paga bem e nunca explica para quem revende.
- **Facções:** Jarlado (ordem), Guilda dos Caçadores (ofício), Filhos da Maré (culto a Rán-Mor). Reputação muda preços, falas, acessos e quem ataca você.
- **Armaduras:** 25 estilos × 5 partes (cabeça, tronco, braços, cintura, pernas) = 125 peças, que podem ser misturadas. Definidas por tabela de dados.

  | Peso | Estilos |
  |---|---|
  | Leve | Trapos do Afogado (inicial), Caçador, Pescador, Corvo, Raposa Branca, Vættir, Andarilho, Sedentos, Völva |
  | Média | Guarda de Skarnvik, Lobo, Velas Negras, Capitão (a antiga de Halvard), Álfar, Huldra, Javali Cicatriz, Escama de Jorunn |
  | Pesada | Dvergar, Troll, Urso, Jarl, Cinza de Hrimgar, Forja Viva, Rei sem Sepultura, Galhada de Skadvarg |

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
  | Corvo | Penas em um braço, crânio de corvo, cauda de penas | Peito, um braço | Esquiva deixa penas que confundem |
  | Raposa Branca | Capuz com orelhas, casaco aberto, cauda | Peito, um braço | Protege do frio, abafa passos |
  | Vættir | Musgo vivo, casca de bétula, flores que abrem ao sol | Ombros, abdômen | Luz; plantas curam mais |
  | Andarilho | Faixas cruzadas, manta enrolada, amuletos de cada vila | Braços, laterais | Mercadores dão preço melhor |
  | Sedentos | Couro vermelho fino, gargantilha de prata, laços | Costas, peito | Sangue; golpes devolvem vida |
  | Völva | Ossos de pássaro, faixas de linho escuro, runas pintadas na pele | Braços, abdômen, costas | Esquiva deixa uma cópia por um instante |
  | Guarda de Skarnvik | Couro da vila, faixa azul, ombreira de escudo | Braços | Moradores ajudam na luta |
  | Lobo | Cabeça de lobo, tiras no peito, saia de pele | Peito, braços, costas | Fúria enche mais rápido |
  | Velas Negras | Meia couraça, meio escudo, vela rasgada | Meio peito, braços | Fôlego na água e no convés |
  | Capitão | Placas de couro, proa de dragão, medalhão | Meio peito, braços | Quem o conheceu reage |
  | Álfar | Madeira clara curvada como folhas, fio de prata | Ombros, laterais | Esquiva perfeita dura mais |
  | Huldra | Casca oca nas costas, raízes no braço, cauda de couro | Peito, costas | Veneno; raízes prendem |
  | Javali Cicatriz | Presas no ombro, crina nas costas, couro costurado | Braços, abdômen | Investida derruba |
  | Escama de Jorunn | Escamas de serpente em espiral por um lado do corpo | Lado oposto inteiro | Água; golpes criam ondas |
  | Dvergar | Placas geométricas, forja acesa no peito | Braços | Raio; aparar solta faísca |
  | Troll | Pedra e ferro bruto amarrados com corrente | Meio peito | Não cai com golpes leves |
  | Urso | Pele de urso sobre malha, garras de ferro | Um braço | Mais vida |
  | Jarl | Aço e bronze completos, túnica azul | Só rosto | Defesa equilibrada |
  | Cinza de Hrimgar | Ferro queimado com fendas de gelo e cinza | Abdômen | Resiste a frio |
  | Forja Viva | Placas quebradas com metal derretido entre elas | Peito, um braço | Fogo; aquece com golpes |
  | Rei sem Sepultura | Coroa partida, aço antigo, vazios com sombra | Costas | Sombra; ecos repetem golpes |
  | Galhada de Skadvarg | Aço branco, galhada de gelo que cresce na luta | Um braço | Gelo; atrasa inimigos |
  - **Com elemento no ataque (8):** Escama de Jorunn (água), Galhada de Skadvarg (gelo), Forja Viva (fogo), Dvergar (raio), Huldra (veneno), Sedentos (sangue), Vættir (luz), Rei sem Sepultura (sombra). Efeito cresce com 2, 4 e 5 peças do estilo.
  - **Peso:** leve esquiva mais longe; média equilibra; pesada resiste a ser interrompida. Nenhum é o melhor.
  - **Aprimorar**, 5 níveis por peça: 1 a 3 no ferreiro com couro, metal e moeda; 4 com parte de monstro; 5 com relíquia de colosso. Cada nível muda o visual.
  - **Alterar:** até 3 runas por peça (defesa, fôlego, elemento, sorte), reforço (pele contra frio, placa contra corte), tintura, desgaste, peles e enfeites.
  - Aprimoramento pode ser transferido para outra peça do mesmo tipo; nada é perdido ao trocar de estilo.
  - Peças quebram visualmente em lutas longas e se consertam no acampamento, sem perder o item.
- **Poções:** base + parte de monstro + erva; misturas erradas têm efeito real.

### Colheita, cozinha, alquimia e acampamento
Pedido: colher peles de animais, monstros e bosses, carne para vários pratos, plantas para alquimia, e acampar com a liberdade de Red Dead Redemption 2. Números e nomes são proposta.

**Colheita**

| Origem | O que dá | Regra |
|---|---|---|
| Animais | Pele, carne, osso, gordura, chifre, pena | Qualidade ruim, boa ou perfeita, conforme a arma, o lugar do golpe e a saúde do animal |
| Monstros | Couro, glândula, garra, essência | A parte quebrada na luta é a parte colhida; Orm paga mais |
| Colossos | Uma relíquia única cada | Matar dá material de carne; selar dá material de runa. Nunca se perde |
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

**Povos e criaturas fantásticas** (pedido: fadas, ogros, elfos, vampiros e outros; a versão nórdica é proposta)

| Pedido | No jogo | Papel |
|---|---|---|
| Fadas | **Vættir**, espíritos pequenos de luz, pedra e musgo | Guiam a segredos, trocam favores, pregam peças em quem corta árvore à toa |
| Elfos | **Álfar**, altos, calmos, de pele com brilho de gelo | Cidade escondida; ensinam magia de runas; nunca mentem, mas omitem |
| Ogros | **Trolls**, enormes, com musgo e pedra no corpo | Alguns atacam, outros negociam; um deles cobra pedágio numa ponte e joga charadas |
| Vampiros | **Os Sedentos**, nobres afogados que bebem calor, não sangue | Corte noturna elegante; missões de intriga; apagam fogueiras por onde passam |
| Anões | **Dvergar**, ferreiros das minas | Forja, armaduras elementais, trabalho pesado bem pago |
| Outros | **Huldra** (dama da floresta), **Nøkk** (músico dos rios), **Mara** (traz pesadelos) | Encontros raros, com solução por conversa ou luta |
| Inimigos comuns | **Draugr** (etapa 1) | Mortos que guardam templos e ruínas |

- Nenhum povo é só vilão: todos têm alguém para conversar, uma missão e um motivo.
- Eles vivem escondidos. Moradores contam histórias, e só alguns acreditam.
- Aparecem com a etapa 2 (Vættir, trolls), 3 (Dvergar, Álfar) e 4 (Sedentos, Huldra, Nøkk, Mara).
- Na etapa 1, há um único sinal: uma luz de Vættir na mata, que some se o jogador correr até ela.

**Yrsa, a Völva do Pântano** (aprovada pelo usuário como aliada estranha)
- Vidente de idade impossível: jovem de manhã, muito velha à noite. Cajado de ferro, ossos de pássaro no cabelo, um olho pintado na palma.
- Referência: `docs/referencias/yrsa.png` (jovem, velha e a casa; forma e cores, acabamento final realista).
- **Visual** (proposta): cabelo ruivo-escuro de manhã e branco à noite, curvada quando velha; olhos verde-água iguais nas duas idades. Vestido de lã verde, manto azul com pedras na barra e gola de pele preta, coroa de ossos de pássaro, pintura azul no rosto. Cajado de ferro com uma vela azul na ponta.
- A idade muda aos poucos com a hora do dia do jogo, sem cena de transformação.
- Vive na região da Vila das Velas, em uma casa sobre raízes que anda pelo pântano; achá-la exige seguir velas azuis na água.
- Nem boa nem má: nunca mente, mas nunca avisa do perigo. Não é inimiga e não pode ser morta.
- **Destino:** joga ossos e algo pequeno muda no mundo no dia seguinte. Nunca prejudica as vilas.
- **Troca, não vende:** pede uma lembrança, um segredo ou o som da risada por um dia. Toda troca é explicada antes e pode ser desfeita com ela.
- **Yrsa e Kári** (aprovado): já se conheciam e não se suportam. Ela o chama de "galinha"; ele finge que não ouviu. É humor leve, e um defende o outro quando importa.
- **Falas de referência:** "Você chegou tarde. Ou eu cheguei cedo. Com esta casa, nunca sei." / "Não minto, afogado. Você é que não perguntou." / "Fico com sua risada até amanhã. Não se preocupe, vou usar com cuidado."
- **Poções proibidas:** fortes, com efeito colateral (ver no escuro faz os mortos verem Halvard).
- **Missões:** 1. *Três velas*, achar a casa sem entrar na água. 2. *O que você me daria?*, trocar algo e viver sem aquilo por um tempo. 3. *As irmãs*, luta contra uma das duas irmãs dela, bruxa de ilusões e cópias.
- **Recompensa:** armadura Völva. **Entrega:** etapa 4, com a região.

**Regiões e recompensas de vila** (pedido: criaturas com região própria e missões secundárias; cada vila recompensa com espaço, item, moeda ou moradia. Tabela aprovada pelo usuário)

| Região | Quem vive lá | Missão secundária | Moradia | Recompensa única |
|---|---|---|---|---|
| **Skarnvik**, costa | Humanos | Reerguer o cais | Cabana | +1 espaço de item rápido |
| **Musgo Velho**, floresta | Vættir, Huldra | Achar a luz que se perdeu do bando | Casa na árvore | +1 espaço de poção |
| **Queixo de Pedra**, desfiladeiro | Trolls | Resolver a briga entre dois irmãos trolls por uma ponte | Caverna mobiliada | +20 de carga |
| **Fundoforja**, minas | Dvergar | Reacender o forno e tirar mineiros presos | Quarto sobre a forja | +1 espaço de runa na arma |
| **Alvheim Baixa**, geleira | Álfar | Traduzir uma canção que ninguém lembra | Torre de gelo | +1 espaço de magia ou golpe especial |
| **Vila das Velas**, pântano | Sedentos | Descobrir quem apaga o fogo dos vizinhos, e por quê | Solar noturno | +1 espaço de amuleto |
| **Rio do Violino**, vale | Nøkk, humanos | Dueto com o músico do rio | Casa-barco | Barco melhor e +1 vara de pesca |

- **Amizade em 5 níveis por região:** 1 moedas e desconto; 2 receita ou item raro; 3 moradia; 4 recompensa única; 5 armadura do povo, festa em sua homenagem e um aliado para chamar em luta.
- Cada região tem de 5 a 8 missões secundárias e um evento próprio.
- Toda moradia permite dormir, salvar, trocar de roupa e viajar; o baú é o mesmo em todas. Aluguel de quartos rende moedas.
- Recompensa nunca se perde, e nenhuma missão trava outra região.
- Etapa 1 entrega só Skarnvik, até o nível 3.

**Pets** (pedido: poder ter pet; detalhes são proposta)
- Um por vez acompanha; os outros ficam nas moradias. Kári e Hríma não contam como pet.
- **Cachorro** (fareja caça e tesouro), **gato** (acha segredos em casas, sobe no barco), **raposa-do-ártico** (rouba item de inimigo distraído), **cabra** (carrega peso e dá cabeçadas), **filhote de troll** (lendário, quebra pedra).
- Cada um chega por uma missão curta, nunca por compra. Dar nome, carinho, comida, brincar, coleiras.
- Pet pode se assustar e fugir para casa, mas não morre.

### Mar: "A Rota dos que Não Voltaram"
Pedido: missões debaixo d'água, desafios do mar, travessias, ilhas, história própria com a liberdade de Assassin's Creed Black Flag. O Kraken serve só para um susto e uma guerra. O resto é proposta.

**História.** O guerreiro acha o casco da nau que o afogou, com o nome apagado pela água, e a reconstrói. No porão há um mapa com sete ilhas, na letra dele mesmo. Alguém fez essa rota antes, e ele não lembra. Cada ilha tem uma página do diário de bordo.

| Capítulo | Missão | O que acontece |
|---|---|---|
| 1 | **Madeira Molhada** | Mergulhar no naufrágio, recuperar a quilha, refazer o barco |
| 2 | **Gente sem Porto** | Reunir a tripulação: timoneira cega que navega pelo som, carpinteiro medroso, cozinheira ex-pirata, **Nandinho**, o menino clandestino (nome escolhido pelo usuário) |
| 3 | **Ilha do Sino** | Um sino toca no fundo do mar; cidade afundada, primeira missão grande submersa |
| 4 | **O Susto** | Noite calma, mar parado. As gaivotas somem. Algo passa por baixo do barco e leva só a lanterna. Sem luta |
| 5 | **Ilha dos Relógios de Sal** | Náufragos que juram ter chegado ontem |
| 6 | **As Velas Negras** | Frota do capitão Hakon Meia-Maré disputa o mapa: perseguição, abordagem, duelo |
| 7 | **A Guerra do Kraken** | Hakon acorda o Kraken. Inimigos viram aliados por uma noite; batalha com vários barcos, tempestade e tentáculos |
| 8 | **Última Página** | A ilha que não está no mapa; o diário revela para quem a rota foi feita |

**Nandinho, o guardião do barco** (aprovado; nome, roupa e função são pedidos do usuário)
- Menino de uns 9 anos, achado dormindo em um barril de maçãs depois que a comida do barco começa a sumir e todos culpam Kári.
- **Roupa** (aprovado): **viking selvagem, limpo e muito bem-feito**, no tamanho dele: colete de couro costurado à mão, manto e saia de pele de lobo, túnica azul com barra bordada, colar de dentes, broches e disco de sol em bronze polido, cinto com runas, botas de pele e pintura azul no rosto. **Só a roupa**: sem escudo, corneta ou elmo à mostra. É a mais caprichada da tripulação; ele cuida dela todo dia e reclama se alguém encosta.
- **Aparência** (pedido): criança magra, sem barba, cabelo bagunçado, corpo inteiro, sem ferimento nem peça faltando. Detalhes propostos: pele morena, cachos escuros com uma trança fina e olhos castanhos. Referência: `docs/referencias/nandinho.png`.
- **Função** (pedido): cuida do barco quando Halvard não está. O barco fica seguro: ninguém rouba nem danifica.
- **Na volta** ele faz um relatório muito sério: o que aconteceu, quem passou, o que pescou. O casco volta um pouco consertado, e às vezes há um peixe, um item achado ou um boato que abre missão.
- **Do barco, chamado ao longe:** Halvard toca uma corneta, e a tripulação traz o barco até o cais mais próximo.
- Vem de uma terra quente do outro lado do mar, acha a neve um absurdo e procura o irmão mais velho, que fez a armadura para ele.
- Desenha no mapa os lugares visitados. Briga por comida com Kári, e os dois são grudados.
- **Nunca morre, nem se machuca, nem luta.** Em batalha, desce ao porão.

**Nome do barco** (pedido: o guerreiro esqueceu que tinha um barco, então o jogador escolhe o nome durante a missão)
- No casco só restam riscos ilegíveis. No fim do capítulo 1, o jogador entalha o nome novo em cutscene; o teclado do jogo aceita até 20 letras e há sugestões prontas.
- O nome aparece no casco, no mapa, no diário e nas legendas. Nas falas gravadas, a tripulação diz "o barco" ou "ela", para nunca soar errado.
- Pode ser trocado depois em qualquer estaleiro.
- No capítulo 8, o diário revela o nome antigo, e o jogador decide: manter o seu, voltar ao antigo ou entalhar os dois.

**Kraken:** aparece só nos capítulos 4 e 7. Não é colosso nem caça, e não volta depois. Vencer é fazê-lo recuar; ele nunca é visto inteiro.

**Navegar**
- Vento e onda importam. Remar, içar vela, virar, ancorar; a tripulação canta e comenta.
- Combate: aríete, arpões, flechas de fogo, óleo no mar; quebrar mastro, abordar, saquear ou poupar.
- Melhorar casco, vela, aríete, arpão, figura de proa e cores.
- Achados: garrafas, destroços, ilhotas, baleias, icebergs, neblina, redemoinhos, tempestade com raio.
- Desafios: corrida, pesca lendária, travessia na tempestade, comboio, caça ao tesouro, faróis para acender.
- Viagem rápida entre portos já visitados.

**Debaixo d'água**
- O guerreiro já se afogou: respira por muito mais tempo, mas o fôlego acaba e o frio limita a profundidade. Melhora com partes do corpo e armadura.
- Nadar com inércia, corrente, luz fraca, bolhas de ar em cavernas; combate lento com lança e corrente da âncora.
- Lugares: naufrágios, cidade do sino, floresta de algas, templo alagado, fossa.
- Aqui a voz da água fala mais alto, e Kári não pode acompanhar.

**Entrega:** nadar e mergulho raso na etapa 1; barco, pets e capítulos 1 a 4 na etapa 2; capítulos 5 a 8 na etapa 3, para a guerra vir depois da serpente Jorunn.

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
| Ao pousar da metamorfose | Raramente, Halvard volta com uma pena no nariz | 3 |
| Templo no céu | Jardim com cavalo de pedra e frutas brancas | 3 |
| Arena vazia | Uma flecha no chão que volta para o lugar | 4 |
| Bem escondida | Pedra de runas com o nome do criador, **Kiredtsu** (escolhido pelo usuário), entalhado em runas: ᚲᛁᚱᛖᛞᛏᛊᚢ. Ao chegar perto, as runas acendem e a legenda mostra "Kiredtsu" | 1 |

- **Chapéu de cowboy, detalhes** (aprovado): fica no galho só depois que o jogador se senta com o caçador até o sol se pôr; na manhã seguinte o caçador foi embora e o chapéu ficou. Aparece na coleção como "Chapéu de Terra Distante". Com ele, Halvard toca a aba ao cumprimentar, os moradores estranham, e ele voa em queda forte ou golpe pesado, mas sempre volta ao inventário. Pode ser usado em cutscenes, menos no prólogo gravado.
- **Easter eggs secretos** (pedido: o usuário quer descobrir jogando): em `docs/segredos/NAO-ABRIR-spoilers.md`, com a mesma regra do segredo dos povos. Só citar pelos códigos (S1, S2...) e nunca contar o conteúdo.

**Segredo dos povos** (pedido: a relação entre os povos deve ser surpresa, descoberta só jogando)
- Regra para agentes: o usuário **não quer saber** o conteúdo. Não contar em conversa, resumo, pergunta, título de tarefa nem mensagem de commit. Dizer apenas "segredo dos povos: pronto" ou "com problema".
- Escrever no plano da etapa 3, em uma seção própria de `docs/segredos/NAO-ABRIR-spoilers.md`, que já existe com os easter eggs secretos.
- Precisa: ligar pelo menos quatro povos, ter pistas espalhadas desde a etapa 2, mudar o que o jogador pensava de alguém, ter mais de uma solução e não tirar nenhuma recompensa já ganha.
- Outro agente testa essa parte. Ao usuário, pedir só opinião depois de jogar.

**Sopro Parado** (pedido: habilidade de caça em câmera lenta que mostra o ponto fraco; nome e regras são proposta)
- O guerreiro já se afogou, então sabe prender o fôlego: o som abafa como debaixo d'água, a cor esfria e o tempo cai a 25%.
- Os pontos fracos aparecem acesos: coração, pulmão e cabeça nos animais; juntas e partes colhíveis nos monstros.
- **Gasta fôlego** (ideia do usuário), a mesma barra da esquiva, da metamorfose e da Costela; no código, `Vigor`. Segurar o botão usa, soltar guarda o resto. Barra cheia dura cerca de 4 s; na caça gasta mais devagar.
- Zerar deixa o guerreiro ofegante, 1 s sem esquivar. O primeiro disparo da Costela durante o Sopro não gasta fôlego. Comida e poções aumentam o fôlego.
- Som: só o coração, mais rápido conforme o fôlego acaba.
- Evolui em 4 níveis: ver; marcar um ponto; marcar até 4 e disparar em sequência; ver rastros, cheiro e trajetória do animal.
- Recuperar os olhos (colosso 2) reduz o gasto.
- **Nos colossos** (aprovado): com o ponto fraco escondido, mostra só pistas (a brasa de Hrimgar correndo para o pescoço, a direção do uivo de Skadvarg); com ele exposto, acende o ponto. O colosso fica lento, mas não para.
- No Fácil o ponto exposto já brilha sozinho e o Sopro ajuda a mirar; no Normal, só brilha com o Sopro.
- **O Vaso** também usa o Sopro Parado contra o jogador.

**Cozinha:** 24 pratos. Assar na fogueira, cozinhar na panela, defumar. O tempo no fogo importa: cru, no ponto ou queimado. Pratos recuperam vida e fôlego e dão um bônus longo (frio, vigor, força, faro). Comer com alguém vale mais.

**Alquimia:** 20 poções e óleos de arma. Moer, ferver e misturar. Receitas se aprendem por livro, curandeira, Orm ou tentativa; misturas erradas têm efeito real.

**Acampamento**
- Montar em quase qualquer lugar plano, fora de vila, templo e combate. O terreno muda o acampamento: floresta, praia, neve, caverna.
- Montagem animada: tenda, fogueira, pele no chão, panela, varal de carne, bancada pequena.
- No acampamento: dormir até a hora escolhida, salvar, cozinhar, fazer poções, cuidar da arma, trocar de roupa, escovar o cavalo, conversar com Kári.
- Sentar perto do fogo sem fazer nada também é uma opção: Kári conta histórias da guerra, e perto da água a voz canta.
- Visitas ao acaso: viajante, músico, caçador, Orm perdido, lobo rondando, ladrão.
- Melhora com peles e materiais: tenda maior, defumador, estandarte, segundo leito.

### Céu: Os Templos Suspensos
Ideia do usuário, aprovada.
- **Origem:** construtores antigos entalharam runas nas pedras para fugir da água. É o único lugar aonde Rán-Mor não alcança: lá em cima a voz some e Halvard fica em silêncio pela primeira vez.
- **Do chão:** pedras escuras entre as nuvens, que se movem devagar pelo céu; visíveis desde cedo como promessa.
- **Chegada:** correntes gigantes presas à montanha; puxar-se com a corrente da Âncora entre pedras; correntes de vento mostradas por Kári.

| Templo | Desafio | Recompensa |
|---|---|---|
| Templo do Vento | Saltar entre pedras móveis e girar moinhos | **Metamorfose** (planar), na primeira fusão com Kári |
| Templo Virado | De cabeça para baixo: anda-se pelo teto | Runa rara |
| Templo da Tempestade | Guiar raios até as portas com a âncora | Peça da armadura Dvergar (raio) |
| Mirante Cego | Chefe: Hrafnkell, a torre de corvos | Memórias de Halvard |

- **Metamorfose** (aprovada; planar; no mundo todo; substitui as asas): Kári se funde com Halvard e o corpo dele muda para planar por pouco tempo, gastando fôlego. Segurar o botão de pular no ar começa; soltar termina. Correntes de vento fazem subir. Não acontece em interiores baixos nem durante golpes.
  - **Sem asas** (decisão do usuário, depois de ver asas grandes e asas pequenas): nenhuma asa, em nenhum tamanho. O corpo é que muda: penas pretas curtas tomam braços, peito e pernas, os dedos de uma mão viram garras e as pernas soltam um rastro de penas. Uma metamorfose imperfeita: o lado esquerdo muda mais, o direito ainda mostra pele e runas. Referência: `docs/referencias/metamorfose-kari-halvard.png`.
  - Kári mergulha atrás de Halvard e se desfaz em penas que grudam nele. Ao pousar, as penas se soltam, giram e viram Kári de novo. Entrada e saída rápidas (cerca de 0,4 s), sem tirar o controle do jogador.
  - As runas acendem e os olhos de Halvard ficam castanhos. Os dois conversam por dentro; perto do mar, silêncio. A regra de não ter capa continua.
  - As penas são uma camada por cima de qualquer uma das armaduras, para não precisar de uma versão por conjunto.
  - Enquanto fundidos, Kári não marca, não distrai e não assume a forma humana. Se estiver longe ou desligado nas opções, ele vem mesmo assim: planar nunca falha por causa dele.
  - **Primeira metamorfose:** cutscene no Templo do Vento, depois do colosso 3. O chão desaba e Kári precisa confiar nele.
  - **Sem transformação de luta** (decisão do usuário: já há muitos ataques). Com confiança alta, só o golpe de queda que já existe ganha o rastro de penas.
- **Vozes** (pedido do usuário): Halvard **bem grave**, quente e calmo; Kári com voz de **cientista maluco**: aguda, rouca, elétrica, que acelera e ri sozinha.
  - **Só legendas até 11 de janeiro de 2027** (aprovado), quando os créditos do ElevenLabs voltam. Vozes gratuitas foram testadas e recusadas pelo usuário: robóticas demais.
  - Depois: teste curto da mesma conversa (Kári e Halvard na metamorfose) com 2 ou 3 vozes para cada um; o usuário escolhe.
  - Opção para Kári: uma pessoa atua e a IA troca só o timbre. Dubladores reais servem como referência de estilo; nunca copiar a voz de alguém sem autorização.
- **Queda:** Kári segura Halvard e o devolve à última pedra segura, com pequena perda de vida.
- **Entrega** (aprovado): o **Templo do Vento** abre logo depois do **colosso 3**, com a metamorfose; os outros vêm mais tarde e o Mirante Cego é o do colosso 6. Desde o começo, os templos são vistos ao longe. O mundo precisa estar pronto para ser visto do alto e para o jogador chegar planando a lugares novos.

### Direção visual
Pedido: realismo natural, mundo menos sombrio, **sem efeito de tinta ou desenho**. Detalhes são proposta.

- Referência: natureza real da Noruega e da Islândia. Fiordes, prados floridos, bosques de bétula, cachoeiras, praias de areia preta, montanhas nevadas.
- Dias claros são o normal. Céu azul, sol entre nuvens, noites com lua, estrelas e aurora. Chuva e tempestade são acontecimentos, não o padrão.
- Cores naturais, contraste moderado, sombra sempre legível. Nada de filtro cinza permanente.
- Quatro estações por região e altitude: prado verde, outono dourado, costa ventosa, neve no alto.
- Magia como elemento real: gelo, água, faísca, brasa, vento, luz. Runas parecem gravadas e acesas de dentro.
- Efeitos exagerados só em golpes fortes, bosses e tempestades, sempre com física crível.
- O sombrio fica em momentos: templos, fundo do mar, algumas cenas da história. O contraste com o mundo claro dá força a eles.
- Colossos parecem parte da natureza: rocha, musgo, raiz, gelo, pássaros pousados.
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
- **Fôlego** (pedido): só aparece ao gastar (correr, esquivar, bloquear, planar, Sopro Parado, Costela). É um arco fino ao lado do herói; some cerca de 1,5 s depois de encher. Pisca quando falta fôlego para a ação.
- **Fúria, mana, arma e item rápido:** aparecem em luta ou ao usar, e somem depois.
- **Bússola e minimapa** (pedido): só ao explorar. Somem quando a luta começa e voltam cerca de 2 s depois que ela acaba; também ficam ocultos em cutscenes e nas lutas de colosso. Aviso de ataque fora da tela continua na luta.
- **Bússola** no topo, no centro: pontos cardeais, destino da missão com distância, marcadores do jogador, perigo e o que Kári achou.
- **Minimapa** redondo no canto inferior direito: ruas, NPCs importantes, inimigos vistos, zoom.

**Menu com abas** (LB/RB trocam)

| Aba | Funções |
|---|---|
| Inventário | Categorias, peso, ordenar, comparar, usar, largar, marcar para venda, atalho rápido |
| Equipamento | Herói em 3D girando; troca por parte do corpo; atributos; conjuntos salvos |
| Aparência | Usar o visual de uma peça com os atributos de outra; tinturas |
| Habilidades | Árvores: arma, corpo, runas, Kári; prévia em vídeo; redistribuir pontos |
| Mapa | Zoom, filtros, marcadores, viagem rápida entre pedras rúnicas |
| Missões | Principal, secundárias, guildas; escolhas feitas; missão ativa |
| Criação | Poções, comida e forja; receitas conhecidas, o que falta e onde achar |
| Diário | Bestiário, pessoas, cartas, cutscenes |

**Fora do jogo:** menu inicial, escolha de classe, continuar, 3 espaços de gravação, autosave. Configurações de vídeo, áudio, controles, idioma, legendas e acessibilidade.

## 8. Som

- Vozes em português do Brasil, com atuação natural.
  - Água: feminina, sussurrada, íntima, com camadas de água.
  - Guerreiro: masculina, grave, quente e aveludada; fala pouco.
  - Kári: humano que voltou como corvo; masculina, rouca, seca, com humor de veterano.
- Trilha em camadas que cresce com o combate e um tema por colosso.
- Vozes geradas são aprovadas por amostra antes de gravar o roteiro. Sem crédito, as falas ficam só com legenda; nunca voz sintética provisória na versão entregue.

## 9. Etapas

| Etapa | Entrega jogável |
|---|---|
| **1. Fatia completa** | Prólogo, guerreiro novo, Kári (guiar, marcar, distrair), Âncora, controles, Skarnvik com 6 NPCs principais, 25 moradores e Orm, 3 missões, caça ao cervo, lobo e lebre com arco simples e Sopro Parado nível 1, colheita com 3 qualidades, 6 plantas, 5 pratos, 4 poções, acampamento básico, Salão Soterrado, Hrimgar, clima e dia/noite, 6 cutscenes, vila viva, bússola, minimapa, abas de inventário, equipamento, habilidades, mapa e missões, casa (dormir, salvar, baú, roupas), gravação. Área de 1 km² |
| 2 | Mago, Costela, armaduras, aparência, todas as poções e pratos, acampamento completo, Hríma e a missão dela, Kári humano em combate, pets, mar capítulos 1 a 4, colossos 2 e 3, barco |
| 3 | Templo do Vento e metamorfose, facções, guildas, trabalhos, mar capítulos 5 a 8, colossos 4 e 5 |
| 4 | Yrsa e a Vila das Velas, templos Virado e da Tempestade, Mirante Cego, colossos 6 a 8 e finais |
| 5 | Mapa completo, desempenho, balanceamento, instalador |

### Imersão: sentir-se o personagem
Pedido: o jogador deve se sentir como o personagem. A lista é proposta, com o ajuste do usuário nos olhos.

| Colosso | Volta | O que muda no personagem |
|---|---|---|
| 1 | Mão | A mão de água vira mão de verdade; ele para e toca as coisas |
| 2 | Olhos | **A visão do jogador é sempre normal** (decisão do usuário): nada de tela apagada, sem cor ou embaçada. Só mudam os detalhes dos olhos do personagem, vistos de perto |
| 3 | Voz | A voz rouca fica firme; ele canta no barco e no acampamento |
| 4 | Pernas | O andar e a postura ficam mais firmes; velocidade e pulo não mudam |
| 5 | Sangue | Sente frio e calor; a comida passa a ter gosto |
| 6 | Memórias | Lugares conhecidos trazem lembranças curtas e jogáveis |
| 7 | Coração | O coração volta a bater e é ouvido pela primeira vez desde o prólogo |
| 8 | Nome | Alguém diz quem ele é |

- **O jogo não melhora por matar colossos** (correção do usuário: isso tiraria a vontade de explorar). Movimento, vibração, cores e som são completos desde a primeira hora. O que volta é história e aparência, nunca vantagem.
- **Força vem da exploração** (proposta): armas, armaduras, receitas, golpes de mestres escondidos, vida, fôlego e lembranças do passado ficam espalhados pelo mundo.
- **Explorar antes muda o colosso** (proposta): história, atalho no templo ou aliado para quem explora. A região muda depois, sem ficar melhor nem pior; nada importante se perde e o jogo avisa antes da luta final.
- **Exceção:** a metamorfose para planar vem depois do colosso 3 (a confirmar com o usuário).
- **Olhos** (proposta de detalhe): antes do colosso 2, íris pálida, com um leve véu e um reflexo de água que se move devagar. Depois, íris nítida, com a cor de verdade e brilho vivo. Ele enxerga bem o tempo todo.
- **Única exceção de tela:** o pulso do mar na cena 1, já aprovado, que some em poucos segundos.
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
Pedido: cada colosso traz um reconhecimento, bom ou mau, mas ninguém da vila reconhece o herói; só correm boatos. Os detalhes são proposta.

- **Ninguém sabe que foi ele.** Não há festa para o herói, título nem agradecimento direto. Quem foi ajudado percebe a mudança na vida, não o autor.
- **Bom ou mau** conforme matar, selar e como o jogador agiu na região. Mesmo um boato mau não faz a vila sofrer nem ficar hostil.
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
  | Colossos 1 a 7: um arco de 5 missões para cada | 35 | 21 |
  | A traição, na metade do jogo | 2 | 1,5 |
  | Campanha do mar, 8 capítulos | 8 | 7 |
  | O Vaso e o final | 3 | 2,5 |

- **Arco de um colosso** (proposta), cerca de 3 horas: (1) conhecer o lugar e quem precisa de ajuda; (2) investigar ou caçar pistas; (3) uma missão diferente de tudo antes: intriga, fuga, barco, disfarce, cerco; (4) o templo, com enigmas; (5) o colosso, matar ou selar e ver o que mudou.
- **Sem encher linguiça:** nenhuma missão principal pede juntar itens repetidos, andar por andar ou subir de nível para continuar. Se uma missão não tem ideia própria, ela sai, mesmo que a campanha encurte.
- **Campanha do mar:** passa a fazer parte da história principal; fica entre os colossos, para variar o ritmo.
- **Medir jogando:** o tempo real de cada arco é anotado em testes. O arco 1 pronto diz quanto trabalho custa uma hora de jogo; só então a meta final é confirmada.
- **Etapa 1 continua curta** (45 a 60 minutos). As outras missões do arco 1 entram na etapa 2, depois de a luta e a vila estarem aprovadas.

### Missões da etapa 1
1. **Sal na garganta** (principal): ajudar o menino que não anda; a pista da cura termina na porta do Salão.
2. **O que Orm compra** (secundária): trazer uma glândula de draugr. Vender a Orm abre o estoque proibido dele; entregar à curandeira abre uma receita nova.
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
- Gameplay Ability System para golpes, elementos e atributos; Enhanced Input; StateTree para IA; Niagara para efeitos; PCG para vegetação.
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
| Escopo enorme | Cada etapa fecha jogável antes da próxima |
