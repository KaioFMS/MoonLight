import pygame
from pygame import *
from sys import exit

import mecanicas

# 
#  ARQUIVO SÓ PARA TESTAR as mecânicas (o jogo de verdade vai ter o
#  personagem, o mapa e os coletáveis feitos pelo resto de ocês).
#
#  Controles: W A S D mexem, e troca Luar/Eclipse,
#             ESPAÇO finge que pegou um coletável, R reinicia
# 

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

x = 620
y = 640
total_coletados = 0
perdeu = False


while True:
    relogio.tick(60)

    tela.fill((10, 10, 25))

    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

        if event.type == KEYDOWN:
            # E: troca de fase
            if event.key == K_e:
                paredes.trocar_fase(pygame.Rect(x, y, 40, 40))

            # Espaço: finge que pegou um coletável
            if event.key == K_SPACE: # ---> Apertando espaço 3 vezes, a lava começa a subir
                total_coletados = total_coletados + 1

            # R: reinicia
            if event.key == K_r:
                x = 620
                y = 640
                total_coletados = 0
                perdeu = False
                paredes.reiniciar()
                lava.reiniciar()

    if perdeu == False:
        x, y = movimentacao(x, y, paredes.paredes_bloqueando())
        lava.atualizar(total_coletados)

    paredes.desenhar(tela)
    lava.desenhar(tela)
    retangulo_jogador = pygame.draw.rect(tela, (255, 255, 255), (x, y, 40, 40))

    if lava.tocou(retangulo_jogador):
        perdeu = True

    if perdeu:
        texto = fonte.render("A lava pegou você! Aperte R", True, (255, 255, 255))
        tela.blit(texto, (460, 340))

    pygame.display.update()