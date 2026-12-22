# PC do usuário (referência de desempenho)

| Item | Valor |
|---|---|
| Tipo | Notebook |
| Processador | Intel i7-13620H |
| Memória | 16 GB (**ponto mais apertado**) |
| Vídeo | NVIDIA RTX 5060 Laptop, 8 GB; mais Intel UHD integrada |
| Disco | 954 GB, cerca de 322 GB livres em 22/12/2026 |
| Unreal | 5.9.0 |
| Visual Studio | Community 2026; conferir na tarefa 1 se o compilador é aceito pela 5.9 |

## Regras de trabalho

- Um agente por vez compila ou usa o editor. Fechar o editor antes de compilar.
- Se faltar memória ao compilar, limitar a 6 processos em `BuildConfiguration.xml` (`MaxParallelActions`).
- Escala do editor em Alta, não Cinematográfica. Mundo carregado só na região em trabalho.
- Conferir que Unreal e jogo usam a placa NVIDIA, com o notebook na tomada.
- Meta: 60 fps em 1080p com reconstrução de imagem (TSR ou DLSS), qualidade Alta. Orçamento de vídeo: até 6,5 GB.
- Texturas de 2K por padrão; 4K só no herói e nos colossos.
- Avisar o usuário antes de qualquer download acima de 10 GB e parar se restarem menos de 100 GB livres.

## Texturas e imagem (ponto de partida; ajustar por medição)

- **Streaming de texturas** com reserva inicial de 3 GB; Virtual Textures no terreno e nos materiais grandes.
- **Mapas por material:** cor, normal, e um só arquivo com oclusão, rugosidade e metal. Compressão BC7 (cor), BC5 (normal).
- **Terreno:** camadas de neve, lama, rocha, musgo e areia misturadas por altura e inclinação, sem repetição visível.
- **Molhado, neve e sangue** por parâmetros globais do material, não por texturas novas.
- **Armaduras:** máscaras de cor e desgaste sobre materiais compartilhados; as 125 peças não têm 125 conjuntos únicos.
- **Geometria:** Nanite em rocha, construção e colosso rígido; LOD comum onde Nanite custar mais.
- **Luz:** Lumen por software e Virtual Shadow Maps; opção mais leve no menu.
- **Qualidade no menu:** Baixa, Média, Alta, Ultra, mais opção automática.
- Medir com `stat unit`, `stat streaming` e `ProfileGPU` ao fim de cada parte.
