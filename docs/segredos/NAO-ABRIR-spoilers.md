# NÃO ABRIR: contém segredos do jogo

Se você é o criador do jogo, **feche este arquivo**. Você pediu para descobrir jogando.

.

.

.

.

.

.

.

.

.

.

## Rules for agents
- Never reveal, hint at or summarise anything below in chat, questions, task titles, commit messages, changelogs, file names or test names. Report only "segredos: pronto" or "segredos: com problema". Use the codes (S1, S2...) everywhere, including asset names.
- Written in English on purpose, to avoid accidental spoilers. In-game text is Portuguese.
- Nothing here blocks progress, gives a combat advantage, harms the village, or reveals the hero's name early.
- No third-party names, characters, music or logos.
- The world is realistic (see the design). Every secret needs a possible natural explanation. The raven is an ordinary animal; Kári is a living man.
- The peoples' secret gets its own section, written in the stage 3 plan.

## Hidden easter eggs

### S1 (stage 1)
Trigger: stand still on the storm beach for 3 minutes after the fight, without touching any control.
The raven gets bored, collects pebbles and slowly lays out twelve of them in a row, then a thirteenth slightly apart. He looks at it, and scatters them with a wing if the player moves. He never reacts beyond that. (Twelve crew, one captain.)

### S2 (stage 1)
Trigger: sleep at the Skarnvik house on 24 December by the computer's clock.
On waking there is a wooden toy boat by the bed, with a carved note: "Para quem sonhou este mundo." It stays on the shelf forever. The villagers have lit extra candles that night. No date-change check; if someone cheats the clock, let them.

### S3 (stage 1)
Trigger: knock three times on the door of the one house in Skarnvik that never opens.
Day 1: nothing. Day 2: someone knocks back three times. Day 3: a plate of warm bread on the step. From then on, fresh bread every third day. Nobody in the village knows who lives there: "Que casa?" The resident is never shown or explained.

### S4 (stage 2)
Trigger: play the flute or whistle at the fjord edge on a clear night with no quest active.
A whale far away answers with a melody close to it, a little wrong. Repeating it on later nights, it gets closer to right. On the fifth night it is perfect, and a gentle old whale surfaces, looks, and leaves. Not a threat; not the Water's voice.

### S5 (stage 3)
Trigger: climb to the highest point of the map, sit down and touch nothing for one minute.
All other sound fades, the UI hides, and the raven, on his shoulder, imitates the first notes of the song the crew used to row to. He learned it as a chick. Halvard hums the rest without knowing why.

### S6 (stage 4)
Trigger: visit Yrsa's house exactly at dawn or dusk, when the two swap.
Grandmother and granddaughter are both there, laughing over a board game, wearing half the cloak each. A third chair is still warm. They say in unison: "Você perdeu por pouco. Volte ontem." Who sat there is never explained.

### S7 (stage 2 onward)
A small goat appears in the background of every region, somewhere it could not possibly have climbed. It is always the same goat, with one white ear. No achievement, no marker, never mentioned. If the player reaches it in all seven regions, it is waiting on the roof of the player's own house, permanently. Kári: "Eu não quero falar sobre isso."

### S8 (stage 5)
Trigger: after finishing the game, start a new save and let the prologue's black screen run without skipping.
The voice's first line changes once: "Você de novo. Que bom." Then everything goes on as normal. Save flag must be global, not per slot, and must not affect the filmed cutscene (caption and audio are separate tracks).

### S9 (stage 1)
Trigger: 1 chance in 200 on loading a save at a camp.
The raven is found asleep on his back, snoring, holding a stolen spoon. He wakes, sees the player watching, and pretends to be dead. The spoon joins a hidden pile behind the house; at 10 spoons a villager finally asks who has been stealing them.

## Checks
- [ ] Each trigger tested by an automated or manual test named only by its code.
- [ ] None of them can break a quest, a save or a cutscene.
- [ ] No text from here appears in menus, achievements, the diary or patch notes.
