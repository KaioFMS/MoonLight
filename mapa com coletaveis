import pygame
from pygame.locals import *
from sys import exit
from random import randint
from random import choice
import tile_map

pygame.init()

tamanho_tile = 32
qtd_linhas = 20
qtd_colunas = 20
largura = tamanho_tile * qtd_colunas
altura = tamanho_tile * qtd_linhas
x = tamanho_tile * 10
y = tamanho_tile * 1
mapa = tile_map.MAPA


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


def desenhar_mapa(tela, mapa, tamanho_tile):
    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):
            codigo_mapa = mapa[linha][coluna]
            x_parede = coluna * tamanho_tile
            y_parede = linha * tamanho_tile
            if codigo_mapa == 0:
                continue
            elif codigo_mapa == 1:
                pygame.draw.rect(
                    tela, (0, 0, 100), (x_parede, y_parede, tamanho_tile, tamanho_tile)
                )

def colisao_coletaveis(item, lista_itens, jogador,):
        jogador_colisao = jogador.inflate(10, 10)
        if jogador_colisao.colliderect(item):
            lista_itens.remove(item)
        return lista_itens

class Coletavel(pygame.sprite.Sprite): # Essa é a classe dos coletáveis, eles vão ter que ter um nome, um tamanho e um tipo. O tipo e so pra diferenciar nos tres coletaveis
    def __init__(self, name, size, tipo): # por enquanto coloquei como sendo vermelho, verde e azul mas poderia ser pera, abacate e cenoura por exemplo.
        pygame.sprite.Sprite.__init__(self)
        self.name = name
        self.size = size
        self.tipo = tipo

    def draw_colectable(self, lista_lugares): #Em uma lista pre-setada de lugares a ordem deles vai ser aleatoria. Pode ser que o coletavel 2 esteja em cima em uma partida e embaixo em outra
        posicao = choice(lista_lugares)
        lista_lugares.remove(posicao)
        x_objeto = posicao[0]
        y_objeto = posicao[1]
        self.rect = pygame.Rect(x_objeto, y_objeto, self.size[0], self.size[1])
        pygame.draw.rect(tela, self.tipo, self.rect)


tela = pygame.display.set_mode((largura, altura))
fps = pygame.time.Clock()
paredes = obter_paredes(mapa, tamanho_tile)
pygame.display.set_caption("Mapa")
rect_red = pygame.Rect((x, y, tamanho_tile // 2, tamanho_tile // 2))
velocidade = 5

while True:
    fps.tick(60)
    tela.fill((0, 0, 0))
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
    dx = 0
    dy = 0

    if pygame.key.get_pressed()[K_w]:
        dy = -velocidade
    elif pygame.key.get_pressed()[K_a]:
        dx = -velocidade
    elif pygame.key.get_pressed()[K_s]:
        dy = velocidade
    elif pygame.key.get_pressed()[K_d]:
        dx = velocidade
    rect_red.x += dx
    for parede in paredes:
        if rect_red.colliderect(parede):
            if dx > 0:
                rect_red.right = parede.left
            elif dx < 0:
                rect_red.left = parede.right
    rect_red.y += dy
    for parede in paredes:
        if rect_red.colliderect(parede):
            if dy > 0:
                rect_red.bottom = parede.top
            elif dy < 0:
                rect_red.top = parede.bottom
    if rect_red.top < 0:
        rect_red.top = 0
    if rect_red.bottom > altura:
        rect_red.bottom = altura
    desenhar_mapa(tela, mapa, tamanho_tile)
    pygame.draw.rect(
        tela, (255, 0, 0), rect_red
    ) 

    pygame.display.update()
