import pygame
from settings import *
from ship import Ship
from shooting import Shooting

pygame.init()

# === WINDOW SETUP ===
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders - Defender")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 50)

# === CREATE PLAYER AND SHOOTING SYSTEM ===
player = Ship()
shooting = Shooting()

# === TEMPORARY COLLISION TEST TARGETS ===
def create_test_targets():

    return [
        pygame.Rect(100 + i * 140, 100, 45, 30)
        for i in range(5)
    ]


invaders = create_test_targets()

# === MAIN GAME LOOP ===
running = True

while running:

    clock.tick(FPS)
    current_time = pygame.time.get_ticks()

    # === EVENTS ===
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # T creates a test enemy bullet
            if event.key == pygame.K_t:

                if not player.game_over:
                    shooting.test_enemy_shot(player.rect)

            # R restarts the game
            if event.key == pygame.K_r:

                player = Ship()
                shooting = Shooting()
                invaders = create_test_targets()

    if not running:
        break

    # === UPDATE GAME ===
    if not player.game_over:

        keys = pygame.key.get_pressed()

        # Player movement
        player.move(keys)

        # Continuous shooting
        if keys[pygame.K_SPACE]:
            shooting.shoot(player.rect, current_time)

        # Update bullets and collisions
        shooting.update_player_bullets(invaders)

        shooting.update_enemy_bullets(
            player, current_time
        )

    # === DRAW BACKGROUND ===
    screen.fill(BLACK)

    # === DRAW PLAYER ===
    player.draw(screen, current_time)

    # === DRAW TEST TARGETS ===
    for invader in invaders:
        pygame.draw.rect(screen, PURPLE, invader)

    # === DRAW BULLETS ===
    shooting.draw(screen)

    # === DISPLAY LIVES ===
    lives_text = font.render(
        f"Lives: {player.lives}", True, WHITE
    )

    screen.blit(lives_text, (20, 15))

    # === DISPLAY REMAINING TEST TARGETS ===
    target_text = font.render(
        f"Test targets: {len(invaders)}",
        True,
        WHITE
    )

    screen.blit(target_text, (
        WIDTH - target_text.get_width() - 20,
        15
    ))

    # === DISPLAY CONTROLS ===
    controls = font.render(
        "Arrows: Move | SPACE: Shoot | T: Test hit | R: Reset",
        True,
        WHITE
    )

    screen.blit(controls, (
        (WIDTH - controls.get_width()) // 2,
        HEIGHT - 35
    ))

    # === GAME OVER SCREEN ===
    if player.game_over:

        message = big_font.render(
            "GAME OVER", True, RED
        )

        screen.blit(message, (
            (WIDTH - message.get_width()) // 2,
            HEIGHT // 2 - 40
        ))

        restart = font.render(
            "Press R to restart", True, WHITE
        )

        screen.blit(restart, (
            (WIDTH - restart.get_width()) // 2,
            HEIGHT // 2 + 20
        ))

    pygame.display.flip()

pygame.quit()