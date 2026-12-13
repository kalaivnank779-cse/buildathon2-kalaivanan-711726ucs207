import pygame
import random
import sys

pygame.init()

# Screen settings
WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Car Racing Game")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (30, 150, 30)
RED = (255, 0, 0)
BLUE = (0, 100, 255)

# Player car
car_width = 50
car_height = 80
car_x = 175
car_y = 480
car_speed = 6

# Enemy car
enemy_x = random.randint(50, 300)
enemy_y = -100
enemy_speed = 5

score = 0
font = pygame.font.SysFont(None, 35)

game_over = False

while True:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    if not game_over:

        # Keyboard controls
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and car_x > 0:
            car_x -= car_speed

        if keys[pygame.K_RIGHT] and car_x < WIDTH - car_width:
            car_x += car_speed

        # Move enemy car
        enemy_y += enemy_speed

        if enemy_y > HEIGHT:
            enemy_y = -100
            enemy_x = random.randint(50, 300)
            score += 1

        # Collision detection
        player_rect = pygame.Rect(
            car_x, car_y, car_width, car_height
        )

        enemy_rect = pygame.Rect(
            enemy_x, enemy_y, car_width, car_height
        )

        if player_rect.colliderect(enemy_rect):
            game_over = True

    # Draw background
    screen.fill(GREEN)

    # Road
    pygame.draw.rect(screen, BLACK, (50, 0, 300, HEIGHT))

    # Road lines
    for y in range(0, HEIGHT, 100):
        pygame.draw.rect(screen, WHITE, (195, y, 10, 50))

    # Player car
    pygame.draw.rect(
        screen, BLUE,
        (car_x, car_y, car_width, car_height)
    )

    # Enemy car
    pygame.draw.rect(
        screen, RED,
        (enemy_x, enemy_y, car_width, car_height)
    )

    # Score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    # Game over screen
    if game_over:
        text = font.render("GAME OVER!", True, RED)
        screen.blit(text, (110, 270))

        restart = font.render(
            "Close and run again", True, WHITE
        )
        screen.blit(restart, (85, 320))

    pygame.display.update()
    clock.tick(60)