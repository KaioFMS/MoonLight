import pygame
# [REMOVIDO] from pygame import * (não era usado neste arquivo)
from random import choice

CORES = {
    'fragmento': (220, 50, 50),
    'pergaminho': (50, 200, 80),
    'cristal': (60, 120, 255),
    'cajado': (200, 180, 50)
}

# [ADICIONADO] Duração dos efeitos temporizados em frames (60 FPS -> 180 frames = 3 segundos)
DURACAO_CRISTAL = 180
DURACAO_PERGAMINHO = 180

pos_cajado = (312, 552)


class Coletavel(pygame.sprite.Sprite):
    # Classe base original mantida
    def __init__(self, name, size, tipo):
        pygame.sprite.Sprite.__init__(self)
        self.name = name
        self.size = size
        self.tipo = tipo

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

    # [ADICIONADO] Método padrão que cada subclasse sobrescreve com seu próprio efeito
    def aplicar_efeito(self, jogador):
        pass


class Fragmento(Coletavel):
    # [REMOVIDO] def invencivel(self): (apenas retornava imortal = True)
    # [ADICIONADO] Ativa o escudo dourado do Alvor contra paredes roxas e azuis
    def aplicar_efeito(self, jogador):
        jogador.coletar_fragmento()


class Pergaminho(Coletavel):
    # [REMOVIDO] def atravesar_parede(self): (apenas retornava intangivel = True)
    # [ADICIONADO] Ativa o timer de 3s para atravessar paredes roxas e azuis
    def aplicar_efeito(self, jogador):
        jogador.coletar_pergaminho(DURACAO_PERGAMINHO)


class Cristal(Coletavel):
    # [REMOVIDO] def e_veloz(self): (apenas retornava forma_astral = True)
    # [ADICIONADO] Ativa o timer de 3s de velocidade aumentada no Alvor
    def aplicar_efeito(self, jogador):
        jogador.coletar_cristal(DURACAO_CRISTAL)


class Cajado(Coletavel):
    # [REMOVIDO] def liberar_poder(self): (apenas retornava True)
    # [ADICIONADO] Libera a troca Luar/Eclipse e troca o sprite para o Alvor com cajado
    def aplicar_efeito(self, jogador):
        jogador.coletar_cajado()


# Função original mantida sem alterações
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


# [ALTERADO] Antes recebia 10 argumentos e devolvia 9 variáveis soltas;
# agora recebe apenas (item, lista_itens, jogador) e devolve lista_itens
def colisao_coletaveis(item, lista_itens, jogador):
    # [ALTERADO] Antes usava jogador.inflate(10, 10) direto num Rect;
    # agora usa jogador.hitbox.inflate(10, 10) do objeto Player
    jogador_colisao = jogador.hitbox.inflate(10, 10)

    if jogador_colisao.colliderect(item.rect):
        # [ALTERADO] Substitui todo o bloco if/elif (que somava pontos_* e desligava os outros efeitos)
        # por uma única chamada polimórfica que já atualiza contadores, timers e sprites no Player
        item.aplicar_efeito(jogador)
        lista_itens.remove(item)

    return lista_itens
