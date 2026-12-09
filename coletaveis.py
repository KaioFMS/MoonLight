import pygame
from random import choice
import os

CORES = {
    'fragmento': (220, 50, 50),
    'pergaminho': (50, 200, 80),
    'cristal': (60, 120, 255),
    'cajado': (200, 180, 50)
}

SPRITES = {
    'fragmento': 'assets/cristal_32.png',
    'pergaminho': 'assets/pergaminho_32.png',
    'cristal': 'assets/fragmento_32.png',
    'cajado': 'assets/cajado_48.png',
}

DURACAO_CRISTAL = 180
DURACAO_PERGAMINHO = 180

pos_cajado = (312, 552)


class Coletavel(pygame.sprite.Sprite):
    def __init__(self, name, size, tipo):
        super().__init__()
        self.name = name
        self.size = size
        self.tipo = tipo
        self.image = self._carregar_sprite()
        self.rect = self.image.get_rect()

    def _carregar_sprite(self):
        caminho = SPRITES.get(self.tipo)
        if caminho and os.path.exists(caminho):
            imagem_original = pygame.image.load(caminho).convert_alpha()
            return pygame.transform.smoothscale(imagem_original, self.size)
        
    def draw_colectable(self, lista_lugares):
        posicao = choice(lista_lugares)
        lista_lugares.remove(posicao)
        x_objeto = posicao[0]
        y_objeto = posicao[1]
        self.rect = pygame.Rect(x_objeto, y_objeto, self.size[0], self.size[1])

    def desenhar(self, tela):
        pygame.draw.rect(tela, CORES[self.tipo], self.rect)

    def definir_posicao_fixa(self, x, y):
        self.rect = pygame.Rect(x, y, self.size[0], self.size[1])

    def aplicar_efeito(self, jogador):
        pass


class Fragmento(Coletavel):
    def aplicar_efeito(self, jogador):
        jogador.coletar_fragmento()


class Pergaminho(Coletavel):
    def aplicar_efeito(self, jogador):
        jogador.coletar_pergaminho(DURACAO_PERGAMINHO)


class Cristal(Coletavel):
    def aplicar_efeito(self, jogador):
        jogador.coletar_cristal(DURACAO_CRISTAL)


class Cajado(Coletavel):
    def aplicar_efeito(self, jogador):
        jogador.coletar_cajado()



def criar_coletaveis(posicoes_coletaveis, coletaveis):
    posicoes = list(posicoes_coletaveis)
    cajado = Cajado('Cajado', (16, 24), 'cajado')
    cajado.definir_posicao_fixa(pos_cajado[0], pos_cajado[1])
    coletaveis.append(cajado)

    for i in range(3):
        fragmento = Fragmento(f'Fragmento {i}', (20, 20), 'fragmento')
        fragmento.draw_colectable(posicoes)
        coletaveis.append(fragmento)

    for i in range(3):
        pergaminho = Pergaminho(f'Pergaminho {i}', (20, 20), 'pergaminho')
        pergaminho.draw_colectable(posicoes)
        coletaveis.append(pergaminho)

    for i in range(3):
        cristal = Cristal(f'Cristal {i}', (20, 20), 'cristal')
        cristal.draw_colectable(posicoes)
        coletaveis.append(cristal)

    return coletaveis



def colisao_coletaveis(item, lista_itens, jogador, colidiu):
    jogador_colisao = jogador.hitbox.inflate(10, 10)
    if jogador_colisao.colliderect(item.rect):
        item.aplicar_efeito(jogador)
        lista_itens.remove(item)
        colidiu = True
    return lista_itens, colidiu
