import pygame
from settings import *


class Shooting:

    def __init__(self):
        self.player_bullets = []
        self.enemy_bullets = []
        self.last_shot = -SHOOT_DELAY

    # === PLAYER SHOOTING ===
    def shoot(self, player, current_time):

        if current_time - self.last_shot >= SHOOT_DELAY:

            bullet = pygame.Rect(
                player.centerx - 2,
                player.top - 12,
                4,
                12
            )

            self.player_bullets.append(bullet)
            self.last_shot = current_time

    # === TEMPORARY ENEMY BULLET FOR TESTING ===
    def test_enemy_shot(self, player):

        bullet = pygame.Rect(
            player.centerx - 2,
            150,
            4,
            12
        )

        self.enemy_bullets.append(bullet)

    # === MOVE PLAYER BULLETS ===
    def update_player_bullets(self, invaders):

        for bullet in self.player_bullets[:]:

            bullet.y -= BULLET_SPEED

            # Remove bullets outside the screen
            if bullet.bottom <= 0:
                self.player_bullets.remove(bullet)
                continue

            # Collision detection with invaders
            hit = bullet.collidelist(invaders)

            if hit != -1:

                # Destroy the invader
                invaders.pop(hit)

                # Remove the bullet
                self.player_bullets.remove(bullet)

    # === MOVE ENEMY BULLETS ===
    def update_enemy_bullets(self, player, current_time):

        for bullet in self.enemy_bullets[:]:

            bullet.y += ENEMY_BULLET_SPEED

            if bullet.top >= HEIGHT:
                self.enemy_bullets.remove(bullet)
                continue

            # Check collision with player
            if bullet.colliderect(player.rect):

                self.enemy_bullets.remove(bullet)

                # Player loses a life
                if player.take_hit(current_time):

                    self.enemy_bullets.clear()
                    break

    # === DRAW BULLETS ===
    def draw(self, screen):

        for bullet in self.player_bullets:
            pygame.draw.rect(screen, WHITE, bullet)

        for bullet in self.enemy_bullets:
            pygame.draw.rect(screen, RED, bullet)