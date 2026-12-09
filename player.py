
import pygame

# Configurações principais (baseadas em 60 FPS e tiles de 32px)
TAMANHO_SPRITE = 32
TAMANHO_HITBOX = 22            # Mesmo tamanho usado nos testes do mapa
VELOCIDADE_BASE = 4
VELOCIDADE_CRISTAL = 6.4       # +60% de velocidade com o Cristal
VIDAS_MAX = 1

# 9 sprites (32x32 com fundo transparente); o lado esquerdo é espelhado do direito
ARQUIVOS_SPRITES = {
    "sem_cajado_baixo": "sprites_jogador/alvor_frente.png",
    "sem_cajado_cima": "sprites_jogador/alvor_costas.png",
    "sem_cajado_direita": "sprites_jogador/alvor_lado.png",
    "com_cajado_baixo": "sprites_jogador/alvor_cajado_frente.png",
    "com_cajado_cima": "sprites_jogador/alvor_cajado_costas.png",
    "com_cajado_direita": "sprites_jogador/alvor_cajado_lado.png",
    "dourado_baixo": "sprites_jogador/alvor_dourado_frente.png",
    "dourado_cima": "sprites_jogador/alvor_dourado_costas.png",
    "dourado_direita": "sprites_jogador/alvor_dourado_lado.png",
}

# Durações em frames (60 frames = 1 segundo)
TEMPO_INVULNERAVEL = 60        # 1 segundo piscando após o escudo quebrar
TEMPO_RECARGA_MODO = 90        # 1,5 segundo de cooldown no Cajado
TEMPO_CRISTAL = 180            # 3 segundos de velocidade extra
TEMPO_PERGAMINHO = 180         # 3 segundos atravessando paredes roxas e azuis


class Player(pygame.sprite.Sprite):
    #Controla o Alvor: movimento, colisão, sprites, escudo, cajado e timers.

    def __init__(self, pos_inicial, largura_tela=640, altura_tela=640):
        super().__init__()
        self.largura_tela = largura_tela
        self.altura_tela = altura_tela
        self.velocidade = VELOCIDADE_BASE
        self.vidas_max = VIDAS_MAX

        self.imagens = {}
        self.carregar_todas_imagens()

        self.image = self.imagens["sem_cajado_cima"]
        self.rect = pygame.Rect(0, 0, TAMANHO_SPRITE, TAMANHO_SPRITE)
        self.hitbox = pygame.Rect(0, 0, TAMANHO_HITBOX, TAMANHO_HITBOX)

        self.pos_inicial = pos_inicial
        self.tem_cajado = False
        self.resetar()

    def carregar_todas_imagens(self):
        #Carrega os 9 PNGs e espelha o lado direito para criar o lado esquerdo.
        for nome in ARQUIVOS_SPRITES:
            self.imagens[nome] = pygame.image.load(ARQUIVOS_SPRITES[nome]).convert_alpha()

        estados = ["sem_cajado", "com_cajado", "dourado"]
        for estado in estados:
            img_direita = self.imagens[estado + "_direita"]
            self.imagens[estado + "_esquerda"] = pygame.transform.flip(img_direita, True, False)

    def resetar(self, pos_inicial=None, bloquear_cajado=True):
        #Restaura posição, vida, cajado, inventário e zera todos os timers.
        if pos_inicial is not None:
            self.pos_inicial = pos_inicial

        self.pos_x = float(self.pos_inicial[0])
        self.pos_y = float(self.pos_inicial[1])
        self.hitbox.center = (int(self.pos_x), int(self.pos_y))
        self.rect.center = self.hitbox.center

        self.vidas = self.vidas_max
        self.vivo = True
        if bloquear_cajado:
            self.tem_cajado = False

        self.direcao = "cima"
        self.velocidade = VELOCIDADE_BASE

        # Contadores de coletáveis
        self.fragmentos = 0
        self.pergaminhos = 0
        self.cristais = 0

        # Timers em frames
        self.tempo_invulneravel = 0
        self.tempo_recarga_modo = 0
        self.tempo_cristal = 0
        self.tempo_pergaminho = 0

        # Estados ativos
        self.invulneravel = False
        self.cristal_ativo = False
        self.pergaminho_ativo = False
        self.tem_escudo = False
        self.atualizar_imagem()

    def update(self, paredes_fixas=None, barreiras_magicas=None):
        #Atualiza os timers, o movimento com colisão e o sprite a cada frame.
        if paredes_fixas is None:
            paredes_fixas = []
        if barreiras_magicas is None:
            barreiras_magicas = []

        self.atualizar_temporizadores()
        if self.vivo:
            self.mover(paredes_fixas, barreiras_magicas)
        self.atualizar_imagem()

    def atualizar_temporizadores(self):
        #Diminui cada timer em 1 frame e desliga o efeito quando chega em 0.
        self.tempo_invulneravel = max(0, self.tempo_invulneravel - 1)
        self.tempo_recarga_modo = max(0, self.tempo_recarga_modo - 1)
        self.tempo_cristal = max(0, self.tempo_cristal - 1)
        self.tempo_pergaminho = max(0, self.tempo_pergaminho - 1)

        self.invulneravel = self.tempo_invulneravel > 0
        self.cristal_ativo = self.tempo_cristal > 0
        self.pergaminho_ativo = self.tempo_pergaminho > 0

        if self.cristal_ativo:
            self.velocidade = VELOCIDADE_CRISTAL
        else:
            self.velocidade = VELOCIDADE_BASE

    def mover(self, paredes_fixas, barreiras_magicas):
        #Lê WASD/Setas, corrige diagonal e trata paredes fixas e barreiras mágicas.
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

        if dx > 0:
            self.direcao = "direita"
        elif dx < 0:
            self.direcao = "esquerda"
        elif dy > 0:
            self.direcao = "baixo"
        elif dy < 0:
            self.direcao = "cima"

        # Se o Pergaminho acabou com o Alvor dentro de uma barreira mágica,conta como batida e ignora essa barreira até ele sair de dentro dela
        
        barreiras_ignoradas = []
        if not self.pergaminho_ativo:
            for i in range(len(barreiras_magicas)):
                if self.hitbox.colliderect(barreiras_magicas[i]):
                    barreiras_ignoradas.append(i)
                    self.bater_em_barreira()

        if not self.vivo or (dx == 0 and dy == 0):
            return

        # Mantém a mesma velocidade andando na diagonal
        if dx != 0 and dy != 0:
            dx = dx * 0.707
            dy = dy * 0.707

        # Eixo X
        if dx != 0:
            self.pos_x += dx * self.velocidade
            self.hitbox.centerx = int(round(self.pos_x))
            self.limitar_na_tela("x")
            self.corrigir_colisao(paredes_fixas, [], "x", dx)

            if not self.pergaminho_ativo:
                if self.corrigir_colisao(barreiras_magicas, barreiras_ignoradas, "x", dx):
                    self.bater_em_barreira()

        # Eixo Y
        if dy != 0 and self.vivo:
            self.pos_y += dy * self.velocidade
            self.hitbox.centery = int(round(self.pos_y))
            self.limitar_na_tela("y")
            self.corrigir_colisao(paredes_fixas, [], "y", dy)

            if not self.pergaminho_ativo:
                if self.corrigir_colisao(barreiras_magicas, barreiras_ignoradas, "y", dy):
                    self.bater_em_barreira()

        self.rect.center = self.hitbox.center

    def limitar_na_tela(self, eixo):
        #Impede o Alvor de sair pelos limites da janela.
        if eixo == "x":
            if self.hitbox.left < 0:
                self.hitbox.left = 0
                self.pos_x = float(self.hitbox.centerx)
            elif self.hitbox.right > self.largura_tela:
                self.hitbox.right = self.largura_tela
                self.pos_x = float(self.hitbox.centerx)
        else:
            if self.hitbox.top < 0:
                self.hitbox.top = 0
                self.pos_y = float(self.hitbox.centery)
            elif self.hitbox.bottom > self.altura_tela:
                self.hitbox.bottom = self.altura_tela
                self.pos_y = float(self.hitbox.centery)

    def corrigir_colisao(self, obstaculos, ignorados, eixo, direcao):
        #Encosta a hitbox na borda do obstáculo e retorna True se houve colisão.
        bateu = False
        for i in range(len(obstaculos)):
            if i not in ignorados and self.hitbox.colliderect(obstaculos[i]):
                bateu = True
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
        return bateu

    def atualizar_imagem(self):
        """Escolhe o sprite (dourado, com cajado ou sem cajado) e aplica transparência."""
        if self.tem_escudo:
            estado = "dourado"
        elif self.tem_cajado:
            estado = "com_cajado"
        else:
            estado = "sem_cajado"

        img = self.imagens[estado + "_" + self.direcao]

        # Fica semitransparente enquanto o Pergaminho (atravessar paredes) estiver ativo
        if self.pergaminho_ativo:
            alpha = 150
        else:
            alpha = 255

        # Pisca rapidamente durante 1 segundo logo após o escudo quebrar
        if self.invulneravel:
            passados = TEMPO_INVULNERAVEL - self.tempo_invulneravel
            if (passados // 6) % 2 == 0:
                alpha = 60

        img.set_alpha(alpha)
        self.image = img

    def desenhar(self, surface):
        #Desenha o Alvor na tela.
        surface.blit(self.image, self.rect)

    # --- Vida, escudo e Cajado Lunar ---

    def morrer(self):
        #Mata o Alvor na hora (usado pela lava e por barreiras sem escudo).
        self.vidas = 0
        self.vivo = False

    def bater_em_barreira(self):
        #Parede roxa/azul ativa: quebra o escudo dourado ou mata na hora.
        if not self.vivo or self.invulneravel:
            return

        if self.tem_escudo:
            self.tem_escudo = False
            self.tempo_invulneravel = TEMPO_INVULNERAVEL
            self.invulneravel = True
        else:
            self.morrer()

    def pode_trocar_modo(self):
        #Retorna True se o Alvor já tiver o cajado e o cooldown tiver zerado.
        return self.vivo and self.tem_cajado and self.tempo_recarga_modo == 0

    def iniciar_recarga_modo(self):
        #Ativa o cooldown do Cajado após a troca entre Luar e Eclipse.
        self.tempo_recarga_modo = TEMPO_RECARGA_MODO

    # --- Métodos chamados pelo coletaveis.py ---

    def coletar_cajado(self):
        #Libera o Cajado Lunar e troca para o sprite com o cajado na mão.
        self.tem_cajado = True
        self.atualizar_imagem()

    def coletar_cristal(self, duracao=TEMPO_CRISTAL):
        #Cristal: aumenta a velocidade pelo tempo informado (padrão: 3s).
        self.cristais += 1
        self.tempo_cristal = duracao
        self.cristal_ativo = True
        self.velocidade = VELOCIDADE_CRISTAL

    def coletar_pergaminho(self, duracao=TEMPO_PERGAMINHO):
        #Pergaminho: atravessa paredes roxas e azuis pelo tempo informado (padrão: 3s).
        self.pergaminhos += 1
        self.tempo_pergaminho = duracao
        self.pergaminho_ativo = True

    def coletar_fragmento(self):
        #Fragmento: ativa o escudo dourado contra paredes roxas e azuis.
        self.fragmentos += 1
        self.tem_escudo = True
        self.atualizar_imagem()
