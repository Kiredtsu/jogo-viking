# O Guerreiro das Runas: design

Status: **proposta, aguardando aprovação**. "Pedido" marca o que foi pedido; "Proposta" marca o que foi preenchido por Claude e pode ser trocado.

## 1. Intenção

Pedido: RPG de ação nórdico, sombrio, em mundo aberto, em Unreal Engine 5, só para PC (teclado/mouse e controle). Combate com peso inspirado em God of War, bosses colossais com ponto fraco, escolhas com consequência, efeitos exagerados com movimento suave.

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

Escolhida: mistura das três ideias. Cada boss devolve uma parte do corpo, cura alguém e apodrece uma região. O que segue é proposta.

### Prólogo: "Afogado"
1. Tela preta, água. Uma voz de mulher sussurra: *"Você ainda está quente. Que desperdício."*
2. O guerreiro acorda no fundo de um fiorde. Sob a armadura não há corpo, só água escura e runas. Ele não lembra o próprio nome.
3. A voz oferece um trato: *"Oito me roubaram. Oito têm pedaços de você. Traga o que é meu, e eu devolvo o que é seu."*
4. Ele anda no fundo do mar entre barcos afundados (tutorial de movimento) e sai na praia sob tempestade (tutorial de combate).
5. Chega a Skarnvik. A vila o reconhece, e tem medo. Ninguém diz por quê.

### A verdade, revelada aos poucos
- A voz é **Rán-Mor**, a Mãe Afogada. Os oito colossos são os selos que a prendem.
- O guerreiro criou os selos: entregou uma parte do próprio corpo para cada um.
- As curas são reais, mas cada pessoa curada vira uma porta para ela. Começa com sede, depois sonhos iguais, depois a voz dela na boca deles.
- Quando o corpo estiver completo, é ela quem vai vesti-lo.

### O corvo
Pedido: a água continua como voz misteriosa; o corvo é um amigo antigo de guerra, ajuda em alguns momentos e é útil no jogo. O resto é proposta.

- **Kári** lutou ao lado do guerreiro e morreu na mesma noite. Voltou como corvo e lembra o que o guerreiro esqueceu.
- A água mente com doçura; Kári diz a verdade, mas esconde uma parte: ele ajudou a criar os selos.
- Ele não fala perto da água, porque ela escuta. Esse silêncio também avisa o jogador do perigo.
- **Exploração:** voa até o objetivo, marca caça, ervas e inimigos vistos do alto, e acha segredos.
- **Combate:** distrai um inimigo ou bica os olhos para abrir a guarda; tem tempo de recarga.
- **Bosses:** circula perto do ponto fraco se o jogador demorar a descobrir. Pode ser desligado.
- **Vila:** rouba chaves e objetos pequenos, e avisa quando alguém o segue.
- **Evolução:** a confiança dele muda com as escolhas. Matar muitos colossos o afasta; selar o aproxima e libera ajudas novas.
- **Colosso 6:** a torre de corvos é feita dos companheiros mortos dos dois; Kári se recusa a atacar.
- **Finais:** em O Vaso, só ele percebe que não é mais você. Em O Nono Selo, fica de guarda. Em A Maré, luta ao seu lado.

### Os oito colossos

| # | Colosso | Templo | Ponto fraco | Devolve | Cura | Consequência |
|---|---|---|---|---|---|---|
| 1 | **Hrimgar**, gigante de cinza com um templo nas costas | Salão Soterrado | Brasa na nuca, exposta quando o martelo prende no chão | Mão direita | Menino que não andava | A maré sobe em Skarnvik |
| 2 | **Skadvarg**, loba de galhada e gelo | Bosque Partido | Runa na língua, visível só no uivo | Olhos | Curandeira cega | A caça foge, começa a fome |
| 3 | **Jorunn**, serpente do porto | Farol Afundado | Escama virada, só de barco | Voz | Cantor mudo | Pescadores somem à noite |
| 4 | **Os Gêmeos Ymrsson**, um corpo e duas vontades | Ponte dos Enforcados | O reflexo na água, não o corpo | Pernas | Irmãos rivais | A guerra das facções começa |
| 5 | **Eldmóðir**, forja viva | Forja sem Fogo | Resfriada pela chuva, trinca no peito | Sangue | Vila com febre | Rios quentes, peixes mortos |
| 6 | **Hrafnkell**, torre de corvos | Mirante Cego | O único corvo branco | Memórias | Velha que esqueceu a filha | As noites ficam mais longas |
| 7 | **O Rei sem Sepultura**, cavaleiro montado | Cemitério dos Navios | A sombra dele ao pôr do sol | Coração | O filho do jarl | Os mortos andam |
| 8 | **Você**, a última guarda | Fundo do fiorde | Tudo o que você não aprendeu a defender | Nome | Ninguém | Define o final |

### Finais
- **O Vaso:** corpo completo; ela veste o guerreiro e anda até a vila. Ninguém nota a diferença.
- **O Nono Selo:** ele devolve tudo, os curados perdem a cura, e ele volta ao fundo por vontade própria.
- **A Maré:** ele recusa os dois lados e a enfrenta. Exige ter poupado colossos ou curado as pessoas por outros meios.

Cada colosso pode ser **morto** ou **selado de novo** (mais difícil, sem parte do corpo, com outra recompensa).

## 4. Personagem

- Fiel ao desenho: elmo de máscara com dois chifres, ombreira de placa rasgada no ombro direito e pele no esquerdo, túnica rasgada sem mangas, abdômen exposto com runas, cinto de medalhões, saia de tecido em camadas, braçadeiras de placa afiada, perneiras trançadas com pele, contas e medalhão pendurados.
- **Sem capa.**
- As partes vazias aparecem como água escura com runas; cada boss vencido devolve pele visível.
- Movimento: motion matching (partidas, freadas, giros, encostas), IK de pés, tecido e contas com física.
- **Classes** no início: **Guerreiro** (peso, aparar, fúria) ou **Mago das runas** (distância, mana, desenhar runas em sequência). Mesma história, falas e reações próprias.

## 5. Combate

- Golpe leve, forte e carregado; aparar no tempo certo; esquiva; atordoar e finalizar; mirar alvo.
- Peso: pausa no impacto, tremor direcional, reação do inimigo pelo lado do golpe.
- Dificuldade justa: todo ataque tem aviso visual e sonoro. Três dificuldades e assistências.
- Bosses: escalar partes do corpo, quebrar o cenário, três fases, um ponto fraco a descobrir. Dano forte só no ponto fraco.

### Armas
Trocam de forma no meio do combo. As demais surgem de cada colosso.

| Arma | Formas | Diferencial |
|---|---|---|
| **Âncora do Afogado** | Martelo / âncora com corrente | Puxa inimigos e a si mesmo |
| **Costela** | Arco / duas lâminas | Dispara e parte ao meio na esquiva |
| **Língua de Rán** | Chicote de água / lança de gelo | Congela no golpe final |
| **Livro de Pele** (mago) | Runas soltas / círculo | A ordem das runas muda a magia |

### Controles
Poucos botões; o resto vem de contexto e de segurar.

| Ação | Teclado e mouse | Controle (Xbox) |
|---|---|---|
| Mover, câmera | WASD, mouse | Analógicos |
| Leve / forte (segurar carrega) | Botão esq. / Shift + botão esq. | RB / RT |
| Defender, aparar | Botão dir. | LB |
| Esquivar (segurar corre) | Espaço | B |
| Mudar forma da arma | Q | Y |
| Interagir, escalar, finalizar | E | A |
| Roda: armas, poções, magias | Tab (segurar) | LT (segurar) |
| Usar item rápido | R | X |
| Comando ao corvo | F | Direcional para cima |
| Mirar alvo | Botão do meio | R3 |
| Mapa, inventário, missões | M (abas) | View |
| Pausa e configurações | Esc | Menu |

Todas as teclas podem ser remapeadas.

## 6. Mundo

- Mapa final: World Partition, alvo de 8 × 8 km (64 km²), na escala pedida, entregue **região por região**. Uma região só abre quando tem conteúdo.
- Dia e noite, nascer e pôr do sol, chuva, raio, neve, vento em árvores e tecido, água que reage a passos, mar com ondas e barco navegável, insetos no chão.
- Fauna hostil e mansa com rotina, fuga e bando. Caça: rastrear, abater, tirar pele (a qualidade depende do golpe), vender, cozinhar, forjar.
- Vilas com rotina por hora, mercado, trabalhos leves (pesca, entrega, lenha) e pesados (mina, estaleiro, coveiro).
- **Mercante:** Orm Dente-Podre, só à noite, em becos. Compra partes de monstros e remédios. Paga bem e nunca explica para quem revende.
- **Facções:** Jarlado (ordem), Guilda dos Caçadores (ofício), Filhos da Maré (culto a Rán-Mor). Reputação muda preços, falas, acessos e quem ataca você.
- **Armaduras:** 24 estilos × 5 partes (cabeça, tronco, braços, cintura, pernas) = 120 peças, definidas por tabela de dados. Oito estilos têm elemento no ataque: gelo, fogo, raio, veneno, água, sangue, luz, sombra.
- **Poções:** base + parte de monstro + erva; misturas erradas têm efeito real.

## 7. Interface

Menu inicial, novo jogo com classe, continuar, 3 espaços de gravação e autosave. HUD mínimo que some fora de combate: a vida é água dentro de uma runa, vigor em arco, medidor de fúria/mana. Configurações: vídeo, áudio, controles, idioma, legendas e acessibilidade.

## 8. Som

- Vozes em português do Brasil, com atuação natural.
  - Água: feminina, sussurrada, íntima, com camadas de água.
  - Guerreiro: masculina, grave, quente e aveludada; fala pouco.
  - Kári: masculina, rouca, seca, com humor de veterano.
- Trilha em camadas que cresce com o combate e um tema por colosso.
- Vozes geradas são aprovadas por amostra antes de gravar o roteiro. Sem crédito, as falas ficam só com legenda; nunca voz sintética provisória na versão entregue.

## 9. Etapas

| Etapa | Entrega jogável |
|---|---|
| **1. Fatia completa** | Prólogo, guerreiro novo, Kári (guiar, marcar, distrair), Âncora, controles, Skarnvik com 6 NPCs e Orm, 3 missões, caça ao cervo e lobo, Salão Soterrado, Hrimgar, clima e dia/noite, menus e gravação. Área de 1 km² |
| 2 | Mago, Costela, armaduras, poções, colossos 2 e 3, barco |
| 3 | Facções, guildas, trabalhos, colossos 4 e 5 |
| 4 | Colossos 6 a 8 e finais |
| 5 | Mapa completo, desempenho, balanceamento, instalador |

### Missões da etapa 1
1. **Sal na garganta** (principal): descobrir por que a vila teme você; termina na porta do Salão.
2. **O que Orm compra** (secundária): trazer uma glândula de draugr. Vender a Orm ou entregar à curandeira muda quem adoece.
3. **Pele limpa** (Caçadores): abater um cervo sem estragar a pele; pagar à guilda ou alimentar uma família muda a recepção na vila.

### Pronto quando
- Um jogador novo termina a etapa em 45 a 60 minutos.
- Hrimgar é vencido sem dano injusto: todo golpe pode ser evitado.
- Tudo jogável só no controle e só no teclado/mouse.
- 60 fps em 1080p no PC do usuário, com ajuste automático de qualidade.
- Sair e voltar mantém o progresso e as consequências.

## 10. Técnica (decisões de Claude)

- Unreal 5.8 se for a versão instalada, por causa do servidor MCP oficial. Outra versão exige rever a conexão.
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
| Escopo enorme | Cada etapa fecha jogável antes da próxima |
