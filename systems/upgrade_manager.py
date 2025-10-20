# systems/upgrade_manager.py
import pygame
import random
from entities.power import test_powers

class UpgradeManager:
    def __init__(self, player):
        self.player = player
        self.active = False
        self.powers_to_choose = []

        # Define power boxes positions (centered on screen)
        self.boxes = []

    def trigger_level_up(self):
        """Activate the menu and pick 3 powers randomly"""
        self.active = True
        self.powers_to_choose = random.sample(test_powers, 3)

        screen_width, screen_height = pygame.display.get_surface().get_size()
        box_width, box_height = 200, 100
        gap = 50
        total_width = 3 * box_width + 2 * gap
        start_x = (screen_width - total_width) // 2
        y = (screen_height - box_height) // 2

        self.boxes = []
        for i in range(3):
            x = start_x + i * (box_width + gap)
            self.boxes.append(pygame.Rect(x, y, box_width, box_height))

    def handle_input(self, event):
        """Detect click on powers if menu is active"""
        if not self.active:
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            for i, box in enumerate(self.boxes):
                if box.collidepoint(mx, my):
                    self.powers_to_choose[i].apply(self.player)
                    self.active = False
                    break

    def draw(self, screen):
        if not self.active:
            return
        # Dark overlay
        overlay = pygame.Surface(screen.get_size())
        overlay.set_alpha(150)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        # Draw power boxes
        font = pygame.font.SysFont(None, 24)
        for i, box in enumerate(self.boxes):
            pygame.draw.rect(screen, (255, 255, 255), box)
            # Draw name
            name_text = font.render(self.powers_to_choose[i].name, True, (0, 0, 0))
            screen.blit(name_text, (box.x + 10, box.y + 10))
            # Draw description
            desc_text = font.render(self.powers_to_choose[i].description, True, (0, 0, 0))
            screen.blit(desc_text, (box.x + 10, box.y + 40))
