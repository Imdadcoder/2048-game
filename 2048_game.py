import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Constants
GRID_SIZE = 4
CELL_SIZE = 100
CELL_PADDING = 10
WINDOW_SIZE = GRID_SIZE * CELL_SIZE + (GRID_SIZE + 1) * CELL_PADDING
FONT_SIZE = 36
TITLE_FONT_SIZE = 48

# Colors
BACKGROUND_COLOR = (187, 173, 160)
EMPTY_CELL_COLOR = (205, 193, 180)
TEXT_COLOR = (119, 110, 101)
WHITE = (255, 255, 255)

# Tile colors based on value
TILE_COLORS = {
    0: EMPTY_CELL_COLOR,
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
    4096: (60, 58, 50),
    8192: (60, 58, 50),
    16384: (60, 58, 50),
    32768: (60, 58, 50),
    65536: (60, 58, 50)
}

# Text colors for tiles
TEXT_COLORS = {
    0: TEXT_COLOR,
    2: TEXT_COLOR,
    4: TEXT_COLOR,
    8: WHITE,
    16: WHITE,
    32: WHITE,
    64: WHITE,
    128: WHITE,
    256: WHITE,
    512: WHITE,
    1024: WHITE,
    2048: WHITE,
    4096: WHITE,
    8192: WHITE,
    16384: WHITE,
    32768: WHITE,
    65536: WHITE
}

class Game2048:
    def __init__(self):
        self.grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.score = 0
        self.game_over = False
        self.won = False
        self.screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE + 100))
        pygame.display.set_caption("2048 Game")
        self.font = pygame.font.Font(None, FONT_SIZE)
        self.title_font = pygame.font.Font(None, TITLE_FONT_SIZE)
        self.initialize_grid()
    
    def initialize_grid(self):
        """Initialize the grid with two random tiles"""
        self.grid = [[0 for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]
        self.add_new_tile()
        self.add_new_tile()
        self.score = 0
        self.game_over = False
        self.won = False
    
    def add_new_tile(self):
        """Add a new tile (2 or 4) to a random empty cell"""
        empty_cells = []
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.grid[i][j] == 0:
                    empty_cells.append((i, j))
        
        if empty_cells:
            row, col = random.choice(empty_cells)
            # 90% chance for 2, 10% chance for 4
            self.grid[row][col] = 2 if random.random() < 0.9 else 4
    
    def slide_left(self, row):
        """Slide and merge tiles to the left"""
        # Remove zeros
        non_zero = [x for x in row if x != 0]
        
        # Merge adjacent identical tiles
        merged = []
        i = 0
        while i < len(non_zero):
            if i < len(non_zero) - 1 and non_zero[i] == non_zero[i + 1]:
                merged.append(non_zero[i] * 2)
                self.score += non_zero[i] * 2
                i += 2
            else:
                merged.append(non_zero[i])
                i += 1
        
        # Pad with zeros
        while len(merged) < GRID_SIZE:
            merged.append(0)
        
        return merged
    
    def slide_right(self, row):
        """Slide and merge tiles to the right"""
        return self.slide_left(row[::-1])[::-1]
    
    def slide_up(self, col):
        """Slide and merge tiles upward"""
        return self.slide_left(col)
    
    def slide_down(self, col):
        """Slide and merge tiles downward"""
        return self.slide_left(col[::-1])[::-1]
    
    def move_left(self):
        """Move all tiles left"""
        moved = False
        for i in range(GRID_SIZE):
            old_row = self.grid[i][:]
            self.grid[i] = self.slide_left(self.grid[i])
            if self.grid[i] != old_row:
                moved = True
        return moved
    
    def move_right(self):
        """Move all tiles right"""
        moved = False
        for i in range(GRID_SIZE):
            old_row = self.grid[i][:]
            self.grid[i] = self.slide_right(self.grid[i])
            if self.grid[i] != old_row:
                moved = True
        return moved
    
    def move_up(self):
        """Move all tiles up"""
        moved = False
        for j in range(GRID_SIZE):
            old_col = [self.grid[i][j] for i in range(GRID_SIZE)]
            new_col = self.slide_up(old_col)
            if new_col != old_col:
                moved = True
                for i in range(GRID_SIZE):
                    self.grid[i][j] = new_col[i]
        return moved
    
    def move_down(self):
        """Move all tiles down"""
        moved = False
        for j in range(GRID_SIZE):
            old_col = [self.grid[i][j] for i in range(GRID_SIZE)]
            new_col = self.slide_down(old_col)
            if new_col != old_col:
                moved = True
                for i in range(GRID_SIZE):
                    self.grid[i][j] = new_col[i]
        return moved
    
    def check_game_over(self):
        """Check if the game is over"""
        # Check for empty cells
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.grid[i][j] == 0:
                    return False
        
        # Check for possible merges
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                current = self.grid[i][j]
                # Check right neighbor
                if j < GRID_SIZE - 1 and self.grid[i][j + 1] == current:
                    return False
                # Check bottom neighbor
                if i < GRID_SIZE - 1 and self.grid[i + 1][j] == current:
                    return False
        
        return True
    
    def check_win(self):
        """Check if the player has won (reached 2048)"""
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.grid[i][j] == 2048:
                    return True
        return False
    
    def draw_grid(self):
        """Draw the game grid and tiles"""
        self.screen.fill(BACKGROUND_COLOR)
        
        # Draw title
        title_text = self.title_font.render("2048", True, TEXT_COLOR)
        title_rect = title_text.get_rect(center=(WINDOW_SIZE // 2, 30))
        self.screen.blit(title_text, title_rect)
        
        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, TEXT_COLOR)
        score_rect = score_text.get_rect(center=(WINDOW_SIZE // 2, 60))
        self.screen.blit(score_text, score_rect)
        
        # Draw grid
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                x = j * (CELL_SIZE + CELL_PADDING) + CELL_PADDING
                y = i * (CELL_SIZE + CELL_PADDING) + CELL_PADDING + 80
                
                # Draw cell background
                cell_rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, TILE_COLORS[self.grid[i][j]], cell_rect)
                
                # Draw tile number
                if self.grid[i][j] != 0:
                    text = self.font.render(str(self.grid[i][j]), True, TEXT_COLORS[self.grid[i][j]])
                    text_rect = text.get_rect(center=cell_rect.center)
                    self.screen.blit(text, text_rect)
        
        # Draw game over or win message
        if self.game_over:
            if self.won:
                message = "You Win! Press R to restart"
                color = (0, 255, 0)
            else:
                message = "Game Over! Press R to restart"
                color = (255, 0, 0)
            
            game_over_text = self.font.render(message, True, color)
            game_over_rect = game_over_text.get_rect(center=(WINDOW_SIZE // 2, WINDOW_SIZE + 50))
            self.screen.blit(game_over_text, game_over_rect)
        
        pygame.display.flip()
    
    def handle_input(self, event):
        """Handle keyboard input"""
        if event.type == pygame.KEYDOWN:
            if self.game_over:
                if event.key == pygame.K_r:
                    self.initialize_grid()
                return
            
            moved = False
            
            if event.key == pygame.K_LEFT:
                moved = self.move_left()
            elif event.key == pygame.K_RIGHT:
                moved = self.move_right()
            elif event.key == pygame.K_UP:
                moved = self.move_up()
            elif event.key == pygame.K_DOWN:
                moved = self.move_down()
            elif event.key == pygame.K_r:
                self.initialize_grid()
                return
            
            if moved:
                self.add_new_tile()
                
                # Check for win
                if not self.won and self.check_win():
                    self.won = True
                
                # Check for game over
                if self.check_game_over():
                    self.game_over = True
    
    def run(self):
        """Main game loop"""
        clock = pygame.time.Clock()
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                else:
                    self.handle_input(event)
            
            self.draw_grid()
            clock.tick(60)
        
        pygame.quit()
        sys.exit()

def main():
    """Main function to start the game"""
    game = Game2048()
    game.run()

if __name__ == "__main__":
    main()
