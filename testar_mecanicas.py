import pygame
from pygame import *
from sys import exit

import mecanicas

# =====================================================================
#  ARQUIVO SÓ PARA TESTAR as mecânicas (o jogo de verdade vai ter o
#  personagem, o mapa e os coletáveis feitos pelo resto do grupo).
#
#  Controles: W A S D mexem, E troca Luar/Eclipse, R reinicia
#  Os coletáveis amarelos daqui são só de teste (Kaiozin vai fazer os originais)
# =====================================================================

# Posição (x, y) de cada coletável de teste
posicoes_coletaveis = [
    (150, 600),
    (500, 400),
    (1000, 450),
    (700, 100),
    (250, 80),
]


class Coletavel:
    # Coletável SIMPLES só para testar a lava
    def __init__(self, x, y):
        self.retangulo = pygame.Rect(x, y, 20, 20)

    def desenhar(self, tela):
        pygame.draw.rect(tela, (255, 220, 0), self.retangulo)


def criar_coletaveis():
    coletaveis = []
    for posicao in posicoes_coletaveis:
        coletaveis.append(Coletavel(posicao[0], posicao[1]))

    return coletaveis


def movimentacao(x, y, paredes):
    teclas = pygame.key.get_pressed()

    novo_x = x
    novo_y = y

    if teclas[K_w]:
        novo_y = novo_y - 5

    if teclas[K_a]:
        novo_x = novo_x - 5

    if teclas[K_s]:
        novo_y = novo_y + 5

    if teclas[K_d]:
        novo_x = novo_x + 5

    # Testa o movimento na horizontal primeiro
    jogador_teste = pygame.Rect(novo_x, y, 40, 40)
    if jogador_teste.collidelist(paredes) != -1:
        novo_x = x

    # Depois na vertical (assim o jogador desliza na parede)
    jogador_teste = pygame.Rect(novo_x, novo_y, 40, 40)
    if jogador_teste.collidelist(paredes) != -1:
        novo_y = y

    return novo_x, novo_y


pygame.init()

tela = pygame.display.set_mode((mecanicas.comprimento, mecanicas.largura))
pygame.display.set_caption("Teste das mecânicas")
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont("arial", 28)

# Cria os objetos das mecânicas
paredes = mecanicas.GerenciadorDeParedes()
lava = mecanicas.Lava()
porta = mecanicas.Porta()
coletaveis = criar_coletaveis()

x = 620
y = 640
total_coletados = 0
perdeu = False
ganhou = False


while True:
    relogio.tick(60)

    tela.fill((10, 10, 25))

    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

        if event.type == KEYDOWN:
            # E: troca de fase
            if event.key == K_e and perdeu == False and ganhou == False:
                paredes.trocar_fase(pygame.Rect(x, y, 40, 40))

            # R: reinicia
            if event.key == K_r:
                x = 620
                y = 640
                total_coletados = 0
                perdeu = False
                ganhou = False
                paredes.reiniciar()
                lava.reiniciar()
                coletaveis = criar_coletaveis()

    if perdeu == False and ganhou == False:
        x, y = movimentacao(x, y, paredes.paredes_bloqueando())
        lava.atualizar(total_coletados)

    paredes.desenhar(tela)
    porta.desenhar(tela)

    for coletavel in coletaveis:
        coletavel.desenhar(tela)

    lava.desenhar(tela)
    retangulo_jogador = pygame.draw.rect(tela, (255, 255, 255), (x, y, 40, 40))

    if perdeu == False and ganhou == False:
        # Pegou algum coletável? (coletaveis[:] é uma cópia da lista,
        # assim dá para remover da original sem bagunçar o for)
        for coletavel in coletaveis[:]:
            if retangulo_jogador.colliderect(coletavel.retangulo):
                coletaveis.remove(coletavel)
                total_coletados = total_coletados + 1

        if lava.tocou(retangulo_jogador):
            perdeu = True

        # len(coletaveis) = quantos ainda faltam no mapa
        if porta.chegou(retangulo_jogador, len(coletaveis)):
            ganhou = True

    # Textos na tela
    if paredes.eclipse:
        texto = fonte.render("ECLIPSE (E para trocar)", True, (255, 255, 255))
    else:
        texto = fonte.render("LUAR (E para trocar)", True, (255, 255, 255))
    tela.blit(texto, (40, 40))

    texto = fonte.render("Coletáveis: " + str(total_coletados) + "/" + str(len(posicoes_coletaveis)), True, (255, 255, 255))
    tela.blit(texto, (40, 75))

    if perdeu:
        texto = fonte.render("A lava pegou você! Aperte R", True, (255, 255, 255))
        tela.blit(texto, (460, 340))

    if ganhou:
        texto = fonte.render("Você escapou! Aperte R", True, (255, 255, 255))
        tela.blit(texto, (490, 340))

    pygame.display.update()
