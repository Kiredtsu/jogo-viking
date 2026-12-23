# Personagem, cenário, animais e moradores: plano de montagem

> **Para agentes:** executar no PC do usuário, tarefa por tarefa, com a skill `unreal-engine-skills-for-claude-code:unreal-mcp`. Marcar os passos. Um agente por vez usa o editor. Respeitar `docs/pc-do-usuario.md` (16 GB de memória, 8 GB de vídeo).

**Pedido do usuário (23/12/2026):** criar o personagem principal, o cenário, os animais e os NPCs.

**Objetivo:** abrir `L_Skarnvik` e andar com Halvard da praia até a vila, vendo mar, morro florido, casas, moradores e animais vivos. Sem missões ainda.

**Relação com o plano de combate:** não o substitui. A tarefa 1 (projeto) dele precisa estar pronta. Este plano usa o movimento da tarefa 4 se já existir; se não, usa o personagem Third Person padrão e troca depois. Não editar os arquivos C++ de combate aqui.

**Design:** `docs/superpowers/specs/2026-12-22-guerreiro-das-runas-design.md`

## Regras para todo conteúdo baixado
- Conferir **na página, na hora**: preço, licença para jogo comercial e versão da Unreal. As sugestões abaixo vieram de busca e **não foram confirmadas**; as páginas não abriam no ambiente em que este plano foi escrito.
- Só baixar da loja oficial (Fab, dentro do editor ou do Epic Launcher) ou do site do autor. Nunca de sites de "free download".
- **Não comprar nada.** Se só houver opção paga, mostrar até 3 ao usuário, com preço, e esperar.
- Avisar antes de baixar mais de 10 GB. Guardar em `Content/Externo/` e registrar em `docs/creditos.md`.
- Só estilo realista. Nada de desenho ou low poly.

---

### Tarefa 1: Terreno
**Arquivos prontos:** `docs/mundo/skarnvik_altura.png` (1009 × 1009, 16 bits), máscaras `skarnvik_*.png`, coordenadas em `skarnvik_lugares.json`, prévia `docs/mundo/previa.png`. Gerados por `Ferramentas/gerar_terreno.py`.

- [ ] **1.** Criar `Content/Runas/Fases/L_Skarnvik` (nível vazio com céu, sol, neblina e nuvens volumétricas).
- [ ] **2.** Importar a altura como Landscape: 1009 × 1009, escala X, Y e Z = 100, centrado em 0,0. O nível do mar é Z = 0 e o pico fica em cerca de 255 m.
- [ ] **3.** Conferir: em cada lugar do JSON, a altura do terreno difere no máximo 1 m do `Z` escrito. Se tudo estiver errado por um valor fixo, corrigir a posição do Landscape.
- [ ] **4.** Material com camadas nesta ordem de força: trilha, neve, rocha, areia preta, flores, bosque, grama. Importar as máscaras como camadas. Texturas escaneadas gratuitas, 2K, com mistura por altura.
- [ ] **5.** Mar em Z = 0 (plugin Water; se pesar demais, plano com material de água). Lago em `nivel_do_lago_Z`. Rio pelos pontos de `rio`, com cachoeira na encosta.
- [ ] **6.** Andar da praia ao morro e do morro à vila. Esperado: sem escorregar, sem buraco. Capturas nos três lugares.
- [ ] **7.** Commit: `Adiciona o terreno de Skarnvik`

### Tarefa 2: Halvard
**Referências:** `docs/referencias/halvard.png` e `halvard-desenho-original.png`. Ignorar a mão de água: a mão é inteira, com marcas de corda e faixa de linho.

- [ ] **1.** Criar `MH_Halvard` no MetaHuman Creator, dentro do editor. Homem de cerca de 38 anos, rosto comprido, maçãs marcadas, olhos cinza-azulados, olhar cansado e gentil, pele castigada de sol e sal.
- [ ] **2.** Cabelo castanho escuro, longo, com tranças gastas; barba castanha curta. Usar o que o MetaHuman traz de mais próximo; anotar o que faltar.
- [ ] **3.** Corpo: porte médio, começando **muito magro**. Criar duas versões, `Magro` e `Medio`, para a evolução.
- [ ] **4.** Cicatrizes por textura ou decal: uma da costela ao quadril; uma na cabeça, quase escondida no cabelo; marca fina de cordão no pescoço; pulsos com marcas de corda. Tatuagens do antebraço esquerdo e do peito.
- [ ] **5.** Roupa `Trapos`: calça de lã gasta, tiras de pano, cinto de corda, pés descalços. Se não houver peça gratuita boa, usar a mais simples e pedir a escolha do usuário.
- [ ] **6.** **Parar e mostrar ao usuário** 4 capturas: rosto, corpo de frente, costas e perfil, com luz de dia. Ajustar até ele dizer que é o Halvard. Não animar antes disso.
- [ ] **7.** Ligar ao personagem jogável. Conferir ombros, cotovelos e joelhos ao correr, e fps com ele na tela.
- [ ] **8.** Commit: `Adiciona Halvard`

### Tarefa 3: Natureza
- [ ] **1.** Procurar bétula, pinheiro, arbusto, samambaia, capim, flores do campo e rochas. Pontos de partida: buscar no Fab, com filtro de preço grátis, por "nordic forest", "birch" e "megascans"; e Poly Haven.
- [ ] **2.** Espalhar com PCG pelas máscaras `bosque`, `flores`, `grama` e `rocha`. Nada em cima de trilha, vila, casa ou água.
- [ ] **3.** Vento em tudo; capim que dobra quando Halvard passa.
- [ ] **4.** Praia: algas, madeira, pedras altas no mar, espuma. **Morro:** flores densas perto da trilha.
- [ ] **5.** Conferir a vista do morro: a vila precisa aparecer inteira, sem árvore na frente. Medir fps ali: 60 em 1080p com TSR, ou registrar o número e reduzir distância e densidade.
- [ ] **6.** Commit: `Adiciona a natureza de Skarnvik`

### Tarefa 4: A vila
- [ ] **1.** Procurar casa comprida viking, cais, barco, cerca, barris, redes, forja, bancas de feira. Preferir peças que se combinam. Se não houver nada gratuito e bom, montar formas simples no tamanho certo e mostrar opções pagas ao usuário.
- [ ] **2.** 14 a 18 casas em volta de `vila`, soltas e tortas, com as portas para a rua ou para o mar; praça de feira no centro; ferreiro; taverna; casa que nunca abre; cais em `cais`; a cabana de Halvard em `casa_halvard`.
- [ ] **3.** Sem torre de pedra, castelo, farol ou elmo com chifre à venda. Telhado de grama, fumaça, roupa no varal, peixe secando.
- [ ] **4.** Commit: `Adiciona a vila de Skarnvik`

### Tarefa 5: Animais
**Primeira leva:** cervo, lobo, lebre, corvo, gaivota, galinha, cabra, cachorro e a égua Hríma.

- [ ] **1.** Ponto de partida a conferir: *Animal Variety Pack*, citado na busca como gratuito, com corvo, cervo, corça, lobo e outros. Procurar à parte lebre, gaivota, galinha, cabra, cachorro e cavalo. Tudo com esqueleto e animação.
- [ ] **2.** Comportamento com StateTree: comer, andar, descansar, ouvir, fugir. Cervo e lebre fogem; lobo ronda em bando e recua de fogo; galinha corre das pessoas; cachorro segue crianças.
- [ ] **3.** **O corvo** segue Halvard de longe, pousa, some por alguns minutos e volta. Às vezes pousa no ombro.
- [ ] **4.** Lugares: cervo e lebre em `floresta`; lobo só perto do `salao`; gaivota em `praia` e `cais`; o resto em `vila`.
- [ ] **5.** Teste: 5 minutos parado olhando. Esperado: nenhum animal preso, flutuando ou dentro de parede.
- [ ] **6.** Commit: `Adiciona os animais`

### Tarefa 6: Moradores
**Primeira leva, com rosto próprio:** Kári; o menino do cais; a padeira; o ferreiro; o pescador do barco quebrado; a velha das galinhas; Orm (só à noite).

- [ ] **1.** Kári primeiro: MetaHuman de cerca de 1,40 m com proporções próprias, barrigudo, barba grisalha em duas tranças, sem a mão esquerda, tala na perna. Não usar um corpo comum só reduzido. Se o MetaHuman não permitir, avisar e mostrar alternativas. **Mostrar ao usuário antes de seguir.**
- [ ] **2.** Os outros seis, com idades e corpos diferentes. Mostrar uma folha com todos.
- [ ] **3.** 12 moradores de rotina com roupas em peças trocáveis: viking selvagem, com couro, lã, pele, tranças e pintura no rosto. Aumentar até 25 só se o fps permitir.
- [ ] **4.** Rotina simples: trabalhar, andar, conversar, sentar, comer, dormir. Todo morador olha para Halvard quando ele passa perto; Halvard olha para quem o chama.
- [ ] **5.** Longe, usar versão simples. Medir fps no meio da feira.
- [ ] **6.** Commit: `Adiciona os moradores`

### Tarefa 7: Passeio com o usuário
- [ ] **1.** Som por distância: mar, vento, pássaros, martelo, feira.
- [ ] **2.** Quatro horários: manhã, meio-dia, fim de tarde e noite.
- [ ] **3.** O usuário anda livre por 10 minutos. Perguntar: Halvard é ele? Dá vontade de morar na vila? O que parece falso?
- [ ] **4.** Commit: `Fecha o primeiro passeio em Skarnvik`

## Pronto quando
- O usuário aprovou Halvard e Kári por imagem e no jogo.
- Dá para ir da praia à vila sem tela de carregamento nem ficar preso.
- 60 fps em 1080p no morro e na feira, ou o número real registrado e um plano para chegar lá.
- Todo conteúdo externo está em `docs/creditos.md`, com licença conferida.
