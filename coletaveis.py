import pygame
from pygame import *
from random import choice

CORES = {
    'fragmento': (220, 50, 50),
    'pergaminho': (50, 200, 80),
    'cristal': (60, 120, 255),
}

class Coletavel(pygame.sprite.Sprite):
    # Essa é a classe dos coletáveis, eles vão ter que ter um nome, um tamanho e um tipo. O tipo e so pra diferenciar nos tres coletaveis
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
        
    def desenhar(self, tela):
        pygame.draw.rect(tela, CORES[self.tipo], self.rect)


class Fragmento(Coletavel):
    def invencivel(self, imortal):
        imortal = True
        return imortal
        

class Pergaminho(Coletavel):
    def atravesar_parede(self, intangivel):
        intangivel = True
        return intangivel

class Cristal(Coletavel):
    def e_veloz(self):
        forma_astral = True
        return forma_astral

def criar_coletaveis(posicoes_coletaveis, coletaveis):
    posicoes = list(posicoes_coletaveis)
    for i in range(3):
        fragmento = Fragmento(f'Fragmento {i}', (20,20), 'fragmento')
        fragmento.draw_colectable(posicoes)
        coletaveis.append(fragmento)
    for i in range(3):
        pergaminho = Pergaminho(f'Pergaminho {i}', (20,20), 'pergaminho')
        pergaminho.draw_colectable(posicoes)
        coletaveis.append(pergaminho)
    for i in range(3):
        cristal = Cristal(f'Cristal {i}', (20,20), 'cristal')
        cristal.draw_colectable(posicoes)
        coletaveis.append(cristal)
    return coletaveis

def colisao_coletaveis(item, lista_itens, jogador, pontos_frag, pontos_perg, pontos_cristal, imortal, intangivel, forma_astral):
    jogador_colisao = jogador.inflate(10, 10)
    if jogador_colisao.colliderect(item.rect): 
        if item.tipo == 'fragmento':
            pontos_frag += 1
            imortal = item.invencivel(imortal)
            intangivel = False
            forma_astral = False
        elif item.tipo == 'pergaminho':
            pontos_perg += 1
            intangivel = item.atravesar_parede(intangivel)
            imortal = False
            forma_astral = False
        elif item.tipo == 'cristal':
            pontos_cristal += 1
            forma_astral = item.e_veloz(forma_astral)
            imortal = False
            intangivel = False
        lista_itens.remove(item)
    return lista_itens, jogador, pontos_frag, pontos_perg, pontos_cristal, imortal, intangivel, forma_astral
