import pygame
from pygame.locals import *
from sys import exit 
from random import choice
from random import randint


pygame.init()



def colisao_coletaveis(item, lista_itens, jogador, pontos_verm, pontos_verde, pontos_azul):
        jogador_colisao = jogador.inflate(10, 10)
        if jogador_colisao.colliderect(item): 
            if item.tipo == 'red':
                pontos_verm += 1
            elif item.tipo == 'green':
                pontos_verde += 1
            elif item.tipo == 'blue':
                pontos_azul += 1
            lista_itens.remove(item)
        return lista_itens,pontos_verm,pontos_verde,pontos_azul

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

def criar_coletaveis(locais_possiveis):
    localizacoes = []
    lugares_morte = []

    for i in locais_possiveis:
        localizacoes.append(i)

    coletavel_vermelho_1 = Coletavel("Coletavel Vermelho 1", (20,20), "red")
    coletavel_vermelho_1.draw_colectable(localizacoes)

    coletavel_vermelho_2 = Coletavel("Coletavel Vermelho 2", (20,20), "red")
    coletavel_vermelho_2.draw_colectable(localizacoes)

    coletavel_vermelho_3 = Coletavel("Coletavel Vermelho 3", (20,20), "red")
    coletavel_vermelho_3.draw_colectable(localizacoes)


    coletavel_verde_1 = Coletavel("Coletavel Verde 1", (20,20), "green")
    coletavel_verde_1.draw_colectable(localizacoes)

    coletavel_verde_2 = Coletavel("Coletavel Verde 2", (20,20), "green")
    coletavel_verde_2.draw_colectable(localizacoes)

    coletavel_verde_3 = Coletavel("Coletavel Verde 3", (20,20), "green")
    coletavel_verde_3.draw_colectable(localizacoes)

    coletavel_azul_1 = Coletavel("Coletavel Azul 1", (20,20), "blue")
    coletavel_azul_1.draw_colectable(localizacoes)

    coletavel_azul_2 = Coletavel("Coletavel Azul 2", (20,20), "blue")
    coletavel_azul_2.draw_colectable(localizacoes)

    coletavel_azul_3 = Coletavel("Coletavel Azul 3", (20,20), "blue")
    coletavel_azul_3.draw_colectable(localizacoes)

    coletaveis = [coletavel_vermelho_1,coletavel_vermelho_2,coletavel_vermelho_3,coletavel_verde_1,coletavel_verde_2,coletavel_verde_3,coletavel_azul_1,coletavel_azul_2,coletavel_azul_3]
    return coletaveis

locais_possiveis = [(100, 50), (350, 100), (600, 50), (900, 120), (1100, 250), (800, 400), (550, 350), (300, 400), (50, 250)] # A ser definido ainda

fonte = pygame.font.SysFont('comicsansms', 35, False, False)

pontos_verm = 0
pontos_verde = 0
pontos_azul = 0

coletaveis = criar_coletaveis(locais_possiveis)
#Draw os coletaveis restantes na tela/mapa. Devem ser escritos no mais ou no arquivo de mapas
for item in coletaveis:
    pygame.draw.rect(tela, item.tipo, item.rect)
#colisão colocar dentro do loop 
for i in coletaveis:
    lista_itens,pontos_verm,pontos_verde,pontos_azul,vida = colisao_coletaveis(i, coletaveis, ret_amarelo, pontos_verm, pontos_verde, pontos_azul,vida)
