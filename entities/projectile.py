# entities/projectile.py
import pygame
from engine import settings

class Projectile:
    def __init__(self, x, y, direction):
        self.x = x
        self.y = y
        self.radius = 8  # taille moyenne
        self.color = (200, 150, 255)  # violet pâle
        self.speed = 12  # vitesse initiale
        self.direction = direction  # tuple normalisé (dx, dy)
        self.slowdown = 0.9  # chaque frame la vitesse diminue
        self.life = 60  # durée de vie max en frames (~1s à 60 fps)
        self.shrinking = False  # commence à rapetisser à la fin
        self.active = True

    def update(self):
        # Déplacement
        self.x += self.direction[0] * self.speed
        self.y += self.direction[1] * self.speed

        # Ralentissement progressif
        self.speed *= self.slowdown

        # Si la vitesse devient très faible, on commence à "fondre"
        if self.speed < 1 and not self.shrinking:
            self.shrinking = True

        # Si on est en phase de disparition
        if self.shrinking:
            self.radius *= 0.85  # rétrécit rapidement
            if self.radius < 1:
                self.active = False  # supprime le projectile

        # Réduction de la vie (sécurité)
        self.life -= 1
        if self.life <= 0:
            self.active = False

    def draw(self, screen, offset_x, offset_y, zoom):
        # Dessine le projectile avec la caméra
        # Apply zoom and offset to coordinates
        screen_x = (self.x - offset_x) * zoom
        screen_y = (self.y - offset_y) * zoom
        # Apply zoom to radius
        pygame.draw.circle(screen, self.color, (int(screen_x), int(screen_y)), int(self.radius * zoom))