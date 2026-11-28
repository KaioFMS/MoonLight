import pygame
from pygame.locals import *
from sys import exit 
from random import randint

pygame.init()

pygame.mixer.music.set_volume(0.15)
musica_de_fundo = pygame.mixer.music.load("Sapio - Dreams Are Better Awake.mp3")
pygame.mixer.music.play(-1)

barulho_colisao = pygame.mixer.Sound("smw_1-up.wav")
barulho_colisao.set_volume(0.35)

x = 0
y = 0

x_vermelho = randint(50, 590)
y_vermelho = randint(50, 430)

fonte = pygame.font.SysFont('comicsansms', 35, False, False)
pontos = 0

tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption("joguinho")
relogio = pygame.time.Clock()

while True:
    #fps
    relogio.tick(30)
    #limpa a tela
    tela.fill((0, 0, 0))
    #texto na tela
    mensagem = f"pontos: {pontos}"
    texto_formatado = fonte.render(mensagem, True, (255, 255, 255))
    #para fechar a janela
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

    #movimentação
    if pygame.key.get_pressed()[K_a]:
        x -= 20
    if pygame.key.get_pressed()[K_d]:
        x += 20
    if pygame.key.get_pressed()[K_w]:
        y -= 20
    if pygame.key.get_pressed()[K_s]:
        y += 20

    #objetos
    ret_amarelo = pygame.draw.rect(tela, (255, 255, 0), (x, y, 50, 50))
    ret_vermelho = pygame.draw.rect(tela, (255, 0, 0), (x_vermelho, y_vermelho, 50, 50))

    #colisão
    if ret_amarelo.colliderect(ret_vermelho):
        x_vermelho = randint(50, 590)
        y_vermelho = randint(50, 430)
        pontos += 1
        barulho_colisao.play()

    tela.blit(texto_formatado, (420, 30))
    pygame.display.update()
    