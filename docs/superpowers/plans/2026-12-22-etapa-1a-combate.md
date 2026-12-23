# Etapa 1A: Combate jogável. Plano de implementação

> **Para agentes:** SUB-SKILL OBRIGATÓRIA: use superpowers:subagent-driven-development (o usuário pediu agentes dedicados) para executar tarefa por tarefa. Marque os passos (`- [ ]`). Para agir no editor, use a skill unreal-engine-skills-for-claude-code:unreal-mcp.

**Objetivo:** uma arena simples onde o guerreiro anda, luta com o machado longo, defende, apara, esquiva, mira e vence saqueadores com ajuda do corvo, no teclado e no controle.

**Arquitetura:** as regras de luta são funções C++ puras, testadas sem abrir uma fase. O personagem, os inimigos e o corvo usam essas regras. Vida e vigor ficam no Gameplay Ability System; animação, efeitos e montagem ficam em Blueprints e dados.

**Tecnologia:** Unreal Engine 5.9, C++, Gameplay Ability System, Enhanced Input, Motion Matching, StateTree, Niagara, UMG.

**Design:** `docs/superpowers/specs/2026-12-22-guerreiro-das-runas-design.md`

## Mudança de 23/12/2026: mundo real, armas reais

O jogo não tem fantasia, armas especiais nem fúria. Para este plano:
- **A Âncora do Afogado virou o machado longo.** Mesmos 9 golpes, números, testes e estrutura; mudam os nomes, a aparência e as animações. `Martelo` = pegada curta; `Corrente` = pegada longa.
- **CF** agora engancha com a ponta de baixo do machado: puxa um inimigo leve por até 1,5 m; contra pesado, abre a guarda e não puxa o herói.
- **Fúria não é construída.** Se já existir, desligar a ativação e tirar da tela; remover o código e os testes `Runas.Furia.*` em um commit próprio.
- **Inimigo:** saqueador humano do clã de Hakon, alguns com máscara de osso. Nomes de código e pastas `Draugr` podem ficar, se já existirem; se não, usar `Saqueador`.
- **O corvo** é um animal comum; não fala. Kári é um homem e não entra neste plano. `ARunasCorvo` continua igual.
- Nada de água viva, runa acesa ou brilho mágico.
- Tarefa já pronta: não refazer. Fazer só o ajuste acima e rodar todos os testes.

## Divisão da etapa 1

A etapa 1 tem sistemas independentes demais para um plano só. Cada parte abaixo fecha jogável e ganha o próprio plano quando a anterior for aprovada.

| Parte | Entrega |
|---|---|
| **1A (este plano)** | Combate na arena |
| 1B | Guerreiro fiel ao desenho, tecido, mão ferida e tatuagens |
| 1C | Praia e arredores: mar, vento, chuva, raio, dia/noite, insetos, cervo, lobo, lebre, arco, Sopro Parado, caça, colheita, cozinha, remédios e acampamento |
| 1D | Skarnvik viva, casa do guerreiro, Orm, 3 missões, reputação, gravação, menus, bússola e minimapa |
| 1E | Salão Soterrado e Hrimgar, matar ou poupar |
| 1F | Prólogo, 6 cutscenes, vozes, trilha, desempenho e teste completo |

## Restrições globais

- Só PC: teclado/mouse e controle. Nada de toque ou celular.
- Unreal 5.9 (instalada: 5.9.0). Em outra versão, parar e avisar o usuário antes de continuar.
- Conteúdo do Fab não vai para o GitHub: fica em `Content/Externo/` (ignorado) e listado em `docs/creditos.md` com link, licença e versão.
- Binários próprios (`.uasset`, `.umap`) usam Git LFS.
- Textos do jogo em português do Brasil, por String Table, nunca fixos no código.
- Todo ataque inimigo tem aviso visual e sonoro.
- 60 fps em 1080p no PC do usuário.
- Nomes C++ com prefixo `Runas`. Testes com prefixo `Runas.`.
- Nenhuma tarefa é dada como pronta sem compilar e rodar no PC do usuário.
- Salvar o projeto antes e depois de alterações pelo MCP. Fechar o editor antes de `compilar.ps1`.

## Foco da revisão

1. **Quadros lentos (30 fps):** o golpe rápido não pode atravessar o inimigo sem acertar. Teste na tarefa 5.
2. **Apertar tudo ao mesmo tempo:** só o último comando fica na fila; nada dispara duas vezes. Teste na tarefa 3.
3. **Alvo morre enquanto está mirado:** a mira passa ao próximo ou solta; a câmera não trava. Teste na tarefa 6.
4. **Controle desconecta no meio da luta:** o jogo pausa e avisa. Teste na tarefa 4.
5. **Vários golpes no mesmo instante:** a vida não passa de zero e a morte acontece uma vez. Teste na tarefa 2.

## Arquivos

```
Source/GuerreiroDasRunas/
  Regras/RunasRegras.h/.cpp           dano, defesa, vigor (funções puras)
  Regras/RunasCombo.h/.cpp            fila de comandos e sequência de golpes
  Atributos/RunasAtributos.h/.cpp     vida, vigor, atordoamento
  Personagem/RunasHeroi.h/.cpp        entrada e ligação das partes
  Personagem/RunasMira.h/.cpp         escolha e troca de alvo
  Combate/RunasArma.h/.cpp            dados da arma e varredura do golpe
  Combate/RunasImpacto.h/.cpp         pausa, tremor e reação
  Inimigos/RunasInimigo.h/.cpp        base dos inimigos e turnos de ataque
  Companheiro/RunasCorvo.h/.cpp       o corvo
  Interface/RunasHUD.h/.cpp           dados para a tela
  Testes/Runas*Teste.cpp              um por sistema
Content/Runas/                        conteúdo próprio
Ferramentas/compilar.ps1, testar.ps1
```

---

### Tarefa 1: Projeto, conexão e testes

**Arquivos:**
- Criar: `.gitignore`, `.gitattributes`, `Ferramentas/compilar.ps1`, `Ferramentas/testar.ps1`, `docs/creditos.md`, `Source/GuerreiroDasRunas/Testes/RunasBaseTeste.cpp`
- Modificar: `GuerreiroDasRunas.uproject`, `Source/GuerreiroDasRunas/GuerreiroDasRunas.Build.cs`

**Interfaces:**
- Produz: `compilar.ps1` e `testar.ps1 [-Filtro Runas]`, ambos com saída 0 só em sucesso. Usam `$env:UE_ROOT`, com padrão `C:\Program Files\Epic Games\UE_5.9`.

- [ ] **1.** Conferir versão da Unreal, placa de vídeo, memória e disco livre; completar `docs/pc-do-usuario.md` e seguir as regras dele, sem nome de usuário nem caminhos pessoais.
- [ ] **2.** Colocar o projeto C++ Third Person na raiz do repositório, sem `Binaries`, `Intermediate`, `Saved` e `DerivedDataCache`. Copiar; não apagar o original.
- [ ] **3.** `.gitignore`: as quatro pastas acima, `.vs/`, `*.sln`, `Content/Externo/`. `.gitattributes`: LFS para `*.uasset *.umap *.wav *.png *.fbx`.
- [ ] **4.** Ativar plugins `ModelContextProtocol`, `AllToolsets`, `GameplayAbilities`, `PoseSearch`, `StateTree`, `GameplayStateTree`. Módulos no `Build.cs`: `EnhancedInput GameplayAbilities GameplayTags GameplayTasks AIModule StateTreeModule GameplayStateTreeModule Niagara UMG`.
- [ ] **5.** Escrever o teste `Runas.Base.Projeto`: `TestTrue(TEXT("GAS ativo"), FModuleManager::Get().IsModuleLoaded(TEXT("GameplayAbilities")));`
- [ ] **6.** `compilar.ps1` chama `Build.bat GuerreiroDasRunasEditor Win64 Development -Project=<uproject> -WaitMutex`. `testar.ps1` chama `UnrealEditor-Cmd.exe <uproject> -ExecCmds="Automation RunTests <Filtro>; Quit" -unattended -nullrhi -nosplash -ReportExportPath=Saved/Testes`, lê `index.json` e falha se houver erro **ou se zero testes rodaram**.
- [ ] **7.** Rodar os dois. Esperado: compila; 1 teste passa. Rodar `testar.ps1 -Filtro NaoExiste`; esperado: falha.
- [ ] **8.** No 5.9 o MCP pode já iniciar com o editor e vir com as ferramentas ativas: conferir as notas da versão antes de mudar configurações. Abrir o editor, executar `ModelContextProtocol.GenerateClientConfig ClaudeCode`, reiniciar a sessão e chamar `list_toolsets`. Esperado: lista não vazia.
- [ ] **9.** Commit: `Cria projeto Unreal com testes e conexão`

### Tarefa 2: Regras de dano, defesa e vigor

**Arquivos:** criar `Regras/RunasRegras.h/.cpp`, `Atributos/RunasAtributos.h/.cpp`, `Testes/RunasRegrasTeste.cpp`

**Interfaces, produz:**
```cpp
enum class ERunasDefesa : uint8 { Nenhuma, Bloqueio, Esquiva };
enum class ERunasResultado : uint8 { Acertou, Bloqueado, Aparado, Esquivado, GuardaQuebrada };
struct FRunasGolpe { float Dano=0; float Atordoamento=0; bool bIndefensavel=false; };
struct FRunasEstadoDefesa { ERunasDefesa Tipo; float TempoNaDefesa; float Vigor; bool bDeFrente; };
struct FRunasEfeito { ERunasResultado Resultado; float DanoVida; float CustoVigor; float AtordoamentoNoAtacante; };
namespace RunasRegras {
  FRunasEfeito ResolverGolpe(const FRunasGolpe&, const FRunasEstadoDefesa&);
  float RegenerarVigor(float Atual, float Maximo, float DesdeUltimoGasto, float Dt);
}
```
`URunasAtributos : UAttributeSet` com `Vida, VidaMax, Vigor, VigorMax, Atordoamento` e evento `FSimpleMulticastDelegate AoMorrer`.

**Valores iniciais:** máximos 100; aparar 0,18 s; bloqueio passa 20% do dano e gasta vigor igual ao dano; esquiva invulnerável por 0,30 s e custa 20; vigor volta 28/s após 0,8 s; aparar causa 60 de atordoamento.

- [ ] **1.** Escrever testes (golpe de 30 de dano):

| Teste | Condição | Esperado |
|---|---|---|
| `Runas.Regras.SemDefesa` | sem defesa | Acertou, 30 |
| `Runas.Regras.Aparar` | bloqueio, 0,10 s, de frente | Aparado, 0, atordoa 60 |
| `Runas.Regras.Bloqueio` | bloqueio, 0,50 s, vigor 100 | Bloqueado, vida 6, vigor 30 |
| `Runas.Regras.Quebra` | bloqueio, 0,50 s, vigor 10 | GuardaQuebrada, vida 30 |
| `Runas.Regras.Costas` | bloqueio, `bDeFrente=false` | Acertou, 30 |
| `Runas.Regras.Esquiva` | esquiva, 0,20 s / 0,35 s | Esquivado, 0 / Acertou, 30 |
| `Runas.Regras.Indefensavel` | indefensável + bloqueio 0,10 s | Acertou, 30 |
| `Runas.Regras.Vigor` | 50, desde 0,5 s / 1,0 s, Dt 1 | 50 / 78; nunca passa de 100 |
| `Runas.Atributos.MorteUnica` | 3 golpes de 60 no mesmo quadro | vida 0; `AoMorrer` 1 vez |

- [ ] **2.** `testar.ps1`. Esperado: não compila, tipos ausentes.
- [ ] **3.** Implementar. A esquiva funciona contra golpe indefensável; só o bloqueio e o aparar falham.
- [ ] **4.** `compilar.ps1; testar.ps1`. Esperado: tudo passa.
- [ ] **5.** Commit: `Adiciona regras de dano e atributos`

### Tarefa 3: Combo do machado longo

**Arquivos:** criar `Regras/RunasCombo.h/.cpp`, `Combate/RunasArma.h`, `Testes/RunasComboTeste.cpp`, `Content/Runas/Armas/DA_MachadoLongo`

**Interfaces, produz:**
```cpp
enum class ERunasComando : uint8 { Nenhum, Leve, Forte, Carregado, MudarForma };
enum class ERunasForma : uint8 { Martelo, Corrente };
USTRUCT() struct FRunasPasso { FName Id; ERunasForma Forma; ERunasComando Comando; FName Anterior;
  float InicioDano, FimDano, AbreEncadeio, Duracao, Dano, Atordoamento, CustoVigor; TSoftObjectPtr<UAnimMontage> Animacao; };
UCLASS() class URunasArmaDados : public UPrimaryDataAsset { TArray<FRunasPasso> Passos; float Alcance; float Raio; };
struct FRunasCombo {
  void Iniciar(const TArray<FRunasPasso>& Passos);
  void Pedir(ERunasComando Comando);        // guarda só o último, por 0,25 s
  const FRunasPasso* Avancar(float Dt);     // devolve o passo quando um novo começa
  void Cancelar();                          // esquiva, dano ou morte
  ERunasForma Forma() const; bool EmGolpe() const; bool JanelaDeDano() const;
};
```

**Golpes:** Pegada curta (`Martelo`): L1 (18), L2 (20), L3 (28), F1 (40), Carregado (65, segurar 0,6 s). Pegada longa (`Corrente`): C1 (14, alcance longo), C2 (16), CF (30, engancha e puxa inimigo leve; contra pesado, abre a guarda). `MudarForma` durante um golpe vira golpe de transição T1 (24) e troca a forma.

- [ ] **1.** Escrever testes:
  - `Runas.Combo.Sequencia`: Leve ×3, cada um pedido na janela → `L1, L2, L3`.
  - `Runas.Combo.FilaUnica`: Leve, Forte, Leve no mesmo instante → um golpe só.
  - `Runas.Combo.FilaExpira`: pedir 0,30 s antes da janela → nenhum golpe novo.
  - `Runas.Combo.TrocaNoMeio`: L1 + MudarForma → `T1`, `Forma()==Corrente`.
  - `Runas.Combo.TrocaParado`: MudarForma parado → troca sem golpe.
  - `Runas.Combo.Cancelar`: no meio da janela → `JanelaDeDano()==false`, fila vazia.
  - `Runas.Combo.QuadroLongo`: `Avancar(0.5f)` durante L1 → no máximo um passo novo devolvido.
- [ ] **2.** Rodar e ver falhar; implementar; rodar e ver passar.
- [ ] **3.** Criar `DA_MachadoLongo` com os 9 passos pelo MCP.
- [ ] **4.** Commit: `Adiciona combo do machado`

### Tarefa 4: Guerreiro, movimento e controles

**Arquivos:** criar `Personagem/RunasHeroi.h/.cpp`, `Testes/RunasHeroiTeste.cpp`, `Content/Runas/Heroi/`, `Content/Runas/Entrada/`, `Content/Runas/Fases/L_Arena`

**Interfaces:**
- Consome: `FRunasCombo`, `URunasAtributos`.
- Produz: `ARunasHeroi : ACharacter, IAbilitySystemInterface` com `void ReceberComando(ERunasComando)`, `bool TentarEsquiva(FVector2D Direcao)`, `void DefinirBloqueio(bool)`, `FRunasEstadoDefesa EstadoDefesa(const FVector& Origem) const`, `URunasAtributos* Atributos() const`, `void AoMudarConexaoDoControle(bool bConectado)`.

- [ ] **1.** Pedir ao usuário que baixe o **Game Animation Sample** pela conta Epic dele. Se o Fab só oferecer 5.8, criar em pasta separada, trocar o `.uproject` para 5.9, abrir uma vez e só então migrar. Migrar para `Content/Externo/` só locomoção, bancos de Motion Matching e dependências. Registrar em `docs/creditos.md`.
- [ ] **2.** Escrever testes: `Runas.Heroi.EsquivaSemVigor` (vigor 10 → falso, continua 10); `Runas.Heroi.EsquivaCancelaGolpe`; `Runas.Heroi.CorrerSeparadoDeEsquivar` (Shift ou B solto em 0,15 s esquiva; segurado 0,25 s corre, sem esquivar); `Runas.Heroi.Pular` (no chão pula; no ar não pula de novo); `Runas.Heroi.BotaoAContexto` (com algo por perto interage e não pula; sem nada, pula); `Runas.Heroi.ControleDesconectado` (jogo pausado).
- [ ] **3.** Implementar. Entrada com dois `InputMappingContext` (`IMC_Teclado`, `IMC_Controle`) seguindo a tabela **Controles** do design, incluindo Espaço / A para pular, Shift / B para esquivar e correr, Ctrl + botão esquerdo para forte e F / direcional para cima para o corvo.
- [ ] **4.** Montar o herói provisório com o manequim e a locomoção migrada: partida, freada, giro, corrida e IK nos pés.
- [ ] **5.** Montar `L_Arena`: 60 × 60 m, rampa, degraus, 4 colunas, parede e fogueira.
- [ ] **6.** Testar no editor com teclado e com controle. Esperado: pés sem deslizar em curva e rampa; capturas de frente, lado e costas.
- [ ] **7.** Commit: `Adiciona guerreiro, movimento e controles`

### Tarefa 5: Golpes com peso

**Arquivos:** criar `Combate/RunasArma.cpp`, `Combate/RunasImpacto.h/.cpp`, `Testes/RunasGolpeTeste.cpp`, `Content/Runas/Efeitos/`

**Interfaces, produz:**
```cpp
UCLASS() class URunasArmaComponente : public UActorComponent {
  void AbrirJanela(const FRunasPasso&); void FecharJanela();
  void Varrer(const FVector& De, const FVector& Ate, TArray<FHitResult>& Saida); // cada alvo uma vez por janela
};
UINTERFACE() IRunasAtingivel { FRunasEfeito ReceberGolpe(const FRunasGolpe&, AActor* Atacante, const FVector& Direcao); };
UCLASS() class URunasImpacto : public UWorldSubsystem { void Tocar(ERunasResultado, float Dano, const FVector& Ponto, const FVector& Direcao); };
```

**Impacto:** pausa de 0,05 s (leve), 0,09 s (forte), 0,14 s (aparar), somente nos envolvidos; tremor na direção do golpe; reação por frente, costas, esquerda e direita; tremor pode ser desligado.

- [ ] **1.** Escrever testes: `Runas.Golpe.TrintaQuadros` (arma percorre 3 m em um quadro com alvo no meio → acerta); `Runas.Golpe.UmaVezPorJanela` (5 varreduras → 1 dano); `Runas.Golpe.NaoAcertaASi`; `Runas.Golpe.Lado` (4 direções → 4 reações).
- [ ] **2.** Rodar e ver falhar. Implementar varredura por esfera da posição anterior até a atual, em trechos de até 15 cm. Rodar e ver passar.
- [ ] **3.** Escolher a fonte dos golpes: procurar animações de arma pesada no Fab com licença de uso em jogo. Mostrar ao usuário até 3 opções, com preço, antes de comprar qualquer coisa. Ligar aos passos de `DA_MachadoLongo`.
- [ ] **4.** Efeitos: rastro da arma, faísca, estilhaço, poeira no impacto, lama e respingo de água quando a arma está molhada.
- [ ] **5.** Testar todos os golpes no editor e gravar capturas do ponto de impacto.
- [ ] **6.** Commit: `Adiciona golpes e impacto`

### Tarefa 6: Mira e câmera

**Arquivos:** criar `Personagem/RunasMira.h/.cpp`, `Testes/RunasMiraTeste.cpp`

**Interfaces, produz:** `URunasMira : UActorComponent` com `void Alternar()`, `void Trocar(float Lado)`, `AActor* Alvo() const`. Alcance 19 m; prioriza o centro da tela, depois a distância; solta acima de 24 m.

- [ ] **1.** Escrever testes: `Runas.Mira.EscolheCentro`, `Runas.Mira.AlvoMorre` (com outro inimigo passa a ele; sem outro, `nullptr`), `Runas.Mira.Longe`, `Runas.Mira.SemInimigos`.
- [ ] **2.** Ver falhar, implementar, ver passar.
- [ ] **3.** Câmera sobre o ombro, suave, sem atravessar parede, que abre quando há 3 ou mais inimigos.
- [ ] **4.** Commit: `Adiciona mira e câmera`

### Tarefa 7: Saqueadores

**Arquivos:** criar `Inimigos/RunasInimigo.h/.cpp`, `Testes/RunasInimigoTeste.cpp`, `Content/Runas/Inimigos/Draugr/`

**Interfaces:**
- Consome: `IRunasAtingivel`, `RunasRegras`.
- Produz: `ARunasInimigo : ACharacter, IRunasAtingivel` com `void Distrair(const FVector& Ponto, float Segundos)`, `bool PodeFinalizar() const`, `bool Vivo() const`; `URunasTurnos : UWorldSubsystem` com `bool PedirTurno(ARunasInimigo*)`, `void Devolver(ARunasInimigo*)`, no máximo 2 atacando.

**Aparência:** guerreiro com couro, lã e escudo gasto; um em cada três usa máscara de osso, que cai ao ser atordoado e mostra um rosto comum.

**Saqueador:** vida 98, atordoa com 100. Corte (dano 18, aviso 0,55 s), Duplo (14 + 14, aviso 0,60 s), Salto indefensável (30, aviso 0,90 s, brilho vermelho). Comportamentos: patrulhar, perceber, cercar, atacar, recuar com vida baixa, chamar ajuda.

- [ ] **1.** Escrever testes: `Runas.Inimigo.DoisTurnos` (3 pedem → 2 recebem), `Runas.Inimigo.MorteDevolveTurno`, `Runas.Inimigo.Atordoar` (100 → `PodeFinalizar()`), `Runas.Inimigo.AvisoMinimo` (todo ataque tem aviso de 0,50 s ou mais).
- [ ] **2.** Ver falhar, implementar com StateTree, ver passar.
- [ ] **3.** Modelo gratuito provisório; finalização por E / A; empurrar contra parede e na fogueira causa dano extra.
- [ ] **4.** Lutar contra 1, 3 e 5 saqueadores no editor. Esperado: ninguém parado sem motivo; nenhum golpe sem aviso.
- [ ] **5.** Commit: `Adiciona saqueadores`

### Tarefa 8: O corvo

**Arquivos:** criar `Companheiro/RunasCorvo.h/.cpp`, `Testes/RunasCorvoTeste.cpp`, `Content/Runas/Corvo/`

**Interfaces:**
- Consome: `ARunasInimigo::Distrair`, `URunasMira::Alvo`.
- Produz: `ARunasCorvo : AActor` com `bool Comandar(AActor* Alvo)`, `float RecargaRestante() const`. Distrai por 3 s; recarga de 12 s.

- [ ] **1.** Escrever testes: `Runas.Corvo.Distrai`, `Runas.Corvo.Recarga` (segundo comando → falso), `Runas.Corvo.AlvoMorreNoVoo` (volta sem erro), `Runas.Corvo.SemAlvo` (voa até o ponto olhado e marca).
- [ ] **2.** Ver falhar, implementar, ver passar.
- [ ] **3.** Voo com curvas suaves, pouso no ombro esquerdo e em pontos altos, sombra e penas.
- [ ] **4.** Vida de bicho: limpa as penas, inclina a cabeça, olha para o inimigo antes do jogador perceber, grasna. Não fala.
- [ ] **5.** Commit: `Adiciona o corvo`

### Tarefa 8A: Impulso e contra-ataque

Pedido novo do usuário. Vem aqui, separada, para funcionar mesmo que as tarefas 2, 4 e 5 já estejam prontas. Não refazer o que elas entregaram; só estender.

**Arquivos:** criar `Regras/RunasMovimento.h/.cpp`, `Testes/RunasMovimentoTeste.cpp`; alterar `Regras/RunasRegras.h/.cpp`, `Personagem/RunasHeroi.h/.cpp`, `Testes/RunasRegrasTeste.cpp`

**Interfaces, produz:**
```cpp
namespace RunasMovimento {
  float Velocidade(float Atual, float Alvo, float Dt);        // cm/s, com impulso e freada
  float DistanciaDoPulo(float VelocidadeHorizontal);          // cm
  bool ViradaBrusca(float Velocidade, float AnguloGraus);
}
namespace RunasRegras {
  bool PodeAparar(float DesdeUltimaDefesa);                   // falso antes de 0,35 s
  float DanoDeContra(float Dano, float DesdeAparar);          // x1,5 até 0,9 s
}
```

**Valores iniciais:** andar 180, trote 400, corrida 650 cm/s; 0 a 650 em 0,7 s; freada de 650 a 0 em 0,3 s; pulo 250 cm até 180 cm/s e 500 cm a 650 cm/s, linear entre os dois; virada brusca acima de 120° com 500 cm/s ou mais. Ajustar com o usuário jogando.

- [ ] **1.** Escrever testes: `Runas.Movimento.Impulso` (de 0 com alvo 650: em 0,35 s fica abaixo de 650; em 0,7 s chega a 650, sem passar); `Runas.Movimento.Freada` (650 → 0 em 0,3 s, nunca negativo); `Runas.Movimento.QuadrosIguais` (0,7 s em passos de 1/30 e de 1/120 dá o mesmo valor, tolerância 5); `Runas.Movimento.Pulo` (0 → 250; 650 → 500); `Runas.Movimento.Virada` (600 e 150° → verdadeiro; 300 e 150° → falso); `Runas.Regras.ApararRepetido` (0,20 s → falso; 0,40 s → verdadeiro); `Runas.Regras.Contra` (20 de dano: 0,5 s → 30; 1,0 s → 20); `Runas.Heroi.EsquivaInterrompeFreada`.
- [ ] **2.** `compilar.ps1; testar.ps1`. Esperado: não compila, funções ausentes.
- [ ] **3.** Implementar as regras e ligar ao herói. Defender de novo em menos de 0,35 s bloqueia, mas não apara. Esquiva, defesa e golpe interrompem corrida e freada na hora.
- [ ] **4.** Ligar animações: partida inclinada, freada, virada com o pé fincado, pulo parado e correndo, rolamento em queda acima de 4 m, esquiva parada e correndo. Contra-ataque leve e forte depois de aparar.
- [ ] **5.** `compilar.ps1; testar.ps1`. Esperado: tudo passa, incluindo os testes antigos.
- [ ] **6.** O usuário corre, pula, esquiva e apara na arena. Perguntar: o corpo tem peso? O comando responde na hora? Ajustar os números e anotar os finais neste plano.
- [ ] **7.** Commit: `Adiciona impulso e contra-ataque`

### Tarefa 8B: Som por distância

**Arquivos:** criar `Content/Runas/Som/`

Só o som da arena. As conversas e o olhar para NPCs entram no plano da vila (1D), porque a arena não tem moradores.

- [ ] **1.** Criar atenuações: passo 15 m, golpe 40 m, voz do saqueador 25 m, fogueira 12 m, corvo 60 m. Longe perde agudos; atrás de parede abafa.
- [ ] **2.** Ligar som espacial para fone, com opção de desligar.
- [ ] **3.** Testar na arena de olhos fechados: o usuário aponta de que lado vem o saqueador, perto e longe, 5 vezes. Esperado: acertar 4 ou mais.
- [ ] **4.** Commit: `Adiciona som por distância`

### Tarefa 9: Tela, morte e teste da parte 1A

**Arquivos:** criar `Interface/RunasHUD.h/.cpp`, `Content/Runas/Interface/`, `Testes/RunasHUDTeste.cpp`

**Interfaces, produz:** `URunasHUD : UUserWidget` com `void Atualizar(const URunasAtributos&, const URunasArmaDados&, float RecargaCorvo)`.

- [ ] **1.** Escrever testes: `Runas.HUD.Limites` (vida 0 e máxima → 0 e 1), `Runas.HUD.TextoTraduzivel` (nenhum texto fora da String Table), `Runas.HUD.FolegoAparece` (parado e cheio → oculto; ao gastar → visível; cheio há 1,5 s → oculto), `Runas.HUD.VidaSempre` (sempre visível).
- [ ] **2.** Implementar: vida em barra simples de madeira entalhada, sempre visível no canto superior esquerdo; vigor em arco ao lado do herói, só enquanto gasta ou enche; arma e pegada, recarga do corvo, aviso de ataque fora da tela. Dicas de botão mudam sozinhas entre teclado e controle.
- [ ] **3.** Morte e retorno na arena em menos de 5 s. Pausa com continuar, reiniciar, volume, sensibilidade, tremor e sair.
- [ ] **4.** `testar.ps1`. Esperado: tudo passa. Medir fps com 5 saqueadores em 1080p. Esperado: 60 ou mais; se não, registrar o número real e corrigir.
- [ ] **5.** Entregar a arena ao usuário com esta lista: golpes têm peso? aparar é claro? câmera incomoda? o corvo ajuda? algum golpe foi injusto? Ajustar valores e repetir.
- [ ] **6.** Commit: `Fecha a parte 1A`

## Pronto quando

- Dá para vencer 3 saqueadores só no controle e só no teclado/mouse.
- Todos os testes `Runas.` passam no PC do usuário.
- O usuário jogou e aprovou o peso do combate. Só então se escreve o plano 1B.
