import pygame
from pygame import *
from sys import exit
import random

import mecanicas
import coletaveis
from player import Player 

# =====================================================================
#  JOGO PRINCIPAL INTEGRADO (Tela 640x640)
#
#  Controles: W A S D / Setas mexem, E / ESPAÇO troca Luar/Eclipse, R reinicia
# =====================================================================

# [REMOVIDO] tamanho_jogador = 22 e velocidade_jogador = 4 (agora ficam dentro do player.py)

# [ALTERADO] Antes usava canto superior esquerdo (x_inicial, y_inicial);
# agora guarda o centro (x, y) da hitbox 22x22 na entrada do mapa
pos_inicial = (9 * mecanicas.tamanho_tile + 32, 18 * mecanicas.tamanho_tile + 16)


# Função original mantida: sorteia posições livres do mapa para os coletáveis
def gerar_posicoes_coletaveis(quantidade):
    caminhos = mecanicas.obter_caminhos_livres(mecanicas.MAPA, mecanicas.tamanho_tile)
    return random.sample(caminhos, quantidade)


# [REMOVIDO] A função movimentacao(x, y, paredes) foi apagada,
# porque o movimento e a colisão agora são feitos por alvor.update()


# [ADICIONADO] Separa paredes fixas das barreiras roxas/azuis ativas sem mexer no mecanicas.py
def separar_paredes(gerenciador):
    paredes_fixas = []
    barreiras_magicas = []
    for parede in gerenciador.paredes:
        if parede.ativa(gerenciador.eclipse):
            if isinstance(parede, (mecanicas.ParedeRoxa, mecanicas.ParedeAzul)):
                barreiras_magicas.append(parede.retangulo)
            else:
                paredes_fixas.append(parede.retangulo)
    return paredes_fixas, barreiras_magicas


# Função original mantida: conta quantos coletáveis de cada tipo existem no mapa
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


# [ADICIONADO] Desenha no canto inferior esquerdo os efeitos ativos e a barra de duração
def desenhar_efeitos(tela, alvor, fonte_efeito):
    efeitos = []

    if alvor.cristal_ativo:
        segundos = alvor.tempo_cristal / 60
        proporcao = alvor.tempo_cristal / coletaveis.DURACAO_CRISTAL
        efeitos.append((f"Cristal: Velocidade ({segundos:.1f}s)", (60, 120, 255), proporcao))

    if alvor.pergaminho_ativo:
        segundos = alvor.tempo_pergaminho / 60
        proporcao = alvor.tempo_pergaminho / coletaveis.DURACAO_PERGAMINHO
        efeitos.append((f"Pergaminho: Atravessa ({segundos:.1f}s)", (50, 200, 80), proporcao))

    if alvor.tem_escudo:
        efeitos.append(("Fragmento: Escudo ativo", (255, 210, 60), 1.0))

    y = mecanicas.largura - 30
    largura_caixa = 250
    altura_caixa = 24

    for texto, cor, proporcao in efeitos:
        pygame.draw.rect(tela, (20, 20, 35), (10, y, largura_caixa, altura_caixa))
        largura_barra = int(largura_caixa * proporcao)
        pygame.draw.rect(tela, cor, (10, y + altura_caixa - 4, largura_barra, 4))

        img_texto = fonte_efeito.render(texto, True, cor)
        tela.blit(img_texto, (16, y + 2))
        y -= 28


pygame.init()
pygame.mixer.init()


pygame.mixer.music.load("assets/soundtrack.mp3")
pygame.mixer.music.set_volume(0.1)   # de 0.0 a 1.0
pygame.mixer.music.play(-1)          # -1 = loop infinito

som_coletar = pygame.mixer.Sound("assets/coletou.mp3")
som_coletar.set_volume(0.7)

som_portais = pygame.mixer.Sound("assets/paredes_trocadas.mp3")
som_portais.set_volume(0.7)

tela = pygame.display.set_mode((mecanicas.comprimento, mecanicas.largura))
pygame.display.set_caption("Teste integrado — Alvor")
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont("arial", 18)
fonte_aviso = pygame.font.SysFont("arial", 28)
fonte_efeito = pygame.font.SysFont("arial", 15, bold=True)  # [ADICIONADO] Fonte das etiquetas de efeito

# Cria os objetos das mecânicas
paredes = mecanicas.GerenciadorDeParedes()
lava = mecanicas.Lava()
porta = mecanicas.Porta()

# [ADICIONADO] Cria o objeto Alvor (substitui x, y, pontos_*, imortal, intangivel, forma_astral e tem_cajado)
alvor = Player(pos_inicial, mecanicas.comprimento, mecanicas.largura)

posicoes_coletaveis = gerar_posicoes_coletaveis(12)
lista_coletaveis = coletaveis.criar_coletaveis(posicoes_coletaveis, [])  # [ALTERADO] Passa [] direto
quantidade_frag, quantidade_perg, quantidade_cristal = contar_tipos(lista_coletaveis)

perdeu = False
ganhou = False
colidiu = False
# [REMOVIDO] Todas as variáveis soltas antigas (x, y, total_coletados, pontos_frag, pontos_perg,
# pontos_cristal, imortal, intangivel, forma_astral, pos_cajado_inicial, tem_cajado)

while True:
    relogio.tick(60)
    tela.fill((10, 10, 25))

    for event in pygame.event.get():
        if event.type == QUIT:
            exit()

        if event.type == KEYDOWN:
            if (event.key == K_e or event.key == K_SPACE) and alvor.pode_trocar_modo() and not perdeu and not ganhou:
                antes = paredes.eclipse
                paredes.trocar_fase(alvor.hitbox)
                if paredes.eclipse != antes:
                    alvor.iniciar_recarga_modo()
                som_portais.play()

            # [ALTERADO] R agora chama alvor.resetar() em vez de zerar cada variável na mão
            if event.key == K_r:
                perdeu = False
                ganhou = False
                paredes.reiniciar()
                lava.reiniciar()
                alvor.resetar()
                posicoes_coletaveis = gerar_posicoes_coletaveis(12)
                lista_coletaveis = coletaveis.criar_coletaveis(posicoes_coletaveis, [])
                quantidade_frag, quantidade_perg, quantidade_cristal = contar_tipos(lista_coletaveis)
                pygame.mixer.music.play(-1)

    if not perdeu and not ganhou:
        # [ALTERADO] Substitui movimentacao(x, y, ...) pelo update() do Player
        paredes_fixas, barreiras_magicas = separar_paredes(paredes)
        alvor.update(paredes_fixas, barreiras_magicas)

        # [ALTERADO] Movido para antes do desenho e simplificado de 10 para 3 argumentos
        for item in lista_coletaveis[:]:
            lista_coletaveis, colidiu = coletaveis.colisao_coletaveis(item, lista_coletaveis, alvor, colidiu)
            if colidiu:
                som_coletar.play()
                colidiu = False

        # [ALTERADO] Soma os contadores guardados dentro do próprio alvor
        total_coletados = alvor.fragmentos + alvor.pergaminhos + alvor.cristais
        lava.atualizar(total_coletados)

        # [ALTERADO] Usa alvor.hitbox na lava e chama alvor.morrer() (hit kill)
        if lava.tocou(alvor.hitbox):
            alvor.morrer()

        # [ADICIONADO] Verifica se o Alvor morreu (seja pela lava ou por barreira roxa/azul sem escudo)
        if not alvor.vivo:
            perdeu = True

        # [ALTERADO] Usa alvor.hitbox em vez de retangulo_jogador
        if porta.chegou(alvor.hitbox, len(lista_coletaveis)):
            ganhou = True

    # Desenho do cenário e personagens
    for item in lista_coletaveis:
        if getattr(item, "image", None) is not None and getattr(item, "rect", None) is not None:
            tela.blit(item.image, item.rect)

    lava.desenhar(tela)
    paredes.desenhar(tela)
    porta.desenhar(tela)
    alvor.desenhar(tela)  # [Desenha os sprites do Alvor no lugar do quadrado branco


    if not alvor.tem_cajado:
        texto_modo = "Pegue o Cajado!"
        cor_modo = (255, 215, 0)
    elif alvor.tempo_recarga_modo > 0:
        texto_modo = "Recarregando..."
        cor_modo = (200, 200, 120)
    elif paredes.eclipse:
        texto_modo = "ECLIPSE (E para trocar)"
        cor_modo = (255, 255, 255)
    else:
        texto_modo = "LUAR (E para trocar)"
        cor_modo = (255, 255, 255)
    tela.blit(fonte.render(texto_modo, True, cor_modo), (10, 6))

    # Placar lê os contadores diretamente do objeto alvor
    texto_placar = (
        f"Frag: {alvor.fragmentos}/{quantidade_frag}  "
        f"Perg: {alvor.pergaminhos}/{quantidade_perg}  "
        f"Cris: {alvor.cristais}/{quantidade_cristal}"
    )
    tela.blit(fonte.render(texto_placar, True, (255, 255, 255)), (365, 6))

    #  Mostra na tela os efeitos ativos e quanto tempo falta
    desenhar_efeitos(tela, alvor, fonte_efeito)

    if perdeu:
        #  Mensagem ajustada porque agora o jogador morre na lava ou nas barreiras mágicas
        texto = fonte_aviso.render("Você morreu! Aperte R", True, (255, 255, 255))
        tela.blit(texto, (195, 300))
        pygame.mixer.music.stop()

    if ganhou:
        texto = fonte_aviso.render("Você escapou! Aperte R", True, (255, 255, 255))
        tela.blit(texto, (190, 300))
        pygame.mixer.music.stop()

    pygame.display.update()
