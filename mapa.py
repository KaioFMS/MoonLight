# 0 = caminho
# 1 = parede
MAPA = [
    [1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1],
    [1,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,0,0,0,0,1,1,1,1,1,0,0,0,1,1,1,1,0,0,1],
    [1,0,0,1,1,1,0,0,0,1,0,0,0,0,0,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,1,0,0,1],
    [1,0,0,1,1,1,1,0,0,1,0,0,0,1,0,0,0,0,0,1],
    [1,0,0,1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,1],
    [1,0,0,1,0,0,0,0,0,1,0,0,0,1,1,1,1,0,0,1],
    [1,0,0,1,0,0,1,1,1,1,0,0,0,0,0,0,1,0,0,1],
    [1,0,0,1,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,1],
    [1,1,1,1,1,1,0,0,1,0,0,0,0,0,0,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,1],
    [1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,1],
    [1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1],
    [1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1],
]

# guardar as paredes em uma lista
def obter_paredes(mapa, tamanho_tile):
    paredes = []
    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):
            codigo_mapa = mapa[linha][coluna]
            x_parede = coluna * tamanho_tile
            y_parede = linha * tamanho_tile
            if codigo_mapa == 0:
                continue
            elif codigo_mapa == 1:
                paredes.append(
                    pygame.Rect(x_parede, y_parede, tamanho_tile, tamanho_tile)
                )
    return paredes

# printar o mapa na tela
def desenhar_mapa(tela, mapa, tamanho_tile):
    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):
            codigo_mapa = mapa[linha][coluna]
            x_parede = coluna * tamanho_tile
            y_parede = linha * tamanho_tile
            if codigo_mapa == 0:
                continue
            elif codigo_mapa == 1:
                pygame.draw.rect(
                    tela, (0, 0, 100), (x_parede, y_parede, tamanho_tile, tamanho_tile)
                )

# função que impede o jogador de atravessar a parede
def colisao_paredes(jogador, dx, dy):
    for parede in paredes:
        if jogador.colliderect(parede):
            if dx > 0:
                jogador.right = parede.left
            elif dx < 0:
                jogador.left = parede.right
    for parede in paredes:
        if jogador.colliderect(parede):
            if dy > 0:
                jogador.bottom = parede.top
            elif dy < 0:
                jogador.top = parede.bottom
