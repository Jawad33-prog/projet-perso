# entities/enemy.py

import pygame
import random
import time
from engine import settings

class Enemy:
    def __init__(self, player):
        self.width = 30
        self.height = 30
        self.color = (255, 255, 255)
        self.speed = 2.0
        self.player = player
        self.active = True

        # Combat stats
        self.health = player.damage * 2
        self.max_health = self.health

        # Health bar fade timing
        self.last_hit_time = 0
        self.show_health_bar = False

        # Spawn randomly on one border of the map
        side = random.choice(["top", "bottom", "left", "right"])
        if side == "top":
            self.x = random.randint(0, settings.MAP_WIDTH - self.width)
            self.y = 0
        elif side == "bottom":
            self.x = random.randint(0, settings.MAP_WIDTH - self.width)
            self.y = settings.MAP_HEIGHT - self.height
        elif side == "left":
            self.x = 0
            self.y = random.randint(0, settings.MAP_HEIGHT - self.height)
        else:  # right
            self.x = settings.MAP_WIDTH - self.width
            self.y = random.randint(0, settings.MAP_HEIGHT - self.height)

    def take_damage(self, amount):
        """Apply damage and trigger health bar visibility."""
        self.health -= amount
        self.last_hit_time = time.time()
        self.show_health_bar = True
        if self.health <= 0:
            self.active = False

    def update(self):
        # Follow the player
        dx = self.player.x - self.x
        dy = self.player.y - self.y
        dist = (dx ** 2 + dy ** 2) ** 0.5
        if dist != 0:
            dx /= dist
            dy /= dist
            self.x += dx * self.speed
            self.y += dy * self.speed

        # Hide health bar after 5 seconds
        if self.show_health_bar and time.time() - self.last_hit_time > 5:
            self.show_health_bar = False

    def draw(self, screen, offset_x, offset_y, zoom):
        screen_x = (self.x - offset_x) * zoom
        screen_y = (self.y - offset_y) * zoom

        # Draw enemy body
        pygame.draw.rect(screen, self.color, (screen_x, screen_y, self.width * zoom, self.height * zoom))

        # Draw health bar if recently damaged
        if self.show_health_bar:
            bar_width = self.width * zoom
            bar_height = 5
            bar_x = screen_x
            bar_y = screen_y - bar_height - 3

            # White background
            pygame.draw.rect(screen, (255, 255, 255), (bar_x, bar_y, bar_width, bar_height))

            # Red fill based on remaining HP
            health_ratio = max(0, self.health / self.max_health)
            pygame.draw.rect(screen, (255, 0, 0),
                             (bar_x, bar_y, bar_width * health_ratio, bar_height))
