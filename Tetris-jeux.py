import pygame
import random

# Initialisation
pygame.init()

# Dimensions
LARGEUR = 300
HAUTEUR = 600
TAILLE_BLOC = 30

COLS = LARGEUR // TAILLE_BLOC
ROWS = HAUTEUR // TAILLE_BLOC

# Couleurs
NOIR = (0, 0, 0)
GRIS = (50, 50, 50)
COULEURS = [
    (0, 255, 255),
    (0, 0, 255),
    (255, 165, 0),
    (255, 255, 0),
    (0, 255, 0),
    (160, 32, 240),
    (255, 0, 0)
]

# Formes (Tetris)
FORMES = [
    [[1, 1, 1, 1]],  # I
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]],  # L
    [[1, 1], [1, 1]],  # O
    [[0, 1, 1], [1, 1, 0]],  # S
    [[0, 1, 0], [1, 1, 1]],  # T
    [[1, 1, 0], [0, 1, 1]]   # Z
]

# Fenêtre
screen = pygame.display.set_mode((LARGEUR, HAUTEUR))
pygame.display.set_caption("Tetris Python")

clock = pygame.time.Clock()

# Grille
grille = [[0 for _ in range(COLS)] for _ in range(ROWS)]


class Piece:
    def __init__(self):
        self.forme = random.choice(FORMES)
        self.couleur = random.choice(COULEURS)
        self.x = COLS // 2 - len(self.forme[0]) // 2
        self.y = 0


def dessiner_grille():
    for y in range(ROWS):
        for x in range(COLS):
            if grille[y][x]:
                pygame.draw.rect(screen, grille[y][x],
                                 (x * TAILLE_BLOC, y * TAILLE_BLOC, TAILLE_BLOC, TAILLE_BLOC))
            pygame.draw.rect(screen, GRIS,
                             (x * TAILLE_BLOC, y * TAILLE_BLOC, TAILLE_BLOC, TAILLE_BLOC), 1)


def dessiner_piece(piece):
    for i, ligne in enumerate(piece.forme):
        for j, val in enumerate(ligne):
            if val:
                pygame.draw.rect(screen, piece.couleur,
                                 ((piece.x + j) * TAILLE_BLOC,
                                  (piece.y + i) * TAILLE_BLOC,
                                  TAILLE_BLOC, TAILLE_BLOC))


def collision(piece, dx=0, dy=0):
    for i, ligne in enumerate(piece.forme):
        for j, val in enumerate(ligne):
            if val:
                x = piece.x + j + dx
                y = piece.y + i + dy

                if x < 0 or x >= COLS or y >= ROWS:
                    return True
                if y >= 0 and grille[y][x]:
                    return True
    return False


def fusion(piece):
    for i, ligne in enumerate(piece.forme):
        for j, val in enumerate(ligne):
            if val:
                grille[piece.y + i][piece.x + j] = piece.couleur


def supprimer_lignes():
    global grille
    nouvelle_grille = [ligne for ligne in grille if any(v == 0 for v in ligne)]
    lignes_supprimees = ROWS - len(nouvelle_grille)
    for _ in range(lignes_supprimees):
        nouvelle_grille.insert(0, [0] * COLS)
    grille = nouvelle_grille


def rotation(piece):
    piece.forme = list(zip(*piece.forme[::-1]))


# Jeu
piece = Piece()
timer = 0
vitesse = 500

running = True
while running:
    dt = clock.tick(60)
    timer += dt

    screen.fill(NOIR)

    # Gestion événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                if not collision(piece, dx=-1):
                    piece.x -= 1
            if event.key == pygame.K_RIGHT:
                if not collision(piece, dx=1):
                    piece.x += 1
            if event.key == pygame.K_DOWN:
                if not collision(piece, dy=1):
                    piece.y += 1
            if event.key == pygame.K_UP:
                rotation(piece)

    # Descente automatique
    if timer > vitesse:
        if not collision(piece, dy=1):
            piece.y += 1
        else:
            fusion(piece)
            supprimer_lignes()
            piece = Piece()
        timer = 0

    dessiner_grille()
    dessiner_piece(piece)

    pygame.display.flip()

pygame.quit()