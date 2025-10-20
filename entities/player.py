import pygame
from engine import settings
from entities.projectile import Projectile

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 5

        # Sprites
        self.sprites = {
            "up": pygame.image.load("assets/images/player/player_walk_up.png").convert_alpha(),
            "down": pygame.image.load("assets/images/player/player_walk_down.png").convert_alpha(),
            "left": pygame.image.load("assets/images/player/player_walk_left.png").convert_alpha(),
            "right": pygame.image.load("assets/images/player/player_walk_right.png").convert_alpha(),
            "up_left": pygame.image.load("assets/images/player/player_walk_up_left.png").convert_alpha(),
            "up_right": pygame.image.load("assets/images/player/player_walk_up_right.png").convert_alpha(),
            "down_left": pygame.image.load("assets/images/player/player_walk_down_left.png").convert_alpha(),
            "down_right": pygame.image.load("assets/images/player/player_walk_down_right.png").convert_alpha(),
        }

        self.current_sprite = self.sprites["down"]
        self.width = self.current_sprite.get_width()
        self.height = self.current_sprite.get_height()
        self.direction = "down"
        self.direction_vector = (0, 1)

        # Projectiles
        self.projectiles = []
        self.last_shot = 0
        self.shoot_cooldown = 300

        # --- Combat ---
        self.damage = 10  # base damage

        # --- XP / Leveling ---
        self.level = 1
        self.current_xp = 0
        self.next_level_xp = 50
        self.level_up_pending = False  # triggers upgrade menu once
        self.available_powers = []     # powers to choose from

    def gain_xp(self, amount):
        """Gain XP and trigger level up once."""
        self.current_xp += amount
        while self.current_xp >= self.next_level_xp:
            self.current_xp -= self.next_level_xp
            self.level += 1
            self.next_level_xp += 50
            self.level_up_pending = True
            self.available_powers = ["Power A", "Power B", "Power C"]

    def handle_input(self):
        keys = pygame.key.get_pressed()
        dx, dy = 0, 0
        direction = None

        # --- Movement ---
        if keys[pygame.K_UP]:
            dy -= 1
        if keys[pygame.K_DOWN]:
            dy += 1
        if keys[pygame.K_LEFT]:
            dx -= 1
        if keys[pygame.K_RIGHT]:
            dx += 1

        if dx != 0 or dy != 0:
            length = (dx**2 + dy**2)**0.5
            dx /= length
            dy /= length
            self.direction_vector = (dx, dy)

            if dy < 0 and dx == 0:
                direction = "up"
            elif dy > 0 and dx == 0:
                direction = "down"
            elif dx < 0 and dy == 0:
                direction = "left"
            elif dx > 0 and dy == 0:
                direction = "right"
            elif dx < 0 and dy < 0:
                direction = "up_left"
            elif dx > 0 and dy < 0:
                direction = "up_right"
            elif dx < 0 and dy > 0:
                direction = "down_left"
            elif dx > 0 and dy > 0:
                direction = "down_right"

            self.direction = direction
            self.current_sprite = self.sprites[self.direction]

        # Move
        new_x = self.x + dx * self.speed
        new_y = self.y + dy * self.speed
        self.x = max(0, min(new_x, settings.MAP_WIDTH - self.width))
        self.y = max(0, min(new_y, settings.MAP_HEIGHT - self.height))

        # Shooting
        if keys[pygame.K_SPACE]:
            now = pygame.time.get_ticks()
            if now - self.last_shot > self.shoot_cooldown:
                proj = Projectile(
                    self.x + self.width // 2,
                    self.y + self.height // 2,
                    self.direction_vector
                )
                self.projectiles.append(proj)
                self.last_shot = now

    def update_projectiles(self):
        for proj in self.projectiles:
            proj.update()
        self.projectiles = [p for p in self.projectiles if p.active]

    def draw(self, screen, offset_x, offset_y):
        player_screen_x = self.x - offset_x
        player_screen_y = self.y - offset_y
        screen.blit(self.current_sprite, (player_screen_x, player_screen_y))
        for proj in self.projectiles:
            proj.draw(screen, offset_x, offset_y)

    def draw_scaled(self, screen, x, y, zoom):
        scaled_sprite = pygame.transform.scale(
            self.current_sprite,
            (int(self.width * zoom), int(self.height * zoom))
        )
        screen.blit(scaled_sprite, (x, y))
