# Cena 2: A praia na tempestade

**Proposta, aguardando aprovação do usuário.** Vem logo depois da caminhada no fundo do mar.

- **Duração:** filme de 30 s, luta jogável de 3 a 5 minutos, filme de 50 s.
- **Lugar:** praia de areia preta, pedras altas no mar, casco quebrado, chuva e raios. Referência: `docs/referencias/prologo-cenario.png`.
- **Ensina:** pegar a Âncora do Afogado, golpe leve e forte, defesa, esquiva, corrente e Kári distraindo.
- **Regra do nome:** ninguém diz "Halvard". Kári quase diz e se cala.
- **Regra da água:** Kári não fala enquanto o mar está perto. O jogador só entende no fim da cena.

## Parte A: sair do mar (filme, 30 s)

| # | Tempo | Imagem | Som e legenda |
|---|---|---|---|
| 1 | 0–8 s | A cabeça dele sai da água entre ondas enormes. O barulho da tempestade explode depois do silêncio do fundo | Vento, trovão, ondas |
| 2 | 8–15 s | Uma onda o joga na areia preta. Ele tosse **água demais**, muito mais do que caberia em um homem | Tosse, chuva |
| 3 | 15–22 s | Um relâmpago mostra um corvo em um poste, com uma argola de bronze na perna. Ele encara o homem e não faz som nenhum | Trovão; o corvo em silêncio |
| 4 | 22–30 s | Outro relâmpago: uma âncora cravada em um casco quebrado. A mão de água puxa sozinha na direção dela | As runas da mão e as da âncora pulsam juntas. **O jogador controla** |

## Parte B: a luta (jogável)

1. **A âncora.** O jogador anda até o casco e a arranca. A corrente se enrola na mão de água e a segura firme: é por isso que a mão consegue pegar peso.
2. **O primeiro draugr** sai da onda, devagar, com algas e cota enferrujada. Ensina golpe leve e forte. A voz sussurra na espuma: *"Eles também sentiam frio. Nem todos eu quis costurar."*
3. **O segundo** ataca primeiro, com aviso claro. Ensina defender e esquivar.
4. **Os dois últimos** vêm juntos. A corrente puxa um; Kári mergulha e bica os olhos do outro, sem dizer nada. Primeira ajuda do amigo.
5. **Sem morrer no tutorial:** se a vida acaba, uma onda cobre a tela e o devolve de pé no começo daquele draugr. *"Ainda não."*

As dicas de botão aparecem uma por vez, somem depois do acerto e podem ser desligadas. Depois da luta, 1 draugr extra e opcional guarda um baú na ponta da praia.

## Parte C: longe da água (filme, 50 s)

| # | Tempo | Imagem | Som e legenda |
|---|---|---|---|
| 1 | 0–10 s | O corvo voa até uma trilha entre as pedras, para e olha para trás: "venha" | A chuva enfraquece |
| 2 | 10–20 s | Os dois sobem. A cada passo o som do mar fica menor, até sumir. O corvo confere a praia lá embaixo | Silêncio, vento leve, pingos |
| 3 | 20–28 s | O corvo pousa em uma pedra, na altura do rosto dele. Os dois se olham | **Kári:** *"Dez anos. Você demorou."* |
| 4 | 28–40 s | Ele dá um passo para trás e ergue a âncora | **Ele:** *"Você fala."* / **Kári:** *"Só quando ela não ouve. E olha só você! Duas pernas, dois olhos, um braço e... meio! Dá para trabalhar!"* |
| 5 | 40–50 s | Ele abaixa a âncora. Kári abre o bico para dizer o nome, para, e olha para o mar | **Ele:** *"Você sabe quem eu sou?"* / **Kári:** *"Sei."* Pausa. *"Está com fome? Eu estou sempre com fome."* O sol aparece entre as nuvens. **O jogador controla** e começa o caminho para Skarnvik |

## O que a cena planta
- **A argola de bronze** volta quando Kári aparece como homem.
- **O silêncio do corvo** ensina que, quando ele se cala, a água está ouvindo.
- **Kári foge da pergunta.** Ele esconde algo, e a piada é a desculpa.
- **As runas da âncora** têm a mesma letra das runas da nau da cena 1.

## Produção na Unreal
1. Depende do plano de combate: Âncora, draugr e Kári distraindo. Montar a praia só quando os três funcionarem na arena.
2. Rascunho dos dois filmes com bonecos simples; o usuário aprova o ritmo antes do acabamento.
3. **Mar:** ondas grandes ao longe, simples; perto da areia, ondas com espuma e alcance fixo, para a luta não ser atrapalhada.
4. **Relâmpagos:** acendem o cenário por menos de 0,3 s, nunca em sequência rápida, com opção "Relâmpagos suaves" no menu.
5. Areia e roupa molhadas, com pegadas que a onda apaga.

## Pronto quando
- [ ] O usuário aprovou o ritmo dos dois filmes no rascunho.
- [ ] Dá para vencer os quatro draugr obrigatórios só no teclado/mouse e só no controle.
- [ ] Quem ignora as dicas também consegue passar.
- [ ] Kári não diz nem uma palavra na praia.
- [ ] 60 fps no PC do usuário em 1080p durante a luta; se não, registrar o número real e corrigir.
- [ ] Pular cada filme leva ao mesmo ponto do jogo.
