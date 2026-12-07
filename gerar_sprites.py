"""
gerar_sprites.py — Script auxiliar para criar os 9 arquivos PNG (32x32) do Alvor.

Rode este arquivo UMA VEZ na mesma pasta do player.py, no terminal:
    python gerar_sprites.py

Ele desenha o Alvor em 16x16 usando listas e dicionários de cores, amplia para
32x32 sem borrar os pixels e salva os arquivos PNG com fundo transparente.
"""

import pygame

# Paleta de cores normal (R, G, B, Alpha)
PALETA_NORMAL = {
    "K": (38, 23, 18, 255),     # Contorno escuro
    "E": (38, 23, 18, 255),     # Olhos
    "Y": (244, 210, 126, 255),  # Chapéu (brilho)
    "T": (214, 158, 72, 255),   # Chapéu (palha)
    "t": (146, 90, 38, 255),    # Chapéu (faixa e sombra)
    "H": (118, 66, 36, 255),    # Cabelo castanho
    "h": (78, 42, 22, 255),     # Cabelo (sombra)
    "P": (248, 206, 164, 255),  # Pele clara
    "p": (218, 158, 116, 255),  # Pele sombra
    "W": (244, 236, 218, 255),  # Camisa creme
    "w": (204, 192, 168, 255),  # Camisa sombra
    "M": (138, 90, 56, 255),    # Macacão marrom
    "m": (94, 58, 36, 255),     # Macacão sombra
    "b": (66, 38, 24, 255),     # Botas
    "S": (158, 100, 52, 255),   # Haste do cajado
    "s": (102, 60, 28, 255),    # Haste do cajado (sombra)
    "C": (190, 248, 255, 255),  # Orbe do cajado (brilho)
    "c": (52, 208, 255, 255),   # Orbe do cajado (ciano)
    "d": (22, 120, 188, 255),   # Orbe do cajado (azul escuro)
}

# Paleta dourada (Aura Azul — coletável pego com a vida cheia)
# Mantém o orbe azul brilhante e acende o corpo em dourado com estrelinhas
PALETA_DOURADA = {
    "K": (158, 96, 14, 255),    # Contorno dourado escuro
    "E": (255, 252, 210, 255),  # Olhos/rosto brilhando
    "Y": (255, 248, 150, 255),  # Chapéu dourado brilho
    "T": (255, 210, 55, 255),   # Chapéu dourado
    "t": (224, 148, 22, 255),   # Faixa dourada
    "H": (246, 196, 62, 255),   # Cabelo dourado
    "h": (208, 142, 24, 255),   # Cabelo dourado sombra
    "P": (255, 248, 186, 255),  # Rosto brilhante
    "p": (255, 226, 118, 255),  # Pele dourada
    "W": (255, 250, 206, 255),  # Camisa clara dourada
    "w": (246, 216, 118, 255),  # Camisa sombra
    "M": (236, 174, 42, 255),   # Macacão dourado
    "m": (194, 126, 22, 255),   # Macacão sombra
    "b": (176, 108, 18, 255),   # Botas douradas
    "S": (176, 112, 48, 255),   # Haste do cajado
    "s": (118, 70, 28, 255),    # Haste sombra
    "C": (190, 248, 255, 255),  # Orbe (brilho)
    "c": (52, 208, 255, 255),   # Orbe (ciano)
    "d": (22, 120, 188, 255),   # Orbe (azul escuro)
    "*": (255, 252, 210, 255),  # Brilho claro (só aparece na paleta dourada)
    "+": (255, 215, 65, 255),   # Brilho dourado (só aparece na paleta dourada)
}

# --- Desenhos em grade 16x16 (cada letra vira um pixel colorido; "." é transparente) ---

FRENTE_SEM_CAJADO = [
    ".....KKKKKK.....",
    "....KYYTTTTK....",
    "...KYYTTTTttK...",
    "..KttttttttttK..",
    ".KTTtTTTTTTtTTK.",
    "..KKKHHHHHHKKK..",
    "....KHHPPPHK....",
    "....KPEPPPEK....",
    "....KPPppPPK....",
    "...KWMwMMwMWK...",
    "..KWWmMMMMmWWK..",
    "..KPKmMMMMmKPK..",
    "...KKKmmmmKKK...",
    "....KMMKKMMK....",
    "....KbbKKbbK....",
    "....KKKKKKKK....",
]

COSTAS_SEM_CAJADO = [
    ".....KKKKKK.....",
    "....KYYTTTTK....",
    "...KYYTTTTttK...",
    "..KttttttttttK..",
    ".KTTtTTTTTTtTTK.",
    "..KKKHHHHHHKKK..",
    "....KHHHHHHK....",
    "....KHHhhHHK....",
    "....KhhhhhhK....",
    "...KWMMMMMMWK...",
    "..KWWmMMMMmWWK..",
    "..KPKmMMMMmKPK..",
    "...KKKmmmmKKK...",
    "....KMMKKMMK....",
    "....KbbKKbbK....",
    "....KKKKKKKK....",
]

LADO_SEM_CAJADO = [
    ".....KKKKKK.....",
    "....KYYTTTTK....",
    "...KYYTTTTttK...",
    "..KttttttttttK..",
    ".KTTtTTTTTTtTTK.",
    "..KKKHHHHHHKKK..",
    "....KHHHPPPK....",
    "....KHHPPPEK....",
    "....KhhPPPpK....",
    "....KMWWWMMK....",
    "....KMwWWMMK....",
    "....KMmPmMMK....",
    "....KKmmmmKK....",
    "...KMMK..KMMK...",
    "...KbbK..KbbK...",
    "...KKKK..KKKK...",
]

# Nas versões com cajado, "*" e "+" ficam invisíveis na paleta normal e brilham no dourado
FRENTE_COM_CAJADO = [
    "....KKKKKK..*...",
    "...KYYTTTTK.....",
    "..KYYTTTTttK....",
    ".KttttttttttK...",
    "KTTtTTTTTTtTTK..",
    ".KKKHHHHHHKK.KK.",
    "...KHHPPPHK.KCcK",
    "*..KPEPPPEK.KcdK",
    "...KPPppPPK..KK.",
    "..KWMwMMwMWK.SK.",
    ".KWWmMMMMmWWPSK.",
    ".KPKmMMMMmKKPSK.",
    "..KKKmmmmKKK.sK.",
    "...KMMKKMMK..sK.",
    "+..KbbKKbbK..sK.",
    "...KKKKKKKK..KK.",
]

COSTAS_COM_CAJADO = [
    "....KKKKKK..*...",
    "...KYYTTTTK.....",
    "..KYYTTTTttK....",
    ".KttttttttttK...",
    "KTTtTTTTTTtTTK..",
    ".KKKHHHHHHKK.KK.",
    "...KHHHHHHK.KCcK",
    "*..KHHhhHHK.KcdK",
    "...KhhhhhhK..KK.",
    "..KWMMMMMMWK.SK.",
    ".KWWmMMMMmWWPSK.",
    ".KPKmMMMMmKKPSK.",
    "..KKKmmmmKKK.sK.",
    "...KMMKKMMK..sK.",
    "+..KbbKKbbK..sK.",
    "...KKKKKKKK..KK.",
]

LADO_COM_CAJADO = [
    "....KKKKKK..*...",
    "...KYYTTTTK.....",
    "..KYYTTTTttK....",
    ".KttttttttttK...",
    "KTTtTTTTTTtTTK..",
    ".KKKHHHHHHKK.KK.",
    "...KHHHPPPK.KCcK",
    "*..KHHPPPEK.KcdK",
    "...KhhPPPpK..KK.",
    "...KMWWWMMK..SK.",
    "...KMwWWMMWWPSK.",
    "...KMMMMMMK..sK.",
    "...KKmmmmKK..sK.",
    "..KMMK..KMMK.sK.",
    "+.KbbK..KbbK.sK.",
    "..KKKK..KKKK.KK.",
]


def salvar_sprite(nome_arquivo, grade, paleta):
    """Converte a grade 16x16 em uma imagem 32x32 com fundo transparente e salva em PNG."""
    superficie_16 = pygame.Surface((16, 16), pygame.SRCALPHA)

    for y in range(len(grade)):
        linha = grade[y]
        for x in range(len(linha)):
            simbolo = linha[x]
            if simbolo in paleta:
                superficie_16.set_at((x, y), paleta[simbolo])

    # Amplia de 16x16 para 32x32 mantendo os pixels bem definidos
    superficie_32 = pygame.transform.scale(superficie_16, (32, 32))
    pygame.image.save(superficie_32, nome_arquivo)
    print("Criado:", nome_arquivo)


def main():
    """Gera os 9 arquivos PNG necessários para o player.py."""
    pygame.init()

    lista_sprites = [
        ("alvor_frente.png", FRENTE_SEM_CAJADO, PALETA_NORMAL),
        ("alvor_costas.png", COSTAS_SEM_CAJADO, PALETA_NORMAL),
        ("alvor_lado.png", LADO_SEM_CAJADO, PALETA_NORMAL),
        ("alvor_cajado_frente.png", FRENTE_COM_CAJADO, PALETA_NORMAL),
        ("alvor_cajado_costas.png", COSTAS_COM_CAJADO, PALETA_NORMAL),
        ("alvor_cajado_lado.png", LADO_COM_CAJADO, PALETA_NORMAL),
        ("alvor_dourado_frente.png", FRENTE_COM_CAJADO, PALETA_DOURADA),
        ("alvor_dourado_costas.png", COSTAS_COM_CAJADO, PALETA_DOURADA),
        ("alvor_dourado_lado.png", LADO_COM_CAJADO, PALETA_DOURADA),
    ]

    for item in lista_sprites:
        nome = item[0]
        grade = item[1]
        paleta = item[2]
        salvar_sprite(nome, grade, paleta)

    pygame.quit()
    print("\nPronto! Todos os 9 sprites 32x32 foram salvos na pasta atual.")


if __name__ == "__main__":
    main()
