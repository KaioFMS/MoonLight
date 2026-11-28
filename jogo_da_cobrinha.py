import pygame
from pygame.locals import *
from sys import exit 
from random import randint

pygame.init()

pygame.mixer.music.set_volume(0.05)
musica_de_fundo = pygame.mixer.music.load("Sapio - Dreams Are Better Awake.mp3")
pygame.mixer.music.play(-1)

barulho_colisao = pygame.mixer.Sound("smw_1-up.wav")
barulho_colisao.set_volume(0.035)

x_cobrinha = 80
y_cobrinha = 240

x_maca = randint(50, 590)
y_maca = randint(50, 430)

fonte = pygame.font.SysFont('arial', 30, True, True)
fonte2 = pygame.font.SysFont('arial', 50, True, True)
fonte3 = pygame.font.SysFont('arial', 15, True, True)
pontos = 0

tela = pygame.display.set_mode((640, 480))
pygame.display.set_caption("joguinho")
relogio = pygame.time.Clock()

lista_cobrinha = []
comprimento = 5
direction = 'right'

morreu = False

def aumenta_cobrinha(lista_cobrinha):
    for x_y in lista_cobrinha:
        pygame.draw.rect(tela, (0, 255, 0), (x_y[0], x_y[1], 20, 20))    

def reiniciar_jogo(pontos, comprimento, x_cobrinha, y_cobrinha, lista_cobrinha, lista_cabeca, x_maca, y_maca, direction, morreu):
    pontos = 0
    comprimento = 5
    x_cobrinha = 80
    y_cobrinha = 240
    lista_cobrinha = []
    lista_cabeca = []
    x_maca = randint(50, 590)
    y_maca = randint(50, 430)
    direction = 'right'
    morreu = False
    return pontos, comprimento, x_cobrinha, y_cobrinha, lista_cobrinha, lista_cabeca, x_maca, y_maca, direction, morreu

while True:
    #fps
    relogio.tick(30)
    #limpa a tela
    tela.fill((0, 0, 0))
    #texto na tela
    mensagem = f"pontos: {pontos}"
    texto_formatado = fonte.render(mensagem, False, (255, 255, 255))
    
    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

    #movimentação
        if event.type == KEYDOWN:
            if event.key == K_a and direction != 'right':
                direction = 'left'
            elif event.key == K_d and direction != 'left':
                direction = 'right'
            elif event.key == K_s and direction != 'up':
                direction = 'down'
            elif event.key == K_w and direction != 'down':
                direction = 'up'
    if direction == 'left':
        x_cobrinha -= 10
    elif direction == 'right':
        x_cobrinha += 10
    elif direction == 'down':
        y_cobrinha += 10
    elif direction == 'up':
        y_cobrinha -= 10

    #objetos
    cobrinha = pygame.draw.rect(tela, (0, 255, 0), (x_cobrinha, y_cobrinha, 20, 20))
    maca = pygame.draw.rect(tela, (255, 0, 0), (x_maca, y_maca, 20, 20))

    #pega maçã
    if cobrinha.colliderect(maca):
        x_maca = randint(50, 590)
        y_maca = randint(50, 430)
        pontos += 1
        barulho_colisao.play()

        comprimento += 1

    lista_cabeca = []
    lista_cabeca.append(x_cobrinha)
    lista_cabeca.append(y_cobrinha)

    lista_cobrinha.append(lista_cabeca)

    #encosta em si mesmo ou nos limiets
    if lista_cobrinha.count(lista_cabeca) > 1 or x_cobrinha > 630 or x_cobrinha < 0 or y_cobrinha > 470 or y_cobrinha < 0:
        morreu = True
        while morreu:
            tela.fill((0, 0, 0))
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    exit()
                if event.type == KEYDOWN:
                    if event.key == K_r:
                        pontos, comprimento, x_cobrinha, y_cobrinha, lista_cobrinha, lista_cabeca, x_maca, y_maca, direction, morreu = reiniciar_jogo(pontos, comprimento, x_cobrinha, y_cobrinha, lista_cobrinha, lista_cabeca, x_maca, y_maca, direction, morreu)

            sefudeu = fonte2.render('WASTED', False, (255, 0, 0))
            reinicia = fonte3.render("pressione 'r' para reiniciar", False, (255, 255, 0))
            
            tela.blit(sefudeu, (215, 180))
            tela.blit(reinicia, (225, 300))
            
            pygame.display.update()

    if len(lista_cobrinha) > comprimento:
        del lista_cobrinha[0]

    aumenta_cobrinha(lista_cobrinha)

    tela.blit(texto_formatado, (420, 30))
    
    pygame.display.update()