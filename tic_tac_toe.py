import pygame
import sys

pygame.init()

# Screen
WIDTH, HEIGHT = 300, 350
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

# Colors
WHITE = (255,255,255)
BLACK = (0,0,0)
GREEN = (0,200,0)

# Board
board = [["" for _ in range(3)] for _ in range(3)]
current_player = "X"
winner = None

font = pygame.font.SysFont(None, 40)

# Draw grid
def draw_grid():
    screen.fill(WHITE)
    for i in range(1,3):
        pygame.draw.line(screen, BLACK, (0, i*100), (300, i*100), 3)
        pygame.draw.line(screen, BLACK, (i*100, 0), (i*100, 300), 3)

# Draw X and O
def draw_marks():
    mark_font = pygame.font.SysFont(None, 80)
    for row in range(3):
        for col in range(3):
            mark = board[row][col]
            if mark != "":
                text = mark_font.render(mark, True, BLACK)
                screen.blit(text, (col*100+30, row*100+10))

# Check winner
def check_winner():
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != "":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != "":
            return board[0][i]
    
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    
    return None

# Check draw
def check_draw():
    for row in board:
        if "" in row:
            return False
    return True

# Reset game
def reset_game():
    global board, current_player, winner
    board = [["" for _ in range(3)] for _ in range(3)]
    current_player = "X"
    winner = None

# Draw status text
def draw_status():
    if winner:
        text = font.render(f"{winner} Wins! Press R", True, GREEN)
    elif check_draw():
        text = font.render("Draw! Press R", True, GREEN)
    else:
        text = font.render(f"Turn: {current_player}", True, BLACK)
    
    screen.blit(text, (10, 310))

# Game loop
running = True

while running:
    draw_grid()
    draw_marks()
    draw_status()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Mouse click
        if event.type == pygame.MOUSEBUTTONDOWN and winner is None:
            x, y = pygame.mouse.get_pos()
            
            if y < 300:  # Only inside grid
                row = y // 100
                col = x // 100

                if board[row][col] == "":
                    board[row][col] = current_player
                    winner = check_winner()
                    current_player = "O" if current_player == "X" else "X"

        # Restart game
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

    pygame.display.update()

pygame.quit()
sys.exit()