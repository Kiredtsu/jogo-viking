# PC do usuário (referência de desempenho)

| Item | Valor |
|---|---|
| Tipo | Notebook |
| Processador | Intel i7-13620H |
| Memória | 16 GB (**ponto mais apertado**) |
| Vídeo | NVIDIA RTX 5060 Laptop, 8 GB; mais Intel UHD integrada |
| Disco | 954 GB, cerca de 322 GB livres em 22/12/2026 |
| Unreal, Visual Studio | A conferir na tarefa 1 |

## Regras de trabalho

- Um agente por vez compila ou usa o editor. Fechar o editor antes de compilar.
- Se faltar memória ao compilar, limitar a 6 processos em `BuildConfiguration.xml` (`MaxParallelActions`).
- Escala do editor em Alta, não Cinematográfica. Mundo carregado só na região em trabalho.
- Conferir que Unreal e jogo usam a placa NVIDIA, com o notebook na tomada.
- Meta: 60 fps em 1080p com reconstrução de imagem (TSR ou DLSS), qualidade Alta. Orçamento de vídeo: até 6,5 GB.
- Texturas de 2K por padrão; 4K só no herói e nos colossos.
- Avisar o usuário antes de qualquer download acima de 10 GB e parar se restarem menos de 100 GB livres.
