# ⚔️ MoonLight 🌔

> Jogo 2D de labirinto desenvolvido em Python com Pygame para a disciplina de Introdução a Programação — 2026.2

## 👥 Equipe

* **Artur Svedese** - aflas2​
* **Heitor Holanda** - hhl ​
* **Julio Cesar**- jcbr2 ​
* **Kaio Silva** - kmfs​
* **Matheus Clemente** - mcvap ​

## 🎮 Visão Geral

A cada 500 anos, um alinhamento lunar perfeito projeta um feixe de luz sobre um grimório ancestral oculto nas ruínas sob o vilarejo de Lumiar, renovando a magia que garante a fertilidade das terras e a prosperidade de todo o Reino. No dia exato desse fenômeno, o jovem fazendeiro Alvor descobre uma passagem secreta sob sua casa e encontra o diário de seus antepassados, revelando que é o último herdeiro dos Escribas da Lua, os antigos guardiões do santuário.
Sem armas ou treinamento de combate, Alvor adentra as ruínas equipado com o Cajado Lunar encontrado na entrada, utilizando sua capacidade de alternar a energia mágica do ambiente entre Luar e Eclipse para superar os perigos do labirinto contra o tempo, reunir os Fragmentos de Luar, Pergaminhos dos Escribas e Cristais Lunares.

### 🌗 Alternância entre Luar e Eclipse
O labirinto combina paredes de pedra fixas (que apenas bloqueiam a passagem) com **barreiras mágicas letais** divididas em dois estados:
* **Modo Luar:** mantém ativas as **paredes roxas** e desativa as azuis.
* **Modo Eclipse:** mantém ativas as **paredes azuis** e desativa as roxas.

No início da partida, Alvor não consegue alternar os modos — ele precisa primeiro encontrar o **Cajado Lunar**. Após coletá-lo, pode trocar entre Luar e Eclipse pressionando `E` ou `Espaço`, respeitando um tempo de recarga (*cooldown* de 1,5s) e uma verificação de segurança que impede o personagem de ficar preso dentro de uma parede ao realizar a troca.

### ✨ Coletáveis e Efeitos Temporários
A cada partida, os coletáveis são sorteados aleatoriamente nos caminhos livres do mapa, alterando a rota ideal do jogador:
* **Cajado Lunar:** desbloqueia a habilidade de alternar entre os modos Luar e Eclipse.
* **Fragmento (Escudo):** ativa um escudo dourado que protege Alvor de um impacto contra barreiras roxas ou azuis (ao quebrar o escudo, o personagem recebe 1 segundo de invulnerabilidade com efeito visual de piscar).
* **Pergaminho (Intangibilidade):** permite atravessar barreiras mágicas sem sofrer dano por 3 segundos.
* **Cristal (Velocidade):** aumenta a velocidade de movimentação de Alvor por 3 segundos.

### 🌋 Pressão da Lava, Vitória e Derrota
* **Subida da Lava:** conforme o jogador coleta 3 dos coletáveis sejam Fragmentos, Pergaminhos ou Cristais, o nível da lava avança progressivamente pelo mapa, reduzindo o espaço seguro e forçando decisões rápidas.
* **Derrota:** ocorre instantaneamente ao encostar na lava (*hit kill*) ou ao colidir com uma barreira mágica ativa sem escudo e sem o efeito do Pergaminho.
* **Vitória:** ocorre ao alcançar a **porta de saída** depois de coletar todos os itens necessários da fase.

### 🕹️ Controles e Interface (HUD)
* **Movimentação:** `W`, `A`, `S`, `D` ou `Setas` (com colisão separada nos eixos X e Y para deslizar suavemente pelas paredes).
* **Alternar Luar / Eclipse:** `E` ou `Espaço`.
* **Reiniciar partida:** `R`
* **Feedback em tela e áudio:** o HUD exibe o estado atual (Luar, Eclipse, aviso para pegar o Cajado ou recarga), o placar de coletáveis restantes e barras regressivas de duração para os efeitos ativos, acompanhados de trilha sonora e efeitos sonoros de coleta e troca de portais.
  
---

## 🏗️ Arquitetura do Projeto

O projeto foi estruturado seguindo uma **arquitetura modular orientada a objetos (POO)**, separando responsabilidades em arquivos distintos para facilitar o desenvolvimento paralelo pela equipe e a manutenção do código.

```text
📁 repositorio/
├── 📁 assets/             # Recursos visuais complementares e capturas do projeto
├── 📁 sprites_jogador/    # Sprites em pixel art do personagem Alvor (9 poses em PNG)
├── 📄 main.py             # Arquivo principal (loop 60 FPS, eventos, integração, HUD e telas finais)
├── 📄 player.py           # Classe Player (Alvor): movimento, colisão, sprites, escudo e timers
├── 📄 mecanicas.py        # Mapa 20x20, paredes fixas/mágicas (Luar/Eclipse), lava e porta de saída
├── 📄 coletaveis.py       # Classes dos coletáveis, sorteio de posições e aplicação dos efeitos
└── 📄 README.md           # Documentação e relatório do projeto
```

* **main.py**: centraliza o loop principal a 60 FPS, captura os eventos do teclado, integra os módulos de jogador, mecânicas e coletáveis, e renderiza o HUD (modo atual, placar e barras de tempo dos efeitos) e as telas de vitória/derrota.
* **player.py**: implementa a classe Player, responsável pela movimentação nos eixos X e Y, colisão com paredes, carregamento e espelhamento de sprites, gerenciamento do escudo dourado, cooldown do Cajado Lunar e contagem regressiva dos temporizadores.
* **mecanicas.py**: define a matriz do labirinto (640x640 em blocos de 32x32), o GerenciadorDeParedes que alterna entre os modos Luar (paredes roxas) e Eclipse (paredes azuis), o avanço da Lava e a condição de vitória na Porta.
* **coletaveis.py**: define a classe base Coletavel e as subclasses Cajado, Fragmento, Pergaminho e Cristal, além do posicionamento aleatório nos caminhos livres e da detecção de coleta.

## 🖼️ Capturas de Tela

| Início da Fase (Modo Luar) | Alternância para Eclipse |
| :---: | :---: |
| <img width="961" height="1008" alt="image" src="https://github.com/user-attachments/assets/51a5ac18-e1d7-4d4c-bc58-f8ee53515606" />| <img width="961" height="1008" alt="image" src="https://github.com/user-attachments/assets/40f49cc5-bbc4-424f-b014-98bbde1d563e" /> |

| Efeitos Ativos e Subida da Lava | Vitória / Game Over |
| :---: | :---: |
| <img width="961" height="1008" alt="image" src="https://github.com/user-attachments/assets/6640d5ec-d249-4212-bd3d-b964cb0460ec" />| <img width="961" height="1008" alt="image" src="https://github.com/user-attachments/assets/754af818-3b5d-4b03-a1d5-36ec566bb7c8" />|




## 🛠️ Ferramentas e Bibliotecas Utilizadas

**Python**: linguagem adotada na disciplina, oferecendo sintaxe clara e suporte nativo à programação orientada a objetos.

**Pygame**: biblioteca escolhida para o desenvolvimento de jogos 2D, responsável pela janela gráfica (640x640), controle de taxa de quadros (Clock a 60 FPS), leitura de teclado, colisões (Rect e Sprite) e renderização de imagens e HUD.

**Módulos nativos (random e sys)**: utilizados para sortear as posições livres dos coletáveis a cada partida (random.sample / choice) e encerrar a aplicação com segurança (sys.exit).

 **GitHub**: utilizados para versionamento de código, organização de arquivos e colaboração entre os membros da equipe.

**VS Code**: ambiente de desenvolvimento utilizado para escrita, execução e depuração dos módulos.

**Gemini e Chat GPT**: ferramenta de apoio para depuração de erros, revisão de código e criação dos sprites em pixel art.

## 🤝 Divisão de Trabalho

* **Artur Svedese:** Desenvolvimento das mecânicas centrais do jogo (`mecanicas.py`), incluindo o gerenciamento da alternância entre os modos **Luar** e **Eclipse** (ativação e desativação das paredes roxas e azuis com checagem de segurança), a implementação da **Lava** crescente acionada pela coleta de itens, a lógica da **Porta** de saída e a produção de sprites do jogo.
* **Heitor Holanda:** Construção do mapa do labirinto em matriz (`20x20` blocos de `32x32`), definição das paredes fixas e dos caminhos livres, estruturação das colisões com o cenário e colaboração ativa no desenvolvimento e nos testes das mecânicas do jogo.
* **Julio Cesar:** Construção conjunta do mapa do labirinto e do posicionamento das barreiras, implementação e validação do sistema de colisões com o cenário e colaboração direta no refinamento das mecânicas gerais do jogo.
* **Kaio Silva:** Desenvolvimento do módulo de coletáveis (`coletaveis.py`), modelando a hierarquia de classes para o **Cajado**, **Fragmento**, **Pergaminho** e **Cristal**, suas funções de efeito e o sorteio de posições no mapa, além da implementação dos efeitos sonoros e colaboração nas mecânicas do jogo.
* **Matheus Clemente:** Desenvolvimento do personagem **Alvor** (`player.py`), implementando movimentação com colisão por eixo, sistema de pontos de vida, escudo dourado, temporizadores de efeitos e recarga do cajado (baseados em 60 FPS), criação dos sprites do personagem (`gerar_sprites.py`), integração dos efeitos dos coletáveis e colaboração nas mecânicas e no loop principal.


## 📚 Conceitos da Disciplina Aplicados

| Conceito | Onde foi utilizado no projeto |
| :--- | :--- |
| **Programação Orientada a Objetos (Classes e Objetos)** | Modelagem das entidades principais: `Player` (`player.py`), `GerenciadorDeParedes`, `Lava`, `Porta` (`mecanicas.py`) e `Coletavel` (`coletaveis.py`). |
| **Herança** | `Player` e `Coletavel` herdam de `pygame.sprite.Sprite`; `ParedeRoxa` e `ParedeAzul` herdam de `Parede`; `Fragmento`, `Pergaminho`, `Cristal` e `Cajado` herdam de `Coletavel`. |
| **Polimorfismo** | Método `aplicar_efeito(jogador)` sobrescrito em cada subclasse de `Coletavel` (eliminando blocos `if/elif` na colisão) e método `ativa(eclipse)` sobrescrito em `ParedeRoxa` e `ParedeAzul`. |
| **Matrizes (Listas Bidimensionais)** | Representação do labirinto em `MAPA` (`20x20`) em `mecanicas.py` e matrizes de pixels na geração de sprites. |
| **Listas, Tuplas e Dicionários** | Listas de paredes e coletáveis ativos; tuplas para coordenadas `(x, y)` e cores RGB; dicionários para mapear cores (`CORES`) e caminhos de sprites (`ARQUIVOS_SPRITES`). |
| **Estruturas de Repetição e Condicionais** | Loop principal `while True`, loops `for` para eventos, renderização e varredura de colisões, e condicionais `if/elif/else` nas regras de estado do jogo. |
| **Modularização** | Divisão do sistema em módulos independentes importados pelo arquivo principal (`import mecanicas`, `import coletaveis`, `from player import Player`). |
| **Lógica de Tempo por Frames e Matemática Básica** | Temporizadores baseados em 60 FPS (sem travar o loop com `time.sleep`), normalização de movimento diagonal (`* 0.707`), regra de três para as barras de duração no HUD e operadores `//` e `%` para o efeito de piscar na invulnerabilidade. |

## ⚠️ Desafios, Erros e Lições Aprendidas

### Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?
O principal erro do grupo foi começar a programar sem um planejamento inicial bem definido de como o jogo seria, o que dificultou chegar a um consenso geral sobre as regras e o rumo do projeto. Somado a isso, faltou comunicação e organização no uso do GitHub: o repositório acabou ficando bagunçado e cada parte do código foi desenvolvida de forma isolada, gerando incompatibilidades na hora de conectar os arquivos de personagem, coletáveis e mecânicas.

Para resolver o problema, pausamos o desenvolvimento para conversar, alinhar as ideias e estruturar melhor o planejamento. A partir desse consenso, reorganizamos a estrutura de pastas e arquivos no GitHub e padronizamos como os módulos se comunicam entre si, eliminando a bagunça e destravando a integração final.

### Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?
No começo, o maior desafio foi não ter clareza de como o jogo realmente funcionaria na prática — ou seja, sair de ideias soltas e transformar tudo em mecânicas concretas que conversassem entre si (mapa, paredes alternáveis, lava e coletáveis com temporizador). Ao mesmo tempo, foi preciso aprender na prática a usar a biblioteca Pygame, aplicar Programação Orientada a Objetos (POO) e saber utilizar o GitHub durante o próprio desenvolvimento.

Lidamos com esses desafios por meio de estudo, prática  e colaboração entre nós. Fomos construindo e testando cada parte separadamente até dominar as ferramentas e conseguir unir todos os módulos em um jogo funcional.

### Quais as lições aprendidas durante o projeto?
* **Planejar e alinhar o consenso antes de codar:** definir previamente como o jogo vai funcionar e dividir bem a estrutura evita retrabalho e decisões conflitantes no meio do caminho.
* **Comunicação e organização no GitHub:** manter o repositório limpo e alinhar como cada código vai se conectar ao outro é fundamental para trabalhar em equipe.
* **Aprender na prática com Pygame e POO:** enfrentar os problemas do projeto consolidou o uso de classes, herança, polimorfismo e lógica de jogos muito além da teoria.
* **Testar e integrar aos poucos:** validar cada mecânica separadamente facilita encontrar erros cedo e deixa a montagem final do jogo mais tranquila.
