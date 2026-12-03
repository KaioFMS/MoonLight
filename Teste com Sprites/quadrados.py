import pygame
from pygame.locals import *
from sys import exit 
from random import randint

pygame.init()

def reiniciar_jogo(pontos_verm, pontos_verde, pontos_azul, vida, velocidade, x, y, x_vermelho, x_verde, x_azul, y_verde, y_azul, y_vermelho, x_roxo, y_roxo, morreu):
    pontos_verm = 0
    pontos_verde = 0
    pontos_azul = 0
    vida = 3
    velocidade = 0
    x = 25
    y = 25
    x_vermelho = randint(50, 1150)
    y_vermelho = randint(90, 650)
    x_verde = randint(50, 1150)
    y_verde = randint(90, 650)
    x_azul = randint(50, 1150)
    y_azul = randint(90, 650)
    x_roxo = randint(50, 1150)
    y_roxo = randint(90, 650)
    morreu = False
    return pontos_verm, pontos_verde, pontos_azul, vida, velocidade, x, y, x_vermelho, x_verde, x_azul, y_verde, y_azul, y_vermelho, x_roxo, y_roxo, morreu

def movimentacao(x,y, velocidade):
    if pygame.key.get_pressed()[K_a] or pygame.key.get_pressed()[K_LEFT]:
        x -= (20 + velocidade)
    if pygame.key.get_pressed()[K_d] or pygame.key.get_pressed()[K_RIGHT]:
        x += (20 + velocidade)
    if pygame.key.get_pressed()[K_w] or pygame.key.get_pressed()[K_UP]:
        y -= (20 + velocidade)
    if pygame.key.get_pressed()[K_s] or pygame.key.get_pressed()[K_DOWN]:
        y += (20 + velocidade)
    return x, y, velocidade

x = 25
y = 25

x_vermelho = randint(50, 1150)
y_vermelho = randint(90, 650)

x_verde = randint(50, 1150)
y_verde = randint(90, 650)

x_azul = randint(50, 1150)
y_azul = randint(90, 650)

x_roxo = randint(50, 1150)
y_roxo = randint(90, 650)

pinicio_esquerda = (0,0)
pinicio_direita = (1400,0)
pfinal_esquerda = (0,700)
pfinal_direita = (1400,700)

fonte = pygame.font.SysFont('comicsansms', 35, False, False)
fonte2 = pygame.font.SysFont('arial', 50, True, True)
fonte3 = pygame.font.SysFont('arial', 15, True, True)

pontos_verm = 0
pontos_verde = 0
pontos_azul = 0

tela = pygame.display.set_mode((1400, 700))
pygame.display.set_caption("joguinho")
relogio = pygame.time.Clock()

velocidade = 0
vida = 3
morreu = False

alien = pygame.image.load('imagens/character_beige_idle.png').convert_alpha()
alien = pygame.transform.scale(alien, (50,50))
while True:
    #fps
    relogio.tick(30)
    #limpa a tela
    tela.fill((0, 0, 0))
    #texto na tela
    mensagem_verm = f"pontos: {pontos_verm}"
    mensagem_verde = f"pontos: {pontos_verde}"
    mensagem_azul = f"pontos: {pontos_azul}"

    texto_formatado1 = fonte.render(mensagem_verm, True, (255, 0, 0))
    texto_formatado2 = fonte.render(mensagem_verde, True, (0, 255, 0))
    texto_formatado3 = fonte.render(mensagem_azul, True, (0, 0, 255))
    #para fechar a janela
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

  
    x, y, velocidade = movimentacao(x,y,velocidade)

    parede_sup = pygame.draw.line(tela, (120, 120, 120), pinicio_esquerda, pinicio_direita, 10)
    parede_esquerda = pygame.draw.line(tela, (120, 120, 120), pinicio_esquerda, pfinal_esquerda, 10)
    parede_direita = pygame.draw.line(tela, (120, 120, 120), pinicio_direita, pfinal_direita, 10)
    parede_inf = pygame.draw.line(tela, (120, 120, 120), pfinal_esquerda, pfinal_direita, 10)

    # limites
    metade = alien.get_width() // 2
    x = max(5 + metade, min(x, 1400 - 5 - metade))
    y = max(5 + metade, min(y, 700 - 5 - metade))

    ret_amarelo = alien.get_rect(center=(x, y))
    tela.blit(alien, ret_amarelo)
    tela.blit(alien, ret_amarelo)
    ret_vermelho = pygame.draw.rect(tela, (255, 0, 0), (x_vermelho, y_vermelho, 50, 50))
    ret_verde = pygame.draw.rect(tela, (0, 255, 0), (x_verde, y_verde, 50, 50))
    ret_azul = pygame.draw.rect(tela, (0, 0, 255), (x_azul, y_azul, 50, 50))
    ret_roxo = pygame.draw.rect(tela, (157, 0, 255), (x_roxo, y_roxo, 50, 50))

        
    #colisão
    if vida == 0:
        morreu = True
        while morreu:
            tela.fill((0, 0, 0))
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    exit()
                if event.type == KEYDOWN:
                    if event.key == K_r:
                        pontos_verm, pontos_verde, pontos_azul, vida, velocidade, x, y, x_vermelho, x_verde, x_azul, y_verde, y_azul, y_vermelho, x_roxo, y_roxo, morreu = reiniciar_jogo(pontos_verm, pontos_verde, pontos_azul, vida, velocidade, x, y, x_vermelho, x_verde, x_azul, y_verde, y_azul, y_vermelho, x_roxo, y_roxo, morreu)

            jaera = fonte2.render('WASTED', False, (255, 0, 0))
            rect = jaera.get_rect(center=(700, 350))
            reinicia = fonte3.render("pressione 'r' para reiniciar", False, (255, 255, 0))
            rect2 = reinicia.get_rect(center=(700, 395))

            tela.blit(jaera, rect)
            tela.blit(reinicia, rect2)
            
            pygame.display.update()

    ret_amarelo_colisao = ret_amarelo.inflate(25, 25)

    if ret_amarelo_colisao.colliderect(ret_vermelho): 
        x_vermelho = randint(50, 1150)
        y_vermelho = randint(90, 650)
        pontos_verm += 1

    if ret_amarelo_colisao.colliderect(ret_verde):
        x_verde = randint(50, 1150)
        y_verde = randint(90, 650)
        pontos_verde += 1

    if ret_amarelo_colisao.colliderect(ret_azul): #quadrado da velocidade
        x_azul = randint(50, 1150)
        y_azul = randint(90, 650)
        pontos_azul += 1
        if pontos_azul <= 3:
            velocidade += 2

    if ret_amarelo_colisao.colliderect(ret_roxo): #quadrado de dano
        x_roxo = randint(50, 1150)
        y_roxo = randint(90, 650)
        vida -= 1



    tela.blit(texto_formatado1, (200, 45))
    tela.blit(texto_formatado2, (600, 45))
    tela.blit(texto_formatado3, (1000, 45))

    pygame.display.update()