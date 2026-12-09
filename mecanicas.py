import pygame
from pygame import *
import os

# =====================================================================
#  MECÂNICAS: Mapa (640x640), paredes Luar/Eclipse, lava e porta
# =====================================================================

# Cores
cor_parede_mapa = (0, 0, 100)       # paredes do mapa
cor_parede_roxa = (140, 60, 220)    # Luar
cor_parede_azul = (0, 200, 220)     # Eclipse
cor_parede_fixa = (70, 70, 90)      # paredes que nunca mudam
cor_lava = (255, 90, 0)
cor_porta = (0, 255, 120)

# 0 = caminho
# 1 = parede
MAPA = [
    [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1],
    [1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

# Tamanho da tela (20 blocos de 32 pixels = 640x640)
tamanho_tile = 32
linhas = len(MAPA)
colunas = len(MAPA[0])
comprimento = tamanho_tile * linhas
largura = tamanho_tile * colunas

# Paredes roxas: só existem no LUAR
paredes_roxas = [
    (1 * tamanho_tile, 4 * tamanho_tile, 3 * tamanho_tile, tamanho_tile),
    (1 * tamanho_tile, 16 * tamanho_tile, 3 * tamanho_tile, tamanho_tile),
    (4 * tamanho_tile, 8 * tamanho_tile, tamanho_tile, 2 * tamanho_tile),
    (5 * tamanho_tile, 7 * tamanho_tile, 2 * tamanho_tile, tamanho_tile),
    (8 * tamanho_tile, 1 * tamanho_tile, 3 * tamanho_tile, tamanho_tile),
    (8 * tamanho_tile, 7 * tamanho_tile, 2 * tamanho_tile, tamanho_tile),
    (8 * tamanho_tile, 11 * tamanho_tile, tamanho_tile, tamanho_tile),
    (9 * tamanho_tile, 12 * tamanho_tile, tamanho_tile, tamanho_tile),
    (10 * tamanho_tile, 13 * tamanho_tile, tamanho_tile, tamanho_tile),
    (12 * tamanho_tile, 7 * tamanho_tile, tamanho_tile, tamanho_tile),
    (13 * tamanho_tile, 8 * tamanho_tile, tamanho_tile, tamanho_tile),
    (14 * tamanho_tile, 9 * tamanho_tile, tamanho_tile, tamanho_tile),
    (14 * tamanho_tile, 16 * tamanho_tile, tamanho_tile, 3 * tamanho_tile),
    (16 * tamanho_tile, 1 * tamanho_tile, tamanho_tile, 2 * tamanho_tile),
    (16 * tamanho_tile, 11 * tamanho_tile, tamanho_tile, 3 * tamanho_tile),
]

# Paredes azuis: só existem no ECLIPSE
paredes_azuis = [
    (2 * tamanho_tile, 7 * tamanho_tile, 2 * tamanho_tile, tamanho_tile),
    (2 * tamanho_tile, 12 * tamanho_tile, 2 * tamanho_tile, tamanho_tile),
    (5 * tamanho_tile, 17 * tamanho_tile, tamanho_tile, 2 * tamanho_tile),
    (7 * tamanho_tile, 5 * tamanho_tile, tamanho_tile, 2 * tamanho_tile),
    (7 * tamanho_tile, 8 * tamanho_tile, tamanho_tile, 2 * tamanho_tile),
    (8 * tamanho_tile, 4 * tamanho_tile, 3 * tamanho_tile, tamanho_tile),
    (11 * tamanho_tile, 16 * tamanho_tile, 4 * tamanho_tile, tamanho_tile),
    (13 * tamanho_tile, 6 * tamanho_tile, 3 * tamanho_tile, tamanho_tile),
    (16 * tamanho_tile, 11 * tamanho_tile, 3 * tamanho_tile, tamanho_tile),
    (17 * tamanho_tile, 4 * tamanho_tile, 2 * tamanho_tile, tamanho_tile),
]

paredes_fixas = []

# Lava
coletaveis_para_lava = 3
velocidade_lava = 0.45

# Porta de saída
posicao_porta = (9 * tamanho_tile, 0, 2 * tamanho_tile, tamanho_tile)
precisa_todos_coletaveis = True

#texturas
cache_texturas = {}

# =====================================================================
#  FUNÇÕES DO MAPA
# =====================================================================

def obter_paredes(mapa, tamanho_tile):
    paredes = []
    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):
            codigo_mapa = mapa[linha][coluna]
            x_parede = coluna * tamanho_tile
            y_parede = linha * tamanho_tile
            if codigo_mapa == 0:
                continue
            elif codigo_mapa == 1:
                paredes.append(
                    pygame.Rect(x_parede, y_parede, tamanho_tile, tamanho_tile)
                )
    return paredes


def obter_caminhos_livres(mapa, tamanho_tile):
    caminhos = []
    for linha in range(1, len(mapa) - 2):
        for coluna in range(len(mapa[linha])):
            codigo_mapa = mapa[linha][coluna]
            if codigo_mapa == 0:
                x_centro = (coluna * tamanho_tile) + (tamanho_tile // 2)
                y_centro = (linha * tamanho_tile) + (tamanho_tile // 2)
                caminhos.append((x_centro, y_centro))
    return caminhos

def carregar_textura(nome_arquivo):
    if nome_arquivo not in cache_texturas:
        caminho = os.path.join("assets", nome_arquivo)
        imagem = pygame.image.load(caminho).convert_alpha()
        cache_texturas[nome_arquivo] = pygame.transform.scale(
            imagem, (tamanho_tile, tamanho_tile)
        )
    return cache_texturas[nome_arquivo]

def desenhar_chao(tela, mapa, tamanho_tile):
    textura = carregar_textura("chao.png")
    for linha_idx, linha in enumerate(mapa):
        for col_idx, codigo in enumerate(linha):
            if codigo == 0:
                tela.blit(textura, (col_idx * tamanho_tile, linha_idx * tamanho_tile))

# =====================================================================
#  CLASSES
# =====================================================================

class Parede:
    cor = cor_parede_fixa
    arquivo_textura = "parede.png"

    def __init__(self, x, y, comprimento_parede, largura_parede, cor_parede=None):
        self.retangulo = pygame.Rect(x, y, comprimento_parede, largura_parede)
        if cor_parede != None:
            self.cor = cor_parede
        if self.arquivo_textura:
            self.textura = carregar_textura(self.arquivo_textura)
        else:
            self.textura = None

    def ativa(self, eclipse):
        return True

    def desenhar(self, tela, eclipse):
        if not self.ativa(eclipse):
            return

        if self.textura is None:
            pygame.draw.rect(tela, self.cor, self.retangulo)
            return

        for y in range(self.retangulo.top, self.retangulo.bottom, tamanho_tile):
            for x in range(self.retangulo.left, self.retangulo.right, tamanho_tile):
                tela.blit(self.textura, (x, y))

class ParedeRoxa(Parede):
    cor = cor_parede_roxa
    arquivo_textura = "parede_roxa_sem_fundo_branco.png"

    def ativa(self, eclipse):
        return not eclipse


class ParedeAzul(Parede):
    cor = cor_parede_azul
    arquivo_textura = "parede_azul_sem_fundo_branco.png"

    def ativa(self, eclipse):
        return eclipse


class GerenciadorDeParedes:
    def __init__(self):
        self.paredes = []

        paredes_do_mapa = obter_paredes(MAPA, tamanho_tile)
        for retangulo in paredes_do_mapa:
            self.paredes.append(
                Parede(retangulo.x, retangulo.y, retangulo.width, retangulo.height, cor_parede_mapa)
            )

        for item in paredes_fixas:
            self.paredes.append(Parede(*item))

        for item in paredes_roxas:
            self.paredes.append(ParedeRoxa(*item))

        for item in paredes_azuis:
            self.paredes.append(ParedeAzul(*item))

        self.eclipse = False

    def paredes_bloqueando(self):
        retangulos = []
        for parede in self.paredes:
            if parede.ativa(self.eclipse):
                retangulos.append(parede.retangulo)

        return retangulos

    def trocar_fase(self, retangulo_jogador):
        paredes_que_aparecem = []
        for parede in self.paredes:
            if parede.ativa(not self.eclipse):
                paredes_que_aparecem.append(parede.retangulo)

        if retangulo_jogador.collidelist(paredes_que_aparecem) != -1:
            return

        self.eclipse = not self.eclipse

    def desenhar(self, tela):
        for parede in self.paredes:
            parede.desenhar(tela, self.eclipse)

    def reiniciar(self):
        self.eclipse = False


class Lava:
    def __init__(self):
        self.velocidade = velocidade_lava
        self.coletaveis_necessarios = coletaveis_para_lava
        self.ativa = False
        self.y = largura
        self.textura = self._carregar_textura()

    def _carregar_textura(self):
        caminho = os.path.join("assets", "imagem_lava.jpg")
        imagem = pygame.image.load(caminho).convert()
        return pygame.transform.scale(imagem, (tamanho_tile, tamanho_tile))

    def atualizar(self, total_coletados):
        if total_coletados >= self.coletaveis_necessarios:
            self.ativa = True

        if self.ativa:
            self.y = self.y - self.velocidade

    def retangulo(self):
        return pygame.Rect(0, int(self.y), comprimento, largura)

    def desenhar(self, tela):
        if not self.ativa:
            return

        y_inicio = int(self.y)
        for y_tile in range(y_inicio, largura, tamanho_tile):
            for x_tile in range(0, comprimento, tamanho_tile):
                tela.blit(self.textura, (x_tile, y_tile))

    def tocou(self, retangulo_jogador):
        if self.ativa == False:
            return False

        return retangulo_jogador.colliderect(self.retangulo())

    def reiniciar(self):
        self.ativa = False
        self.y = largura


class Porta:
    def __init__(self, arquivo_sprite="portao_64x32.png"):
        self.retangulo = pygame.Rect(posicao_porta)
        self.precisa_todos = precisa_todos_coletaveis
        self.sprite = self._carregar_sprite(arquivo_sprite)

    def _carregar_sprite(self, arquivo_sprite):
        caminho = os.path.join("assets", arquivo_sprite)
        if not os.path.exists(caminho):
            return None
        imagem = pygame.image.load(caminho).convert_alpha()
        return pygame.transform.scale(
            imagem, (self.retangulo.width, self.retangulo.height)
        )
    
    def desenhar(self, tela):
        if self.sprite is not None:
            tela.blit(self.sprite, self.retangulo)
        else:
            pygame.draw.rect(tela, cor_porta, self.retangulo)

    def chegou(self, retangulo_jogador, coletaveis_restantes):
        if retangulo_jogador.colliderect(self.retangulo) == False:
            return False

        if self.precisa_todos and coletaveis_restantes > 0:
            return False

        return True
