import pygame
from pygame import *
from random import choice

CORES = {
    'fragmento': (220, 50, 50),
    'pergaminho': (50, 200, 80),
    'cristal': (60, 120, 255),
    'cajado': (200, 180, 50)
}

pos_cajado = (312, 552)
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

    
    def definir_posicao_fixa(self, x, y):
        self.rect = pygame.Rect(x, y, self.size[0], self.size[1])

class Fragmento(Coletavel):
    def invencivel(self):
        imortal = True
        return imortal
        

class Pergaminho(Coletavel):
    def atravesar_parede(self):
        intangivel = True
        return intangivel

class Cristal(Coletavel):
    def e_veloz(self):
        forma_astral = True
        return forma_astral

class Cajado(Coletavel):
    def liberar_poder(self):
        return True

def criar_coletaveis(posicoes_coletaveis, coletaveis):
    posicoes = list(posicoes_coletaveis)
    cajado = Cajado('Cajado', (16, 24), 'cajado')
    cajado.definir_posicao_fixa(pos_cajado[0], pos_cajado[1])
    coletaveis.append(cajado)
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

def colisao_coletaveis(item, lista_itens, jogador, pontos_frag, pontos_perg, pontos_cristal, imortal, intangivel, forma_astral, tem_cajado):
    jogador_colisao = jogador.inflate(10, 10)
    if jogador_colisao.colliderect(item.rect): 
        if item.tipo == 'fragmento':
            pontos_frag += 1
            imortal = item.invencivel()
            intangivel = False
            forma_astral = False
        elif item.tipo == 'pergaminho':
            pontos_perg += 1
            intangivel = item.atravesar_parede()
            imortal = False
            forma_astral = False
        elif item.tipo == 'cristal':
            pontos_cristal += 1
            forma_astral = item.e_veloz()
            imortal = False
            intangivel = False
        elif item.tipo == 'cajado':
            tem_cajado = item.liberar_poder()
        lista_itens.remove(item)
    return lista_itens, jogador, pontos_frag, pontos_perg, pontos_cristal, imortal, intangivel, forma_astral, tem_cajado
