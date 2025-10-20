import pygame
import random
from engine import settings

class XPOrb:
    def __init__(self, x, y):
        # Determine type
        if random.randint(1, 5) == 1:
            self.color = (255, 165, 0)  # orange
            self.radius = 10
            self.value = 5
        else:
            self.color = (0, 255, 0)    # green
            self.radius = 6
            self.value = 1
        self.x = x
        self.y = y
        self.active = True

    def update(self, player):
        # Check collision with player
        player_rect = pygame.Rect(player.x, player.y, player.width, player.height)
        orb_rect = pygame.Rect(self.x - self.radius, self.y - self.radius,
                               self.radius*2, self.radius*2)
        if player_rect.colliderect(orb_rect):
            player.gain_xp(self.value)
            self.active = False

    def draw(self, screen, offset_x, offset_y, zoom=1.0):
        if not self.active:
            return
        screen_x = (self.x - offset_x) * zoom
        screen_y = (self.y - offset_y) * zoom
        pygame.draw.circle(screen, self.color, (int(screen_x), int(screen_y)), int(self.radius*zoom))
