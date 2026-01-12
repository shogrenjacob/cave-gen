import sys, pygame, math, random

FPS_LIMIT = 60
SCREEN_SIZE = SCREEN_SIZE = SCREEN_WIDTH, SCREEN_HEIGHT = 800, 800
SCREEN = pygame.display.set_mode(SCREEN_SIZE)

VIOLET = (116,0,184)
DARK_INDIGO = (105, 48, 195)
INDIGO = (94, 96, 206)
DARK_BLUE = (78, 168, 222)
DARK_TEAL = (72, 191, 227)
TEAL = (86, 207, 225)
DARK_GREEN = (114, 239, 221)
GREEN = (128, 255, 219)

COLS = 80
ROWS = 80

CELL_WIDTH = SCREEN_WIDTH / ROWS
CELL_HEIGHT = SCREEN_HEIGHT / COLS

COLORS = [GREEN, DARK_GREEN, TEAL, DARK_TEAL, DARK_BLUE, INDIGO, DARK_INDIGO, VIOLET]

board = [[0 for i in range(COLS)] for j in range(ROWS)]

random.seed(a=None, version=2)

def init_board():
    for i in range(COLS):
        for j in range(ROWS):
            active = random.randint(0, 1)
            board[i][j] = active

class Cell:
    def __init__(self, x: int, y: int, height: int, width: int, color: tuple, neighbors):
        self.height = height
        self.width = width
        self.color = color
        self.x = x
        self.y = y
        self.neighbors = 0
    
    def display(self):
        pygame.draw.rect(SCREEN, self.color, (self.x, self.y, self.width, self.height), 0)

def render_board():
    for i in range(COLS):
        for j in range(ROWS):
            if board[i][j] == 1:
                neighbors = check_neighbors(board, i, j)
                color = COLORS[neighbors]
                cell = Cell(i * CELL_WIDTH, j * CELL_HEIGHT, CELL_HEIGHT, CELL_WIDTH, color, neighbors)
                cell.display()

def check_neighbors(board: list, i: int, j: int):
    n = 0
    results = []

    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = i + dr, j + dc

            if 0 <= nr < ROWS and 0 <= nc < COLS:
                results.append(board[nr][nc])
    
    #print(results)
    for q in range(len(results)):
        if results[q] == 1:
            n += 1
    
    return n - 1

def set_neighbors(board: list, i: int, j: int, val: int):
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = i + dr, j + dc

            if 0 <= nr < ROWS and 0 <= nc < COLS:
                board[nr][nc] = val

def caveify():
    for c in range(COLS):
        for r in range(ROWS):
            if check_neighbors(board, r, c) < 2:
                board[c][r] = 0

def fill_holes():
    for c in range(COLS):
        for r in range(ROWS):
            if board[c][r] == 1 and check_neighbors(board, r, c) > 4:
                set_neighbors(board, r, c, 1)

def create_chambers():
    for c in range(COLS):
        for r in range(ROWS):
            if board[c][r] == 0 and check_neighbors(board, r, c) < 2:
                set_neighbors(board, r, c, 0)

#def make_tunnels()


pygame.display.set_caption("Cave Generation")

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                SCREEN.fill((0,0,0))
                init_board()
                render_board()
            if event.key == pygame.K_c:
                SCREEN.fill((0,0,0))
                caveify()
                render_board()
            if event.key == pygame.K_f:
                SCREEN.fill((0,0,0))
                fill_holes()
                render_board()
            if event.key == pygame.K_v:
                SCREEN.fill((0,0,0))
                create_chambers()
                render_board()
    
    X_OFFSET = 100
    Y_OFFSET = 100

    #SCREEN.fill((0,0,0))
    pygame.display.flip()

pygame.quit()