import pygame
import sys
import os
from settings import *
from maze import grid 
from properties import Player, Ghost # IMPORT ADDED

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My Pac-Man Game")
font = pygame.font.SysFont('Arial', 18)
big_font = pygame.font.SysFont('Arial', 36)

# Asset Loading (Same as before)
def load_and_scale(name):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(script_dir, name)
    try:
        img = pygame.image.load(img_path)
        return pygame.transform.scale(img, (CELL_SIZE, CELL_SIZE))
    except:
        surf = pygame.Surface((CELL_SIZE, CELL_SIZE))
        surf.fill((255, 0, 255)) 
        return surf

pacman_img = load_and_scale('pacman.png')
ghost_images = {
    'red': load_and_scale('red.png'),
    'blue': load_and_scale('blue.png'),
    'green': load_and_scale('green.png'),
    'yellow': load_and_scale('yellow.png')
}

level_matrix = []
player = None
ghosts = []

def draw_board():
    for y, row in enumerate(level_matrix):
        for x, cell in enumerate(row):
            if cell == '#':
                pygame.draw.rect(screen, BLUE, (x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE))
            elif cell == '.':
                pygame.draw.circle(screen, WHITE, (x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2), 3)
            elif cell == 'o':
                pygame.draw.circle(screen, WHITE, (x * CELL_SIZE + CELL_SIZE // 2, y * CELL_SIZE + CELL_SIZE // 2), 7)

def check_win():
    for row in level_matrix:
        if '.' in row or 'o' in row:
            return False 
    return True 

def reset_game():
    global player, ghosts, level_matrix
    level_matrix = [list(row) for row in grid]
    
    # PASS IMAGE HERE
    player = Player(13, 23, pacman_img)
    
    # PASS SPECIFIC IMAGES HERE
    ghosts = [
        Ghost(1, 1, ghost_images['red'], behavior="bfs"), 
        Ghost(26, 1, ghost_images['blue'], behavior="random"),
        Ghost(1, 29, ghost_images['green'], behavior="random"),
        Ghost(26, 29, ghost_images['yellow'], behavior="random")
    ]

clock = pygame.time.Clock()
running = True
game_active = False

reset_game()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_active:
                game_active = True
                reset_game() 
            if game_active:
                if event.key == pygame.K_LEFT: player.direction = 'LEFT'
                elif event.key == pygame.K_RIGHT: player.direction = 'RIGHT'
                elif event.key == pygame.K_UP: player.direction = 'UP'
                elif event.key == pygame.K_DOWN: player.direction = 'DOWN'

    screen.fill(BLACK)

    if not game_active:
        draw_board()
        title_text = big_font.render("MY PAC-MAN GAME", True, (255, 255, 0))
        start_text = font.render("Press SPACE to Start", True, WHITE)
        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        screen.blit(start_text, (SCREEN_WIDTH // 2 - start_text.get_width() // 2, SCREEN_HEIGHT // 2 + 10))
    else:
        # PASS level_matrix TO MOVE
        player.move(level_matrix)
        
        if check_win():
            draw_board(); player.draw(screen)
            win_text = big_font.render("WINNER!", True, GREEN)
            score_text = font.render(f"Final Score: {player.score}", True, WHITE)
            screen.blit(win_text, (SCREEN_WIDTH//2 - win_text.get_width()//2, SCREEN_HEIGHT//2 - 20))
            screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, SCREEN_HEIGHT//2 + 20))
            pygame.display.flip()
            pygame.time.wait(4000) 
            game_active = False 
        
        for g in ghosts:
            # PASS level_matrix HERE TOO
            g.move(player.x, player.y, level_matrix)
            if g.x == player.x and g.y == player.y:
                draw_board(); player.draw(screen); 
                for ghost in ghosts: ghost.draw(screen)
                
                over_text = big_font.render("GAME OVER", True, RED)
                score_text = font.render(f"Final Score: {player.score}", True, WHITE)
                screen.blit(over_text, (SCREEN_WIDTH//2 - over_text.get_width()//2, SCREEN_HEIGHT//2 - 20))
                screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, SCREEN_HEIGHT//2 + 20))
                
                pygame.display.flip()
                pygame.time.wait(3000)
                game_active = False 

        draw_board()
        player.draw(screen)
        for g in ghosts: g.draw(screen)
        
        score_t = font.render(f"Score: {player.score}", True, WHITE)
        screen.blit(score_t, (10, SCREEN_HEIGHT - 30))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()