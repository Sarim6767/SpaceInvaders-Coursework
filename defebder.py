
import pygame

pygame.init()

# === WINDOW SETUP ===
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders - Defender")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)
big_font = pygame.font.SysFont("Arial", 50)

# === COLOURS ===
BLACK = (0, 0, 0)
GREEN = (0, 255, 85)
WHITE = (255, 255, 255)
RED = (255, 60, 60)
PURPLE = (180, 100, 255)

# === GAME SETTINGS ===
PIXEL_SIZE = 4
PLAYER_SPEED = 5
BULLET_SPEED = 8
ENEMY_BULLET_SPEED = 5
SHOOT_DELAY = 180
STARTING_LIVES = 3
RESPAWN_PROTECTION = 1000

# === BINARY SPACESHIP SHAPE ===
ship_shape = [
    "00000100000",
    "00001110000",
    "00001110000",
    "00011111000",
    "00011111000",
    "01111111110",
    "11111111111",
    "11111111111",
    "11000000011"
]

# === CREATE PLAYER ===
player = pygame.Rect(
    0, 0,
    len(ship_shape[0]) * PIXEL_SIZE,
    len(ship_shape) * PIXEL_SIZE
)

# === RESPAWN FUNCTION ===
def respawn_player():
    player.midbottom = (WIDTH // 2, HEIGHT - 65)

# === DRAW BINARY SPACESHIP ===
def draw_player(colour):
    for row, line in enumerate(ship_shape):
        for col, pixel in enumerate(line):
            if pixel == "1":
                pygame.draw.rect(screen, colour, (
                    player.x + col * PIXEL_SIZE,
                    player.y + row * PIXEL_SIZE,
                    PIXEL_SIZE,
                    PIXEL_SIZE
                ))

# === TEMPORARY COLLISION TEST TARGETS ===
def create_test_targets():
    return [
        pygame.Rect(100 + i * 140, 100, 45, 30)
        for i in range(5)
    ]

invaders = create_test_targets()

# === BULLET LISTS ===
player_bullets = []
enemy_bullets = []

# === PLAYER VARIABLES ===
lives = STARTING_LIVES
last_shot = -SHOOT_DELAY
protected_until = 0
game_over = False

respawn_player()

# === MAIN GAME LOOP ===
running = True

while running:
    clock.tick(60)
    current_time = pygame.time.get_ticks()

    # === EVENTS ===
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # T creates an enemy bullet for testing
            if event.key == pygame.K_t and not game_over:
                enemy_bullets.append(
                    pygame.Rect(player.centerx - 2, 150, 4, 12)
                )

            # R restarts the game
            if event.key == pygame.K_r:
                lives = STARTING_LIVES
                player_bullets.clear()
                enemy_bullets.clear()
                invaders = create_test_targets()
                respawn_player()
                protected_until = 0
                last_shot = current_time - SHOOT_DELAY
                game_over = False

    if not running:
        break

    if not game_over:

        # === PLAYER MOVEMENT ===
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        # Prevent player leaving the screen
        player.clamp_ip(screen.get_rect())

        # === CONTINUOUS SHOOTING ===
        if keys[pygame.K_SPACE]:
            if current_time - last_shot >= SHOOT_DELAY:

                bullet = pygame.Rect(
                    player.centerx - 2,
                    player.top - 12,
                    4,
                    12
                )

                player_bullets.append(bullet)
                last_shot = current_time

        # === PLAYER BULLET MOVEMENT ===
        for bullet in player_bullets[:]:
            bullet.y -= BULLET_SPEED

            # Remove bullets outside the screen
            if bullet.bottom <= 0:
                player_bullets.remove(bullet)
                continue

            # === INVADER COLLISION DETECTION ===
            hit = bullet.collidelist(invaders)

            if hit != -1:
                invaders.pop(hit)
                player_bullets.remove(bullet)

        # === ENEMY BULLET MOVEMENT ===
        for bullet in enemy_bullets[:]:
            bullet.y += ENEMY_BULLET_SPEED

            if bullet.top >= HEIGHT:
                enemy_bullets.remove(bullet)
                continue

            # === PLAYER COLLISION DETECTION ===
            if bullet.colliderect(player):
                enemy_bullets.remove(bullet)

                # Check respawn protection
                if current_time >= protected_until:

                    # Remove one life
                    lives -= 1

                    # Check remaining lives
                    if lives == 0:
                        game_over = True

                    else:
                        # Respawn the player
                        respawn_player()

                        protected_until = (
                            current_time + RESPAWN_PROTECTION
                        )

                    enemy_bullets.clear()
                    break

    # === DRAW BACKGROUND ===
    screen.fill(BLACK)

    # === DRAW PLAYER ===
    if not game_over:

        if current_time < protected_until:
            colour = WHITE
        else:
            colour = GREEN

        draw_player(colour)

    # === DRAW TEMPORARY TEST TARGETS ===
    for invader in invaders:
        pygame.draw.rect(screen, PURPLE, invader)

    # === DRAW PLAYER BULLETS ===
    for bullet in player_bullets:
        pygame.draw.rect(screen, WHITE, bullet)

    # === DRAW ENEMY BULLETS ===
    for bullet in enemy_bullets:
        pygame.draw.rect(screen, RED, bullet)

    # === DISPLAY LIVES ===
    lives_text = font.render(
        f"Lives: {lives}", True, WHITE
    )

    screen.blit(lives_text, (20, 15))

    # === DISPLAY REMAINING TEST TARGETS ===
    target_text = font.render(
        f"Test targets: {len(invaders)}", True, WHITE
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
    if game_over:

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

    # === UPDATE DISPLAY ===
    pygame.display.flip()

# === QUIT GAME ===
pygame.quit()
