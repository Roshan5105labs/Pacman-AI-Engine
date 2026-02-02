from settings import CELL_SIZE
import random
from collections import deque

class Player:
    def __init__(self, x, y, pacman_img):
        self.x = x
        self.y = y
        self.direction = 'RIGHT'
        self.score = 0
        self.image = pacman_img

    def move(self, level_matrix):
        dx, dy = 0, 0
        if self.direction == 'LEFT': dx = -1
        elif self.direction == 'RIGHT': dx = 1
        elif self.direction == 'UP': dy = -1
        elif self.direction == 'DOWN': dy = 1

        # Use 'next_x' and 'next_y' here clearly
        next_x, next_y = self.x + dx, self.y + dy
        
        # Check boundaries
        if 0 <= next_y < len(level_matrix) and 0 <= next_x < len(level_matrix[0]):
            # Check for walls
            if level_matrix[next_y][next_x] != '#':
                self.x = next_x
                self.y = next_y
                self.eat_pellet(level_matrix)

    def eat_pellet(self, level_matrix):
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
    def __init__(self, x, y, ghost_images, behavior="random"):
        self.x = x
        self.y = y
        self.behavior = behavior 
        self.image = ghost_images
        self.last_move = (0, 0)
        self.move_delay = 2     
        self.timer = 0
    
    def get_bfs_move(self, target_x, target_y, level_matrix):
        queue = deque([(self.x, self.y, [])]) 
        visited = set()
        visited.add((self.x, self.y))
        
        rows = len(level_matrix)
        cols = len(level_matrix[0])

        while queue:
            cx, cy, path = queue.popleft()
            if cx == target_x and cy == target_y:
                return path[0] if path else None 
            
            for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                nx, ny = cx + dx, cy + dy # Defined here
                
                # Check boundaries using 'nx' and 'ny'
                if 0 <= ny < rows and 0 <= nx < cols:
                    if level_matrix[ny][nx] != '#' and (nx, ny) not in visited:
                        visited.add((nx, ny))
                        new_path = list(path)
                        new_path.append((dx, dy))
                        queue.append((nx, ny, new_path)) # Used here
        return None

    def move(self, target_x, target_y, level_matrix):
        self.timer += 1
        if self.timer < self.move_delay: return 
        self.timer = 0 
        
        if self.behavior == "bfs":
            move = self.get_bfs_move(target_x, target_y, level_matrix)
            if move:
                self.x += move[0]
                self.y += move[1]
                self.last_move = move
        else:
            # Random Movement Logic
            reverse_dir = (-self.last_move[0], -self.last_move[1])
            valid_moves = []
            
            # Using 'nnx' and 'nny' here to avoid confusion with BFS variables
            for ddx, ddy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                nnx, nny = self.x + ddx, self.y + ddy
                if 0 <= nny < len(level_matrix) and 0 <= nnx < len(level_matrix[0]):
                    if level_matrix[nny][nnx] != '#': 
                        valid_moves.append((ddx, ddy))
            
            forward_moves = [m for m in valid_moves if m != reverse_dir]
            
            if len(forward_moves) > 0:
                if self.last_move in forward_moves and random.random() < 0.8: 
                    pass
                else: 
                    self.last_move = random.choice(forward_moves)
            elif valid_moves: 
                self.last_move = valid_moves[0]
            
            self.x += self.last_move[0]
            self.y += self.last_move[1]

    def draw(self, surface):
        surface.blit(self.image, (self.x * CELL_SIZE, self.y * CELL_SIZE))
