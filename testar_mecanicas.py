import pygame
from pygame import *
from sys import exit
import random

import mecanicas
import coletaveis

# =====================================================================
#  JOGO PRINCIPAL INTEGRADO (Tela 640x640)
#
#  Controles: W A S D mexem, E troca Luar/Eclipse, R reinicia
# =====================================================================

tamanho_jogador = 22
velocidade_jogador = 4

# Posição inicial do jogador na entrada do mapa
x_inicial = 9 * mecanicas.tamanho_tile + 21
y_inicial = 18 * mecanicas.tamanho_tile + 5

# função que sorteia posições livres do mapa para os coletáveis
def gerar_posicoes_coletaveis(quantidade):
    caminhos = mecanicas.obter_caminhos_livres(mecanicas.MAPA, mecanicas.tamanho_tile)
    return random.sample(caminhos, quantidade)


# função que move o jogador e impede ele de atravessar a parede
def movimentacao(x, y, paredes):
    teclas = pygame.key.get_pressed()

    novo_x = x
    novo_y = y

    if teclas[K_w]:
        novo_y = novo_y - velocidade_jogador

    if teclas[K_a]:
        novo_x = novo_x - velocidade_jogador

    if teclas[K_s]:
        novo_y = novo_y + velocidade_jogador

    if teclas[K_d]:
        novo_x = novo_x + velocidade_jogador

    # Impede o jogador de sair por baixo da tela
    if novo_y > mecanicas.largura - tamanho_jogador:
        novo_y = mecanicas.largura - tamanho_jogador

    # Testa o movimento na horizontal primeiro
    jogador_teste = pygame.Rect(novo_x, y, tamanho_jogador, tamanho_jogador)
    if jogador_teste.collidelist(paredes) != -1:
        novo_x = x

    # Depois na vertical (assim o jogador desliza na parede)
    jogador_teste = pygame.Rect(novo_x, novo_y, tamanho_jogador, tamanho_jogador)
    if jogador_teste.collidelist(paredes) != -1:
        novo_y = y

    return novo_x, novo_y


# função que conta quantos coletáveis de cada tipo existem no mapa
def contar_tipos(lista_coletaveis):
    frag = 0
    perg = 0
    cristal = 0
    for objeto in lista_coletaveis:
        if objeto.tipo == 'fragmento':
            frag = frag + 1
        elif objeto.tipo == 'pergaminho':
            perg = perg + 1
        elif objeto.tipo == 'cristal':
            cristal = cristal + 1
    return frag, perg, cristal


pygame.init()

tela = pygame.display.set_mode((mecanicas.comprimento, mecanicas.largura))
pygame.display.set_caption("Teste das mecânicas")
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont("arial", 18)
fonte_aviso = pygame.font.SysFont("arial", 28)

# Cria os objetos das mecânicas
paredes = mecanicas.GerenciadorDeParedes()
lava = mecanicas.Lava()
porta = mecanicas.Porta()

posicoes_coletaveis = gerar_posicoes_coletaveis(12)
lista_coletaveis = []
lista_coletaveis = coletaveis.criar_coletaveis(posicoes_coletaveis, lista_coletaveis)

quantidade_frag, quantidade_perg, quantidade_cristal = contar_tipos(lista_coletaveis)

x = x_inicial
y = y_inicial
total_coletados = 0
perdeu = False
ganhou = False

pontos_frag = 0
pontos_perg = 0
pontos_cristal = 0

pontos_frag = 0
pontos_perg = 0
pontos_cristal = 0

imortal = False
intangivel = False
forma_astral = False

pos_cajado_inicial = (9 * mecanicas.tamanho_tile + 24, 17 * mecanicas.tamanho_tile + 4)
tem_cajado = False

while True:
    relogio.tick(60)

    tela.fill((10, 10, 25))

    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

        if event.type == KEYDOWN:
            # E: troca de fase
            if event.key == K_e and tem_cajado and perdeu == False and ganhou == False:
                paredes.trocar_fase(pygame.Rect(x, y, tamanho_jogador, tamanho_jogador))

            # R: reinicia
            if event.key == K_r:
                x = x_inicial
                y = y_inicial
                total_coletados = 0
                perdeu = False
                ganhou = False
                paredes.reiniciar()
                lava.reiniciar()
                posicoes_coletaveis = gerar_posicoes_coletaveis(12)
                lista_coletaveis = []
                lista_coletaveis = coletaveis.criar_coletaveis(posicoes_coletaveis, lista_coletaveis)
                pontos_frag = 0
                pontos_perg = 0
                pontos_cristal = 0
                tem_cajado = False
                quantidade_frag, quantidade_perg, quantidade_cristal = contar_tipos(lista_coletaveis)

    if perdeu == False and ganhou == False:
        x, y = movimentacao(x, y, paredes.paredes_bloqueando())
        if y <= 0:
            y = 0

        lava.atualizar(total_coletados)

    
    for item in lista_coletaveis:
        item.desenhar(tela)

    lava.desenhar(tela)
    paredes.desenhar(tela)
    porta.desenhar(tela)
    retangulo_jogador = pygame.draw.rect(tela, (255, 255, 255), (x, y, tamanho_jogador, tamanho_jogador))

    for i in lista_coletaveis[:]:
        lista_coletaveis, retangulo_jogador, pontos_frag, pontos_perg, pontos_cristal, imortal, intangivel, forma_astral, tem_cajado = coletaveis.colisao_coletaveis(
            i, lista_coletaveis, retangulo_jogador, pontos_frag, pontos_perg, pontos_cristal, imortal, intangivel, forma_astral, tem_cajado)

    total_coletados = pontos_frag + pontos_perg + pontos_cristal

    if perdeu == False and ganhou == False:
        if lava.tocou(retangulo_jogador):
            perdeu = True

        # len(lista_coletaveis) = quantos ainda faltam no mapa
        if porta.chegou(retangulo_jogador, len(lista_coletaveis)):
            ganhou = True

    # Textos na tela (na barra superior)
    if not tem_cajado:
        texto = fonte.render("Pegue o Cajado!", True, (255, 215, 0))
    elif paredes.eclipse:
        texto = fonte.render("ECLIPSE (E para trocar)", True, (255, 255, 255))
    else:
        texto = fonte.render("LUAR (E para trocar)", True, (255, 255, 255))
    tela.blit(texto, (10, 6))

    texto_placar = (
        "Frag: " + str(pontos_frag) + "/" + str(quantidade_frag)
        + "  Perg: " + str(pontos_perg) + "/" + str(quantidade_perg)
        + "  Cris: " + str(pontos_cristal) + "/" + str(quantidade_cristal)
    )
    texto = fonte.render(texto_placar, True, (255, 255, 255))
    tela.blit(texto, (365, 6))

    if perdeu:
        texto = fonte_aviso.render("A lava pegou você! Aperte R", True, (255, 255, 255))
        tela.blit(texto, (165, 300))

    if ganhou:
        texto = fonte_aviso.render("Você escapou! Aperte R", True, (255, 255, 255))
        tela.blit(texto, (190, 300))

    pygame.display.update()
