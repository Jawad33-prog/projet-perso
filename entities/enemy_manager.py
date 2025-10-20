# managers/enemy_manager.py

import random
import pygame
from entities.enemy import Enemy

class EnemyManager:
    def __init__(self, player, spawn_rate=60):
        """
        player: reference to the player (needed for enemies to follow)
        spawn_rate: number of frames between each enemy spawn
        """
        self.player = player
        self.spawn_rate = spawn_rate
        self.frame_counter = 0
        self.enemies = []

    def update(self):
        # Spawn new enemies every spawn_rate frames
        self.frame_counter += 1
        if self.frame_counter >= self.spawn_rate:
            self.enemies.append(Enemy(self.player))
            self.frame_counter = 0

        # Update all enemies
        for enemy in self.enemies:
            enemy.update()

        # Remove dead enemies
        self.enemies = [e for e in self.enemies if e.active]

    def cleanup(self):
        self.enemies = [enemy for enemy in self.enemies if enemy.active]

    def draw(self, screen, offset_x, offset_y, zoom):
        for enemy in self.enemies:
            enemy_screen_x = (enemy.x - offset_x) * zoom
            enemy_screen_y = (enemy.y - offset_y) * zoom
            pygame.draw.rect(screen, enemy.color,
                             (int(enemy_screen_x), int(enemy_screen_y),
                              int(enemy.width * zoom), int(enemy.height * zoom)))
