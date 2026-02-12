import pygame
import random

pygame.init()

# Window dimensions
window_x = 400
window_y = 400

# Create game window
window = pygame.display.set_mode((window_x, window_y))
pygame.display.set_caption("Snake")

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)

# FPS controller
fps = pygame.time.Clock()

# Snake block size
block_size = 10

class Snake:
    def __init__(self):
        self.snake_pos = [100, 50]
        self.snake_len = [[100, 50], [90, 50], [80, 50]]
        self.point = 0
        self.fruit_pos = [0, 0]
        self.direction = 'RIGHT'
        self.change_to = self.direction
        self.generate_fruit()

    def generate_fruit(self):
        self.fruit_pos = [
            random.randrange(1, (window_x // block_size)) * block_size,
            random.randrange(1, (window_y // block_size)) * block_size,
        ]

    def show_score(self, window, color, font, size):
        score_font = pygame.font.SysFont(font, size)
        score_surface = score_font.render('Score : ' + str(self.point), True, color)
        score_rect = score_surface.get_rect()
        score_rect.topleft = (10, 10)
        window.blit(score_surface, score_rect)

def game_over():
    pygame.quit()
    quit()

# Initialize Snake
snake = Snake()

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake.direction != 'DOWN':
                snake.change_to = 'UP'
            if event.key == pygame.K_DOWN and snake.direction != 'UP':
                snake.change_to = 'DOWN'
            if event.key == pygame.K_LEFT and snake.direction != 'RIGHT':
                snake.change_to = 'LEFT'
            if event.key == pygame.K_RIGHT and snake.direction != 'LEFT':
                snake.change_to = 'RIGHT'

    # Change direction
    snake.direction = snake.change_to

    # Update the snake's position
    if snake.direction == 'UP':
        snake.snake_pos[1] -= block_size
    if snake.direction == 'DOWN':
        snake.snake_pos[1] += block_size
    if snake.direction == 'LEFT':
        snake.snake_pos[0] -= block_size
    if snake.direction == 'RIGHT':
        snake.snake_pos[0] += block_size

    # Snake body growing mechanism
    snake.snake_len.insert(0, list(snake.snake_pos))
    if snake.snake_pos == snake.fruit_pos:
        snake.point += 1
        snake.generate_fruit()
    else:
        snake.snake_len.pop()

    # Game over conditions
    if (
        snake.snake_pos[0] < 0 or snake.snake_pos[0] >= window_x or
        snake.snake_pos[1] < 0 or snake.snake_pos[1] >= window_y
    ):
        game_over()
    for block in snake.snake_len[1:]:
        if snake.snake_pos == block:
            game_over()

    # Refresh game screen
    window.fill(black)

    # Draw the walls
    pygame.draw.rect(window, blue, pygame.Rect(0, 0, window_x, block_size))  # Top wall
    pygame.draw.rect(window, blue, pygame.Rect(0, 0, block_size, window_y))  # Left wall
    pygame.draw.rect(window, blue, pygame.Rect(0, window_y - block_size, window_x, block_size))  # Bottom wall
    pygame.draw.rect(window, blue, pygame.Rect(window_x - block_size, 0, block_size, window_y))  # Right wall

    # Draw the snake
    for pos in snake.snake_len:
        pygame.draw.rect(window, green, pygame.Rect(pos[0], pos[1], block_size, block_size))

    # Draw the fruit
    pygame.draw.rect(window, red, pygame.Rect(snake.fruit_pos[0], snake.fruit_pos[1], block_size, block_size))

    # Display the score
    snake.show_score(window, white, 'times new roman', 20)

    # Update the display
    pygame.display.update()

    # Frame Per Second / Refresh Rate
    fps.tick(20)

pygame.quit()