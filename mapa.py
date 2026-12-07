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

#guardar as paredes em uma lista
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

#printar o mapa na tela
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
