"""
player.py — Classe Player (Alvor) para o jogo de labirinto 2D.

Este arquivo contém apenas a classe do personagem e suas constantes.
Para testar isoladamente, execute o arquivo teste_alvor.py.

LEGENDA DOS COMENTÁRIOS DE INTEGRAÇÃO:
- [MECÂNICA]   -> depende do loop principal, FPS, HUD, armadilhas ou Game Over.
- [COLETÁVEIS] -> depende de como o bloco de coletáveis cria e detecta os itens.
- [MAPA]       -> depende do tamanho dos blocos, paredes ou barreiras da fase.
"""

import math
import pygame

# --- Configurações principais ---
# [MAPA / MECÂNICA] Se o tamanho dos quadrados (tiles) do labirinto mudar,
# talvez seja preciso ajustar o tamanho do sprite, da hitbox e da velocidade.
TAMANHO_SPRITE = 32
TAMANHO_HITBOX = 24            # Menor que o sprite para não enroscar nas quinas
VELOCIDADE_BASE = 4            # [MECÂNICA] Pixels por frame (considerando 60 FPS fixos)
VIDAS_MAX = 3                  # [MECÂNICA] O HUD deve ler self.vidas e self.vidas_max

# Nomes dos arquivos de imagem (32x32 com fundo transparente)
# [MECÂNICA] Se o grupo colocar as imagens numa pasta (ex: "assets/alvor_frente.png"),
# basta atualizar os caminhos neste dicionário.
ARQUIVOS_SPRITES = {
    "sem_cajado_baixo": "alvor_frente.png",
    "sem_cajado_cima": "alvor_costas.png",
    "sem_cajado_direita": "alvor_lado.png",
    "com_cajado_baixo": "alvor_cajado_frente.png",
    "com_cajado_cima": "alvor_cajado_costas.png",
    "com_cajado_direita": "alvor_cajado_lado.png",
    "dourado_baixo": "alvor_dourado_frente.png",
    "dourado_cima": "alvor_dourado_costas.png",
    "dourado_direita": "alvor_dourado_lado.png",
}

# Durações em frames
# [MECÂNICA] Todos esses tempos assumem que o loop principal usa clock.tick(60).
# Se o FPS do jogo mudar, os valores abaixo precisam ser recalculados.
TEMPO_INVULNERAVEL = 72        # 1,2 segundos (72 frames)
TEMPO_RECARGA_MODO = 90        # 1,5 segundos (90 frames)

# [COLETÁVEIS / MECÂNICA] Durações e regras dos buffs dos coletáveis.
# Podem ser ajustadas aqui facilmente no balanceamento final do jogo.
TEMPO_FORMA_ASTRAL = 360       # 6 segundos (Cristal Lunar)
TEMPO_PERGAMINHO = 600         # 10 segundos (Ímã + ver barreiras apagadas)
TEMPO_BRILHO_CURA = 90         # 1,5 segundos dourado ao recuperar vida
TEMPO_AURA_AZUL = 480          # 8 segundos (Fragmento com vida cheia)
CURA_POR_FRAGMENTO = 1         # [COLETÁVEIS] Coloque 0 se decidirem que o fragmento não cura

# [MECÂNICA / MAPA] O Mapa e o HUD precisam usar exatamente estes textos ("LUAR" e "ECLIPSE")
MODO_LUAR = "LUAR"
MODO_ECLIPSE = "ECLIPSE"

# [COLETÁVEIS / MECÂNICA] Alcance em pixels da desaceleração de armadilhas e do ímã de fragmentos
RAIO_AURA_AZUL = 96
RAIO_IMA = 140


class Player(pygame.sprite.Sprite):
    """Controla o Alvor: movimento, colisão, vidas, Cajado Lunar e coletáveis."""

    def __init__(self, pos_inicial):
        # [MECÂNICA / MAPA] pos_inicial deve ser uma tupla (x, y) indicando onde o
        # Alvor nasce na fase (ex: na entrada, de frente para o pedestal do cajado).
        super().__init__()
        self.velocidade = VELOCIDADE_BASE
        self.vidas_max = VIDAS_MAX
        self.raio_aura_azul = RAIO_AURA_AZUL
        self.raio_ima = RAIO_IMA

        # Carrega todas as poses (sem cajado, com cajado e dourado)
        self.imagens = {}
        self.carregar_todas_imagens()

        # Círculos translúcidos desenhados no chão para as auras
        self.circulo_aura = self.criar_circulo(self.raio_aura_azul, (70, 150, 255))
        self.circulo_ima = self.criar_circulo(self.raio_ima, (190, 110, 255))

        # Atributos obrigatórios do pygame.sprite.Sprite + hitbox de colisão
        # [COLETÁVEIS / MECÂNICA] Para testar colisão do Alvor com itens, armadilhas
        # ou porta de saída, recomenda-se usar alvor.hitbox (mais justo que alvor.rect).
        self.image = self.imagens["sem_cajado_baixo"]
        self.rect = pygame.Rect(0, 0, TAMANHO_SPRITE, TAMANHO_SPRITE)
        self.hitbox = pygame.Rect(0, 0, TAMANHO_HITBOX, TAMANHO_HITBOX)

        self.pos_inicial = pos_inicial
        self.tem_cajado = False
        self.resetar()

    # -------------------------------------------------------------------------
    # Carregamento de sprites e preparo visual
    # -------------------------------------------------------------------------

    def carregar_imagem(self, caminho):
        """Tenta carregar um PNG 32x32 com transparência. Retorna None se não existir."""
        # [MECÂNICA] O Player() só pode ser criado DEPOIS de pygame.display.set_mode(),
        # porque o método .convert_alpha() exige que a janela do Pygame já esteja aberta.
        try:
            img = pygame.image.load(caminho).convert_alpha()
            if img.get_size() != (TAMANHO_SPRITE, TAMANHO_SPRITE):
                img = pygame.transform.scale(img, (TAMANHO_SPRITE, TAMANHO_SPRITE))
            return img
        except (FileNotFoundError, pygame.error):
            return None

    def criar_quadrado_reserva(self, cor):
        """Cria um quadrado simples 32x32 caso o arquivo PNG ainda não esteja na pasta."""
        quadrado = pygame.Surface((TAMANHO_SPRITE, TAMANHO_SPRITE), pygame.SRCALPHA)
        quadrado.fill(cor)
        return quadrado

    def criar_imagem_dourada(self, imagem):
        """Gera uma cópia dourada caso os sprites 'alvor_dourado_*.png' ainda não existam."""
        dourada = imagem.copy()
        dourada.fill((255, 215, 80), special_flags=pygame.BLEND_RGB_MULT)
        dourada.fill((150, 105, 0, 0), special_flags=pygame.BLEND_RGBA_ADD)
        return dourada

    def carregar_todas_imagens(self):
        """Monta o dicionário de sprites para frente, costas, direita e esquerda (espelhada)."""
        direcoes_base = ["baixo", "cima", "direita"]

        for direcao in direcoes_base:
            # 1) Alvor sem cajado (estado inicial da fase)
            img_sem = self.carregar_imagem(ARQUIVOS_SPRITES["sem_cajado_" + direcao])
            if img_sem is None:
                img_sem = self.criar_quadrado_reserva((130, 150, 210, 255))
            self.imagens["sem_cajado_" + direcao] = img_sem

            # 2) Alvor com cajado (após coletar o Cajado Lunar)
            img_com = self.carregar_imagem(ARQUIVOS_SPRITES["com_cajado_" + direcao])
            if img_com is None:
                img_com = self.criar_quadrado_reserva((70, 110, 230, 255))
            self.imagens["com_cajado_" + direcao] = img_com

            # 3) Alvor dourado (usa o PNG desenhado ou tinge o sprite com cajado)
            img_dourado = self.carregar_imagem(ARQUIVOS_SPRITES["dourado_" + direcao])
            if img_dourado is None:
                img_dourado = self.criar_imagem_dourada(img_com)
            self.imagens["dourado_" + direcao] = img_dourado

        # Espelha horizontalmente o lado direito para criar o lado esquerdo
        estados = ["sem_cajado", "com_cajado", "dourado"]
        for estado in estados:
            img_direita = self.imagens[estado + "_direita"]
            self.imagens[estado + "_esquerda"] = pygame.transform.flip(img_direita, True, False)

    def criar_circulo(self, raio, cor):
        """Cria uma superfície circular translúcida com borda para desenhar no chão."""
        sup = pygame.Surface((raio * 2, raio * 2), pygame.SRCALPHA)
        pygame.draw.circle(sup, (cor[0], cor[1], cor[2], 55), (raio, raio), raio)
        pygame.draw.circle(sup, (cor[0], cor[1], cor[2], 170), (raio, raio), raio, 3)
        return sup

    # -------------------------------------------------------------------------
    # Reset da fase
    # -------------------------------------------------------------------------

    def resetar(self, pos_inicial=None, bloquear_cajado=True):
        """Restaura posição, vidas, cajado, inventário e zera todos os temporizadores."""
        # [MECÂNICA] O loop principal é quem decide QUANDO chamar alvor.resetar()
        # (ao morrer / clicar em reiniciar / trocar de fase).
        # Se trocar para uma fase onde o Alvor já começa com cajado, chamar com bloquear_cajado=False.
        if pos_inicial is not None:
            self.pos_inicial = pos_inicial

        self.pos_x = float(self.pos_inicial[0])
        self.pos_y = float(self.pos_inicial[1])
        self.hitbox.center = (int(self.pos_x), int(self.pos_y))
        self.rect.center = self.hitbox.center

        self.vidas = self.vidas_max
        self.vivo = True               # [MECÂNICA] Quando virar False, disparar Game Over ou reset
        if bloquear_cajado:
            self.tem_cajado = False
        self.modo = MODO_LUAR          # [MECÂNICA / MAPA] Modo inicial padrão da fase
        self.direcao = "cima"          # [MAPA] Começa olhando para cima (em direção ao pedestal)

        # [MECÂNICA / MAPA / COLETÁVEIS] Inventário da fase:
        # - O HUD (Mecânica) lê esses 3 valores para mostrar na barra superior (ex: 0/8, 0/4, 0/2).
        # - O Mapa lê esses valores para saber se a porta de saída já pode ser liberada.
        # - Se adicionarem novos tipos de coletáveis, criar os contadores aqui.
        self.fragmentos = 0
        self.pergaminhos = 0
        self.cristais = 0

        # Temporizadores (em frames)
        self.tempo_invulneravel = 0
        self.tempo_recarga_modo = 0
        self.tempo_forma_astral = 0
        self.tempo_pergaminho = 0
        self.tempo_aura_azul = 0
        self.tempo_brilho_cura = 0

        # Estados ativos (True ou False) — lidos pelos outros blocos do jogo:
        self.invulneravel = False
        self.forma_astral = False      # [MECÂNICA] Se True, Alvor ignora dano e atravessa barreiras
        self.ima_ativo = False         # [COLETÁVEIS] Se True, fragmentos próximos devem ser puxados
        self.ver_barreiras = False     # [MAPA] Se True, desenhar o contorno das barreiras apagadas
        self.aura_azul_ativa = False   # [MECÂNICA] Se True, armadilhas/projéteis perto ficam mais lentos
        self.brilho_cura = False
        self.atualizar_imagem()

    # -------------------------------------------------------------------------
    # Ciclo principal (eventos, atualização e desenho)
    # -------------------------------------------------------------------------

    def processar_evento(self, evento):
        """Alterna o modo do Cajado Lunar quando ESPAÇO ou E é pressionado."""
        # [MECÂNICA] Chamar este método dentro do "for evento in pygame.event.get():".
        # Verificar se ESPAÇO ou E não estão sendo usados para outra ação (ex: pausa/interagir).
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE or evento.key == pygame.K_e:
                self.alternar_modo()

    def update(self, paredes=None, barreiras=None):
        """Atualiza temporizadores, movimento com colisão e aparência a cada frame."""
        # [MECÂNICA / MAPA] Chamar 1 vez por frame no loop principal:
        # - paredes: lista com as paredes fixas do labirinto (sempre bloqueiam).
        # - barreiras: lista APENAS com as barreiras mágicas que estão SÓLIDAS no modo atual
        #   (o Mapa/Mecânica escolhe quais enviar olhando alvor.modo).
        if paredes is None:
            paredes = []
        if barreiras is None:
            barreiras = []

        self.atualizar_temporizadores()
        if self.vivo:
            self.mover(paredes, barreiras)
        self.atualizar_imagem()

    def atualizar_temporizadores(self):
        """Reduz os temporizadores em 1 frame e atualiza os estados True/False."""
        # [MECÂNICA] Se o jogo tiver tela de PAUSA, não chamar alvor.update() enquanto
        # estiver pausado, para que esses temporizadores não continuem diminuindo.
        self.tempo_invulneravel = max(0, self.tempo_invulneravel - 1)
        self.tempo_recarga_modo = max(0, self.tempo_recarga_modo - 1)
        self.tempo_forma_astral = max(0, self.tempo_forma_astral - 1)
        self.tempo_pergaminho = max(0, self.tempo_pergaminho - 1)
        self.tempo_aura_azul = max(0, self.tempo_aura_azul - 1)
        self.tempo_brilho_cura = max(0, self.tempo_brilho_cura - 1)

        self.invulneravel = self.tempo_invulneravel > 0
        self.forma_astral = self.tempo_forma_astral > 0
        self.ima_ativo = self.tempo_pergaminho > 0
        self.ver_barreiras = self.tempo_pergaminho > 0
        self.aura_azul_ativa = self.tempo_aura_azul > 0
        self.brilho_cura = self.tempo_brilho_cura > 0

    def mover(self, paredes, barreiras):
        """Lê WASD/Setas, corrige diagonal e resolve colisão primeiro no X, depois no Y."""
        teclas = pygame.key.get_pressed()
        dx = 0
        dy = 0

        if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
            dx -= 1
        if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
            dx += 1
        if teclas[pygame.K_w] or teclas[pygame.K_UP]:
            dy -= 1
        if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
            dy += 1

        # Define para qual direção o sprite vai olhar
        if dx > 0:
            self.direcao = "direita"
        elif dx < 0:
            self.direcao = "esquerda"
        elif dy > 0:
            self.direcao = "baixo"
        elif dy < 0:
            self.direcao = "cima"

        if dx == 0 and dy == 0:
            return

        # Mantém a mesma velocidade na diagonal
        if dx != 0 and dy != 0:
            dx = dx * 0.707
            dy = dy * 0.707

        # [COLETÁVEIS] Bônus de +60% de velocidade enquanto o Cristal Lunar estiver ativo
        vel = self.velocidade
        if self.forma_astral:
            vel = self.velocidade * 1.6

        # [MAPA] Aceita tanto listas de pygame.Rect quanto listas/grupos de Sprites com .rect.
        # As paredes fixas e as barreiras mágicas precisam vir separadas para que a
        # Forma Astral atravesse só as barreiras mágicas (e nunca atravesse paredes comuns).
        obstaculos = []
        for item in paredes:
            if isinstance(item, pygame.Rect):
                obstaculos.append(item)
            else:
                obstaculos.append(item.rect)

        if not self.forma_astral:
            for item in barreiras:
                if isinstance(item, pygame.Rect):
                    obstaculos.append(item)
                else:
                    obstaculos.append(item.rect)

        # Ignora barreiras em que o Alvor já esteja dentro no início do frame
        # (evita ficar preso se trocar de modo ou se a Forma Astral acabar no meio de uma barreira)
        ignorados = []
        for i in range(len(obstaculos)):
            if self.hitbox.colliderect(obstaculos[i]):
                ignorados.append(i)

        # Move e corrige primeiro no eixo X, depois no eixo Y
        if dx != 0:
            self.pos_x += dx * vel
            self.hitbox.centerx = int(round(self.pos_x))
            self.corrigir_colisao(obstaculos, ignorados, "x", dx)

        if dy != 0:
            self.pos_y += dy * vel
            self.hitbox.centery = int(round(self.pos_y))
            self.corrigir_colisao(obstaculos, ignorados, "y", dy)

        self.rect.center = self.hitbox.center

    def corrigir_colisao(self, obstaculos, ignorados, eixo, direcao):
        """Encosta a hitbox na borda do obstáculo atingido no eixo informado."""
        for i in range(len(obstaculos)):
            if i not in ignorados and self.hitbox.colliderect(obstaculos[i]):
                bloco = obstaculos[i]
                if eixo == "x":
                    if direcao > 0:
                        self.hitbox.right = bloco.left
                    else:
                        self.hitbox.left = bloco.right
                    self.pos_x = float(self.hitbox.centerx)
                else:
                    if direcao > 0:
                        self.hitbox.bottom = bloco.top
                    else:
                        self.hitbox.top = bloco.bottom
                    self.pos_y = float(self.hitbox.centery)

    def atualizar_imagem(self):
        """Escolhe o sprite (sem cajado, com cajado ou dourado) e aplica transparência/piscar."""
        # [COLETÁVEIS] Depende da regra visual de cada buff:
        # Atualmente fica dourado na cura do Fragmento e semitransparente na Forma Astral (Cristal).
        if self.brilho_cura:
            estado = "dourado"
        elif self.tem_cajado:
            estado = "com_cajado"
        else:
            estado = "sem_cajado"

        img = self.imagens[estado + "_" + self.direcao]

        # Na Forma Astral (Cristal Lunar) fica semitransparente
        if self.forma_astral:
            alpha = 150
        else:
            alpha = 255

        # Alterna o brilho a cada 6 frames (0,1s) enquanto estiver invulnerável
        if self.invulneravel:
            passados = TEMPO_INVULNERAVEL - self.tempo_invulneravel
            if (passados // 6) % 2 == 0:
                alpha = 60

        img.set_alpha(alpha)
        self.image = img

    def desenhar_auras(self, surface):
        """Desenha os círculos translúcidos no chão quando Ímã ou Aura Azul estão ativos."""
        # [MECÂNICA] Se o jogo usar câmera/deslocamento de tela, será preciso subtrair
        # a posição da câmera aqui e no desenhar(). Em tela fixa, já funciona direto.
        if self.ima_ativo:
            surface.blit(self.circulo_ima, self.circulo_ima.get_rect(center=self.rect.center))
        if self.aura_azul_ativa:
            surface.blit(self.circulo_aura, self.circulo_aura.get_rect(center=self.rect.center))

    def desenhar(self, surface):
        """Desenha as auras no chão e o sprite do Alvor por cima."""
        # [MECÂNICA] Ordem sugerida no loop principal:
        # 1) Mapa e barreiras  2) Coletáveis  3) alvor.desenhar(tela)  4) Armadilhas/Projéteis  5) HUD
        self.desenhar_auras(surface)
        surface.blit(self.image, self.rect)

    # -------------------------------------------------------------------------
    # Vida, Cajado Lunar e Coletáveis (métodos chamados pelos outros blocos)
    # -------------------------------------------------------------------------

    def tomar_dano(self, quantidade=1):
        """Desconta vidas e ativa 1,2s (72 frames) de invulnerabilidade."""
        # [MECÂNICA] Deve ser chamado quando uma armadilha, espinho ou projétil
        # encostar em alvor.hitbox. Retorna True se o dano realmente aconteceu
        # (útil caso a Mecânica queira tocar um som de dano só quando retornar True).
        if quantidade <= 0 or not self.vivo or self.invulneravel or self.forma_astral:
            return False

        self.vidas = max(0, self.vidas - quantidade)
        self.vivo = self.vidas > 0
        self.tempo_invulneravel = TEMPO_INVULNERAVEL
        self.invulneravel = True
        return True

    def coletar_cajado(self):
        """Desbloqueia o Cajado Lunar e troca o sprite para a versão com cajado."""
        # [COLETÁVEIS / MECÂNICA] O Cajado fica posicionado no pedestal no início da fase.
        # Quando alvor.hitbox colidir com o cajado do chão, o bloco de Coletáveis remove
        # o cajado do mapa e chama alvor.coletar_cajado().
        self.tem_cajado = True

    def alternar_modo(self):
        """Alterna entre LUAR e ECLIPSE se tiver o cajado e fora da recarga."""
        # [MECÂNICA / MAPA] Retorna True quando a troca acontece (pode ser usado para tocar som).
        # O Mapa deve ler alvor.modo para ativar/desativar as barreiras azuis e roxas.
        if not self.vivo or not self.tem_cajado or self.tempo_recarga_modo > 0:
            return False

        if self.modo == MODO_LUAR:
            self.modo = MODO_ECLIPSE
        else:
            self.modo = MODO_LUAR

        self.tempo_recarga_modo = TEMPO_RECARGA_MODO
        return True

    def coletar_cristal(self):
        """Cristal Lunar: ativa a Forma Astral (+60% velocidade e intangibilidade)."""
        # [COLETÁVEIS] Chamar quando alvor.hitbox encostar em um Cristal no mapa
        # e remover o cristal do chão. Se o efeito do Cristal mudar, alterar aqui.
        self.cristais += 1
        self.tempo_forma_astral = TEMPO_FORMA_ASTRAL
        self.forma_astral = True

    def coletar_pergaminho(self):
        """Pergaminho: ativa o Ímã de fragmentos e revela barreiras apagadas."""
        # [COLETÁVEIS] Chamar quando alvor.hitbox encostar em um Pergaminho no mapa
        # e remover o pergaminho do chão.
        # [MAPA] Enquanto alvor.ver_barreiras for True, o Mapa deve desenhar o contorno
        # das barreiras que estão desligadas no modo atual.
        self.pergaminhos += 1
        self.tempo_pergaminho = TEMPO_PERGAMINHO
        self.ima_ativo = True
        self.ver_barreiras = True

    def coletar_fragmento(self):
        """Fragmento: com vida cheia ativa a Aura Azul; senão, recupera vida e fica dourado."""
        # [COLETÁVEIS] Chamar quando alvor.hitbox encostar em um Fragmento no mapa
        # e remover o fragmento do chão.
        # Se a regra de vida cheia vs cura mudar no grupo, basta editar este if/else.
        self.fragmentos += 1
        if self.vidas >= self.vidas_max:
            self.tempo_aura_azul = TEMPO_AURA_AZUL
            self.aura_azul_ativa = True
        else:
            self.vidas = min(self.vidas_max, self.vidas + CURA_POR_FRAGMENTO)
            self.tempo_brilho_cura = TEMPO_BRILHO_CURA
            self.brilho_cura = True
