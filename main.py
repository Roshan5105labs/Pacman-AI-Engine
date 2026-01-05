import pygame
import sys
import random
import os
from collections import deque

# Device Configuration
SCREEN_WIDTH = 560
SCREEN_HEIGHT = 620
CELL_SIZE = 20
FPS = 10 

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My Pac-Man Game")
font = pygame.font.SysFont('Arial', 18)
big_font = pygame.font.SysFont('Arial', 36)

# Asset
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

#  MAP DATA
raw_board = [
    "############################",
    "#............##............#",
    "#.####.#####.##.#####.####.#",
    "#o####.#####.##.#####.####o#",
    "#.####.#####.##.#####.####.#",
    "#..........................#",
    "#.####.##.########.##.####.#",
    "#.####.##.########.##.####.#",
    "#......##....##....##......#",
    "######.##### ## #####.######",
    "######.##### ## #####.######",
    "######.##          ##.######",
    "######.## ###--### ##.######",
    "######.## #      # ##.######",
    "       ## #      # ##       ",
    "######.## #      # ##.######",
    "######.## ######## ##.######",
    "######.##          ##.######",
    "######.## ######## ##.######",
    "######.## ######## ##.######",
    "#............##............#",
    "#.####.#####.##.#####.####.#",
    "#.####.#####.##.#####.####.#",
    "#o..##................##..o#",
    "###.##.##.########.##.##.###",
    "###.##.##.########.##.##.###",
    "#......##....##....##......#",
    "#.##########.##.##########.#",
    "#.##########.##.##########.#",
    "#..........................#",
    "############################"
]


level_matrix = []


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.direction = 'RIGHT'
        self.score = 0
        self.image = pacman_img

    def move(self):
        dx, dy = 0, 0
        if self.direction == 'LEFT': dx = -1
        elif self.direction == 'RIGHT': dx = 1
        elif self.direction == 'UP': dy = -1
        elif self.direction == 'DOWN': dy = 1

        next_x, next_y = self.x + dx, self.y + dy
        
        if 0 <= next_y < len(level_matrix) and 0 <= next_x < len(level_matrix[0]):
            if level_matrix[next_y][next_x] != '#':
                self.x = next_x
                self.y = next_y
                self.eat_pellet()

    def eat_pellet(self):
        cell = level_matrix[self.y][self.x]
        if cell == '.':
            level_matrix[self.y][self.x] = ' '
            self.score += 10
        elif cell == 'o':
            level_matrix[self.y][self.x] = ' '
            self.score += 50

    def draw(self, surface):
        surface.blit(self.image, (self.x * CELL_SIZE, self.y * CELL_SIZE))

class Ghost:
    def __init__(self, x, y, color_name, behavior="random"):
        self.x = x
        self.y = y
        self.behavior = behavior 
        self.image = ghost_images.get(color_name, ghost_images['red'])
        self.last_move = (0, 0)
        self.move_delay = 2     
        self.timer = 0
    
    def get_bfs_move(self, target_x, target_y):
        queue = deque([(self.x, self.y, [])]) 
        visited = set()
        visited.add((self.x, self.y))
        while queue:
            cx, cy, path = queue.popleft()
            if cx == target_x and cy == target_y:
                return path[0] if path else None 
            for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                nx, ny = cx + dx, cy + dy
                if 0 <= ny < len(level_matrix) and 0 <= nx < len(level_matrix[0]):
                    if level_matrix[ny][nx] != '#' and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        new_path = list(path)
                        new_path.append((dx, dy))
                        queue.append((nx, ny, new_path))
        return None

    def move(self, target_x, target_y):
        self.timer += 1
        if self.timer < self.move_delay: return 
        self.timer = 0 
        
        if self.behavior == "bfs":
            move = self.get_bfs_move(target_x, target_y)
            if move:
                self.x += move[0]; self.y += move[1]; self.last_move = move
        else:
            reverse_dir = (-self.last_move[0], -self.last_move[1])
            valid_moves = []
            for ddx, ddy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                nnx, nny = self.x + ddx, self.y + ddy
                if 0 <= nny < len(level_matrix) and 0 <= nnx < len(level_matrix[0]):
                    if level_matrix[nny][nnx] != '#': valid_moves.append((ddx, ddy))
            
            forward_moves = [m for m in valid_moves if m != reverse_dir]
            if len(forward_moves) > 0:
                if self.last_move in forward_moves and random.random() < 0.8: pass
                else: self.last_move = random.choice(forward_moves)
            elif valid_moves: self.last_move = valid_moves[0]
            
            self.x += self.last_move[0]; self.y += self.last_move[1]

    def draw(self, surface):
        surface.blit(self.image, (self.x * CELL_SIZE, self.y * CELL_SIZE))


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
    # 1. Reload Map from Original Strings 
    level_matrix = [list(row) for row in raw_board]
    # 2. Reset Player
    player = Player(13, 23)
    # 3. Reset Ghosts
    ghosts = [
        Ghost(1, 1, 'red', behavior="bfs"), 
        Ghost(26, 1, 'blue', behavior="random"),
        Ghost(1, 29, 'green', behavior="random"),
        Ghost(26, 29, 'yellow', behavior="random")
    ]


clock = pygame.time.Clock()
running = True
game_active = False

# Initialize once at start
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
        # START SCREEN
        draw_board()
        title_text = big_font.render("MY PAC-MAN GAME", True, (255, 255, 0))
        start_text = font.render("Press SPACE to Start", True, WHITE)
        screen.blit(title_text, (SCREEN_WIDTH // 2 - title_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        screen.blit(start_text, (SCREEN_WIDTH // 2 - start_text.get_width() // 2, SCREEN_HEIGHT // 2 + 10))
    else:
        # GAMEPLAY
        player.move()
        
        # Check Win
        if check_win():
            draw_board(); player.draw(screen)
            win_text = big_font.render("WINNER!", True, GREEN)
            score_text = font.render(f"Final Score: {player.score}", True, WHITE)
            screen.blit(win_text, (SCREEN_WIDTH//2 - win_text.get_width()//2, SCREEN_HEIGHT//2 - 20))
            screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, SCREEN_HEIGHT//2 + 20))
            pygame.display.flip()
            pygame.time.wait(4000) 
            game_active = False 
        
        # Move Ghosts
        for g in ghosts:
            g.move(player.x, player.y)
            if g.x == player.x and g.y == player.y:
                # GAME OVER
                draw_board(); player.draw(screen); 
                for ghost in ghosts: ghost.draw(screen)
                
                over_text = big_font.render("GAME OVER", True, RED)
                score_text = font.render(f"Final Score: {player.score}", True, WHITE)
                screen.blit(over_text, (SCREEN_WIDTH//2 - over_text.get_width()//2, SCREEN_HEIGHT//2 - 20))
                screen.blit(score_text, (SCREEN_WIDTH//2 - score_text.get_width()//2, SCREEN_HEIGHT//2 + 20))
                
                pygame.display.flip()
                pygame.time.wait(3000)
                game_active = False 

        # Draw Frame
        draw_board()
        player.draw(screen)
        for g in ghosts: g.draw(screen)
        
        # Score
        score_t = font.render(f"Score: {player.score}", True, WHITE)
        screen.blit(score_t, (10, SCREEN_HEIGHT - 30))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()