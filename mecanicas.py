import pygame
from pygame import *
 
# =====================================================================
#  MECÂNICAS (POO): paredes Luar/Eclipse e lava
#
#  Esse arquivo NÃO abre janela e NÃO tem o loop do jogo.
#  Ele só tem as configurações e as classes, para o arquivo principal
#  importar com:   import mecanicas
# =====================================================================
 
 
# =====================================================================
#  CONFIGURAÇÕES  (quem for fazer o mapa só precisa mexer aqui)
# =====================================================================
 
# Tamanho da tela (tem que ser o mesmo do jogo principal)
comprimento = 1280
largura = 720
 
# Cores
cor_parede_roxa = (140, 60, 220)    # Luar
cor_parede_azul = (0, 200, 220)     # Eclipse
cor_parede_fixa = (70, 70, 90)      # paredes que nunca mudam
cor_lava = (255, 90, 0)
 
# Cada parede é uma tupla: (x, y, comprimento, largura)
# comprimento = tamanho na horizontal / largura = tamanho na vertical
 
# Paredes roxas: só existem no LUAR
paredes_roxas = [
    (300, 500, 400, 30),
    (900, 300, 30, 300),
    (200, 150, 300, 30),
]
 
# Paredes azuis: só existem no ECLIPSE
paredes_azuis = [
    (300, 500, 400, 30),
    (600, 200, 30, 300),
    (800, 100, 300, 30),
]
 
# Paredes fixas: sempre existem (as bordas da tela já estão aqui)
paredes_fixas = [
    (0, 0, 1280, 20),
    (0, 700, 1280, 20),
    (0, 0, 20, 720),
    (1260, 0, 20, 720),
]
 
# Lava
coletaveis_para_lava = 3     # quantos coletáveis o jogador precisa pegar para a lava surgir
velocidade_lava = 0.5        # pixels por frame (60 frames = 1 segundo). Maior = mais rápido
 
 
# =====================================================================
#  CLASSES
# =====================================================================
 
class Parede:
    # Classe base: uma parede que sempre existe (parede fixa)
    cor = cor_parede_fixa
 
    def __init__(self, x, y, comprimento_parede, largura_parede):
        self.retangulo = pygame.Rect(x, y, comprimento_parede, largura_parede)
 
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
    # Guarda todas as paredes e controla a troca entre Luar e Eclipse
    def __init__(self):
        self.paredes = []
 
        for item in paredes_fixas:
            self.paredes.append(Parede(*item))
 
        for item in paredes_roxas:
            self.paredes.append(ParedeRoxa(*item))
 
        for item in paredes_azuis:
            self.paredes.append(ParedeAzul(*item))
 
        self.eclipse = False    # False = Luar, True = Eclipse
 
    def paredes_bloqueando(self):
        # Devolve a lista de retangulos das paredes ativas agora
        # Use essa lista na colisão do personagem (collidelist)
        retangulos = []
        for parede in self.paredes:
            if parede.ativa(self.eclipse):
                retangulos.append(parede.retangulo)
 
        return retangulos
 
    def trocar_fase(self, retangulo_jogador):
        # Chame quando apertar o E
        # Primeiro descobre quais paredes iam aparecer se a troca acontecesse
        paredes_que_aparecem = []
        for parede in self.paredes:
            if parede.ativa(not self.eclipse):
                paredes_que_aparecem.append(parede.retangulo)
 
        # Se o jogador estiver no lugar onde a parede ia aparecer, não deixa trocar
        # (senão ele ficaria preso dentro da parede)
        # collidelist devolve -1 quando não bate em nenhuma parede da lista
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
        # Chame uma vez por frame, passando quantos coletáveis o jogador já pegou
        # Quando pegou o suficiente, a lava liga (e não desliga mais)
        if total_coletados >= self.coletaveis_necessarios:
            self.ativa = True
 
        # Se estiver ativa, sobe um pouco
        if self.ativa:
            self.y = self.y - self.velocidade
 
    def retangulo(self):
        # A lava vai do self.y até o fim da tela
        return pygame.Rect(0, int(self.y), comprimento, largura)
 
    def desenhar(self, tela):
        if self.ativa:
            pygame.draw.rect(tela, cor_lava, self.retangulo())
 
    def tocou(self, retangulo_jogador):
        # Devolve True se o jogador encostou na lava
        if self.ativa == False:
            return False
 
        return retangulo_jogador.colliderect(self.retangulo())
 
    def reiniciar(self):
        self.ativa = False
        self.y = largura