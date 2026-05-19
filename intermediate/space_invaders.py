import pygame
import random
import sys

# Pygame requires installation: pip install pygame

def run_space_invaders():
    try:
        pygame.init()
    except Exception as e:
        print("Please install pygame first: pip install pygame")
        return

    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Space Invaders Clone")

    # Colors
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    GREEN = (0, 255, 0)
    RED = (255, 0, 0)

    # Player
    player_width = 50
    player_height = 30
    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 50
    player_speed = 5

    # Bullet
    bullet_width = 5
    bullet_height = 15
    bullet_speed = 7
    bullets = []

    # Enemies
    enemy_width = 40
    enemy_height = 30
    enemies = []
    for i in range(5):
        for j in range(10):
            enemies.append(pygame.Rect(50 + j * 60, 50 + i * 50, enemy_width, enemy_height))
    enemy_speed = 2
    enemy_direction = 1

    clock = pygame.time.Clock()
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bullets.append(pygame.Rect(player_x + player_width // 2 - bullet_width // 2, player_y, bullet_width, bullet_height))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
            player_x += player_speed

        # Move bullets
        for b in bullets[:]:
            b.y -= bullet_speed
            if b.y < 0:
                bullets.remove(b)

        # Move enemies
        move_down = False
        for e in enemies:
            e.x += enemy_speed * enemy_direction
            if e.x >= WIDTH - enemy_width or e.x <= 0:
                move_down = True

        if move_down:
            enemy_direction *= -1
            for e in enemies:
                e.y += 20

        # Collisions
        for b in bullets[:]:
            for e in enemies[:]:
                if b.colliderect(e):
                    if b in bullets:
                        bullets.remove(b)
                    enemies.remove(e)
                    score += 10
                    break

        screen.fill(BLACK)

        # Draw Player
        pygame.draw.rect(screen, GREEN, (player_x, player_y, player_width, player_height))

        # Draw Bullets
        for b in bullets:
            pygame.draw.rect(screen, WHITE, b)

        # Draw Enemies
        for e in enemies:
            pygame.draw.rect(screen, RED, e)

        # Draw Score
        font = pygame.font.SysFont(None, 36)
        score_text = font.render(f'Score: {score}', True, WHITE)
        screen.blit(score_text, (10, 10))

        if len(enemies) == 0:
            win_text = font.render('YOU WIN!', True, GREEN)
            screen.blit(win_text, (WIDTH // 2 - 50, HEIGHT // 2))
            pygame.display.flip()
            pygame.time.wait(3000)
            running = False

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    run_space_invaders()
