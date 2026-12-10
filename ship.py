import pygame
from settings import *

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


class Ship:

    def __init__(self):
        self.rect = pygame.Rect(
            0, 0,
            len(ship_shape[0]) * PIXEL_SIZE,
            len(ship_shape) * PIXEL_SIZE
        )

        self.lives = STARTING_LIVES
        self.protected_until = 0
        self.game_over = False

        self.respawn()

    # === PLAYER MOVEMENT ===
    def move(self, keys):

        if keys[pygame.K_LEFT]:
            self.rect.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            self.rect.x += PLAYER_SPEED

        self.rect.clamp_ip(
            pygame.Rect(0, 0, WIDTH, HEIGHT)
        )

    # === RESPAWN PLAYER ===
    def respawn(self):
        self.rect.midbottom = (
            WIDTH // 2, HEIGHT - 65
        )

    # === PLAYER TAKES DAMAGE ===
    def take_hit(self, current_time):

        if self.game_over:
            return False

        if current_time < self.protected_until:
            return False

        self.lives -= 1

        if self.lives == 0:
            self.game_over = True

        else:
            self.respawn()

            self.protected_until = (
                current_time + RESPAWN_PROTECTION
            )

        return True

    # === DRAW BINARY SPACESHIP ===
    def draw(self, screen, current_time):

        if self.game_over:
            return

        if current_time < self.protected_until:
            colour = WHITE
        else:
            colour = GREEN

        for row, line in enumerate(ship_shape):
            for col, pixel in enumerate(line):

                if pixel == "1":

                    pygame.draw.rect(screen, colour, (
                        self.rect.x + col * PIXEL_SIZE,
                        self.rect.y + row * PIXEL_SIZE,
                        PIXEL_SIZE,
                        PIXEL_SIZE
                    ))