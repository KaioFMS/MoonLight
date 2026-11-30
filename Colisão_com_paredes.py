import pygame
from pygame.locals import *
from sys import exit
from random import randint


pygame.init()

tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Teste")
relogio = pygame.time.Clock()

loop = False

# Centralizar o retângulo vermelho
x = 640/2
y = 480/2

x_roxo = randint(40, 600)
y_roxo = randint(50, 430)

# Pontos das linhas: (x1, y1) até (x2, y2)
linha1_inicio, linha1_fim = (150, 100), (150, 380)
linha2_inicio, linha2_fim = (150, 380), (500, 380)


while not loop:
    # Fps
    relogio.tick(60)

    # Limpa a tela
    tela.fill((0,0,0))

    # Guarda a posição antes de andar
    x_antigo = x
    y_antigo = y

    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

    if pygame.key.get_pressed()[K_w]:
        y = y - 5
    
    if pygame.key.get_pressed()[K_a]:
        x = x - 5

    if pygame.key.get_pressed()[K_d]:
        x = x + 5

    if pygame.key.get_pressed()[K_s]:
        y = y + 5

    # Desenha as linhas brancas
    pygame.draw.line(tela, (255, 255, 255), linha1_inicio, linha1_fim, 3)
    pygame.draw.line(tela, (255, 255, 255), linha2_inicio, linha2_fim, 3)

    # Desenha o quadrado vermelho na nova posição
    reta_vermelho = pygame.draw.rect(tela, (255, 0, 0), (x, y, 40, 50))
    linha_roxa1 = pygame.draw.rect(tela, (155, 0, 230), (x_roxo, y_roxo, 40, 50))

    # Se tocar em alguma linha, volta para a posição anterior
    if reta_vermelho.clipline(linha1_inicio, linha1_fim) or reta_vermelho.clipline(linha2_inicio, linha2_fim):
        x = x_antigo
        y = y_antigo

    if reta_vermelho.colliderect(linha_roxa1):
        x_roxo = randint(40, 600)
        y_roxo = randint(50, 430)
        

    pygame.display.update()
