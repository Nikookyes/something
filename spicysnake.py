import pygame
import random
import sys

# Nastavení
WIDTH, HEIGHT = 1400, 800,
CELL_SIZE = 5,
FPS = 10

# Barvy
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Směry
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        # Inicializace hada: začíná uprostřed, směr doprava, není připraven k růstu
        self.body = [(WIDTH // 2, HEIGHT // 2)]
        self.direction = RIGHT
        self.grow = False

    def move(self):
        # Posune hada o jeden krok ve směru, případně prodlouží tělo
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = (head_x + dx * CELL_SIZE, head_y + dy * CELL_SIZE)
        self.body.insert(0, new_head)
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def change_direction(self, dir):
        # Změní směr pohybu hada, pokud to není otočení o 180°
        # Zabránit otočení o 180°
        if (dir[0] * -1, dir[1] * -1) != self.direction:
            self.direction = dir

    def collides(self):
        # Zjistí, zda had narazil do stěny nebo do sebe
        head = self.body[0]
        # Kolize se stěnou
        if not (0 <= head[0] < WIDTH and 0 <= head[1] < HEIGHT):
            return True
        # Kolize se sebou
        if head in self.body[1:]:
            return True
        return False

class Bombs:
    def __init__(self, snake_body, food_pos):
        # Vygeneruje bomby na 5 % políček, mimo hada a jídlo
        self.positions = self.generate_bombs(snake_body, food_pos)

    def generate_bombs(self, snake_body, food_pos):
        cols = WIDTH // CELL_SIZE
        rows = HEIGHT // CELL_SIZE
        total_tiles = cols * rows
        bomb_count = max(1, int(total_tiles * 0.05))
        all_positions = [(x * CELL_SIZE, y * CELL_SIZE) for x in range(cols) for y in range(rows)]
        forbidden = set(snake_body + [food_pos])
        available = [pos for pos in all_positions if pos not in forbidden]
        return random.sample(available, bomb_count)

    def draw(self, screen):
        for pos in self.positions:
            pygame.draw.rect(screen, (128, 0, 128), (*pos, CELL_SIZE, CELL_SIZE))

    def is_bomb(self, pos):
        return pos in self.positions

class Food:
    def __init__(self):
        # Vytvoří nové jídlo na náhodné pozici
        self.position = self.random_position()

    def random_position(self):
        # Vrátí náhodnou pozici v herním poli
        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)
        return (x, y)

    def respawn(self, snake_body):
        # Najde novou pozici pro jídlo, která není na těle hada
        while True:
            pos = self.random_position()
            if pos not in snake_body:
                self.position = pos
                break

def draw(screen, snake, food, bombs, score):
    """
    Vykreslí herní pole, hada, jídlo, bomby a skóre.
    """
    screen.fill(BLACK)
    bombs.draw(screen)
    for segment in snake.body:
        pygame.draw.rect(screen, GREEN, (*segment, CELL_SIZE, CELL_SIZE))
    pygame.draw.rect(screen, RED, (*food.position, CELL_SIZE, CELL_SIZE))
    font = pygame.font.SysFont(None, 36)
    text = font.render(f'Score: {score}', True, WHITE)
    screen.blit(text, (10, 10))
    pygame.display.flip()


def main(human=True):
    """
    Spustí hlavní smyčku hry. Pokud human=True, ovládá hráč.
    Po skončení zobrazí leaderboard a tlačítko pro restart.
    """
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Snake')
    clock = pygame.time.Clock()
    leaderboard = load_leaderboard()
    running = True
    while running:
        snake = Snake()
        food = Food()
        bombs = Bombs(snake.body, food.position)
        score = 0
        game_over = False
        while not game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if human and event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_UP, pygame.K_w]:
                        snake.change_direction(UP)
                    elif event.key in [pygame.K_DOWN, pygame.K_s]:
                        snake.change_direction(DOWN)
                    elif event.key in [pygame.K_LEFT, pygame.K_a]:
                        snake.change_direction(LEFT)
                    elif event.key in [pygame.K_RIGHT, pygame.K_d]:
                        snake.change_direction(RIGHT)
            snake.move()
            if snake.collides() or bombs.is_bomb(snake.body[0]):
                game_over = True
            if snake.body[0] == food.position:
                snake.grow = True
                score += 1
                food.respawn(snake.body)
                bombs = Bombs(snake.body, food.position)
            draw(screen, snake, food, bombs, score)
            clock.tick(FPS)
        leaderboard = update_leaderboard(leaderboard, score)
        show_leaderboard(screen, leaderboard, score)
        # Čekání na restart nebo quit
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        waiting = False
                    elif event.key == pygame.K_q:
                        running = False
                        waiting = False
    pygame.quit()

# Leaderboard funkce
import os
LEADERBOARD_FILE = "leaderboard.txt"

def load_leaderboard():
    if not os.path.exists(LEADERBOARD_FILE):
        return []
    with open(LEADERBOARD_FILE, "r") as f:
        scores = [int(line.strip()) for line in f.readlines() if line.strip().isdigit()]
    return scores[:10]

def update_leaderboard(leaderboard, score):
    leaderboard.append(score)
    leaderboard = sorted(leaderboard, reverse=True)[:10]
    with open(LEADERBOARD_FILE, "w") as f:
        for s in leaderboard:
            f.write(f"{s}\n")
    return leaderboard

def show_leaderboard(screen, leaderboard, score):
    screen.fill(BLACK)
    font = pygame.font.SysFont(None, 48)
    text = font.render(f"Konec hry! Skóre: {score}", True, RED)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, 40))
    font2 = pygame.font.SysFont(None, 36)
    screen.blit(font2.render("TOP 10 skóre:", True, WHITE), (WIDTH//2 - 100, 100))
    for i, s in enumerate(leaderboard):
        score_text = font2.render(f"{i+1}. {s}", True, WHITE)
        screen.blit(score_text, (WIDTH//2 - 50, 140 + i*30))
    info = font2.render("Stiskni R pro restart, Q pro ukončení", True, GREEN)
    screen.blit(info, (WIDTH//2 - info.get_width()//2, HEIGHT - 60))
    pygame.display.flip()

# Jednoduchý autoplayer: jde za jídlem

def autoplayer(snake, food):
    """
    Jednoduchý autoplayer: had se snaží dostat k jídlu.
    """
    head_x, head_y = snake.body[0]
    food_x, food_y = food.position
    if head_x < food_x:
        snake.change_direction(RIGHT)
    elif head_x > food_x:
        snake.change_direction(LEFT)
    elif head_y < food_y:
        snake.change_direction(DOWN)
    elif head_y > food_y:
        snake.change_direction(UP)

if __name__ == "__main__":
    main(human=True)
