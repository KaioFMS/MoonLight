import pygame
from pygame import *

# =====================================================================
#  MECÂNICAS: Mapa (640x640), paredes Luar/Eclipse, lava e porta
#
#  Esse arquivo NÃO abre janela e NÃO tem o loop do jogo.
#  Ele só tem as configurações e as classes, para o arquivo principal
#  importar com: import mecanicas
# =====================================================================


# =====================================================================
#  CONFIGURAÇÕES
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


# Cada parede é uma tupla: (x, y, comprimento, largura)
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

# Paredes fixas extras: caso queira adicionar alguma além do MAPA
paredes_fixas = []

# Lava
coletaveis_para_lava = 3     # Quantos coletáveis o jogador precisa pegar para a lava surgir
velocidade_lava = 0.45       # Pixels por frame (60 frames = 1 segundo). Maior = mais rápido

# Porta de saída: fica na abertura do alto do MAPA (colunas 9 e 10)
posicao_porta = (9 * tamanho_tile, 0, 2 * tamanho_tile, tamanho_tile)
precisa_todos_coletaveis = True   # A porta só vale depois de pegar todos os coletáveis


# =====================================================================
#  FUNÇÕES DO MAPA
# =====================================================================

# guardar as paredes do mapa em uma lista de retângulos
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


# guardar as posições livres (0) do mapa para colocar os coletáveis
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


# =====================================================================
#  CLASSES
# =====================================================================

class Parede:
    # Classe base: uma parede que sempre existe (parede fixa)
    cor = cor_parede_fixa

    def __init__(self, x, y, comprimento_parede, largura_parede, cor_parede=None):
        self.retangulo = pygame.Rect(x, y, comprimento_parede, largura_parede)
        if cor_parede != None:
            self.cor = cor_parede

    def ativa(self, eclipse):
        # A parede fixa está sempre ativa. As filhas mudam isso
        return True

    def desenhar(self, tela, eclipse):
        # Só desenha se estiver ativa na fase atual
        if self.ativa(eclipse):
            pygame.draw.rect(tela, self.cor, self.retangulo)


class ParedeRoxa(Parede):
    # Parede do Luar: só existe quando NÃO é eclipse
    cor = cor_parede_roxa

    def ativa(self, eclipse):
        return not eclipse


class ParedeAzul(Parede):
    # Parede do Eclipse: só existe quando é eclipse
    cor = cor_parede_azul

    def ativa(self, eclipse):
        return eclipse


class GerenciadorDeParedes:
    # Guarda todas as paredes (do mapa e das fases) e controla Luar e Eclipse
    def __init__(self):
        self.paredes = []

        # Adiciona as paredes da matriz MAPA
        paredes_do_mapa = obter_paredes(MAPA, tamanho_tile)
        for retangulo in paredes_do_mapa:
            self.paredes.append(
                Parede(retangulo.x, retangulo.y, retangulo.width, retangulo.height, cor_parede_mapa)
            )

        # Adiciona paredes fixas extras (se houver)
        for item in paredes_fixas:
            self.paredes.append(Parede(*item))

        # Adiciona paredes roxas (Luar)
        for item in paredes_roxas:
            self.paredes.append(ParedeRoxa(*item))

        # Adiciona paredes azuis (Eclipse)
        for item in paredes_azuis:
            self.paredes.append(ParedeAzul(*item))

        self.eclipse = False    # False = Luar, True = Eclipse

    def paredes_bloqueando(self):
        # Devolve a lista de retangulos das paredes ativas agora
        retangulos = []
        for parede in self.paredes:
            if parede.ativa(self.eclipse):
                retangulos.append(parede.retangulo)

        return retangulos

    def trocar_fase(self, retangulo_jogador):
        # Chame quando apertar o E
        paredes_que_aparecem = []
        for parede in self.paredes:
            if parede.ativa(not self.eclipse):
                paredes_que_aparecem.append(parede.retangulo)

        # Se o jogador estiver no lugar onde a parede ia aparecer, não deixa trocar
        if retangulo_jogador.collidelist(paredes_que_aparecem) != -1:
            return

        self.eclipse = not self.eclipse

    def desenhar(self, tela):
        for parede in self.paredes:
            parede.desenhar(tela, self.eclipse)

    def reiniciar(self):
        self.eclipse = False


class Lava:
    # A lava que surge depois de pegar alguns coletáveis e sobe até o topo
    def __init__(self):
        self.velocidade = velocidade_lava
        self.coletaveis_necessarios = coletaveis_para_lava
        self.ativa = False
        self.y = largura    # começa logo abaixo da tela

    def atualizar(self, total_coletados):
        if total_coletados >= self.coletaveis_necessarios:
            self.ativa = True

        if self.ativa:
            self.y = self.y - self.velocidade

    def retangulo(self):
        return pygame.Rect(0, int(self.y), comprimento, largura)

    def desenhar(self, tela):
        if self.ativa:
            pygame.draw.rect(tela, cor_lava, self.retangulo())

    def tocou(self, retangulo_jogador):
        if self.ativa == False:
            return False

        return retangulo_jogador.colliderect(self.retangulo())

    def reiniciar(self):
        self.ativa = False
        self.y = largura


class Porta:
    # A porta de saída: chegar nela (com os coletáveis pegos) é a vitória
    def __init__(self):
        self.retangulo = pygame.Rect(posicao_porta)
        self.precisa_todos = precisa_todos_coletaveis

    def desenhar(self, tela):
        pygame.draw.rect(tela, cor_porta, self.retangulo)

    def chegou(self, retangulo_jogador, coletaveis_restantes):
        if retangulo_jogador.colliderect(self.retangulo) == False:
            return False

        if self.precisa_todos and coletaveis_restantes > 0:
            return False

        return True

        self.ativa = False
        self.y = largura
