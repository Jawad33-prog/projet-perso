import pygame
from engine import settings
from entities.player import Player
from entities.xporb import XPOrb
from entities.enemy_manager import EnemyManager
from systems.upgrade_manager import UpgradeManager
import math # <--- Added for math.sqrt

def main():
    pygame.init()
    info = pygame.display.Info()
    screen_width, screen_height = info.current_w, info.current_h
    screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)
    pygame.display.set_caption("mon_projet")

    clock = pygame.time.Clock()
    running = True
    CAMERA_ZOOM = 2.0

    # Player
    player = Player(settings.MAP_WIDTH // 2, settings.MAP_HEIGHT // 2)

    # Map
    map_image = pygame.image.load("assets/images/map.png").convert()
    map_image = pygame.transform.scale(map_image, (settings.MAP_WIDTH, settings.MAP_HEIGHT))

    # Enemy manager
    enemy_manager = EnemyManager(player, spawn_rate=60)

    # XP orbs
    xporbs = []

    # Font
    font = pygame.font.SysFont(None, 30)

    # Upgrade manager
    upgrade_manager = UpgradeManager(player)

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.VIDEORESIZE:
                screen_width, screen_height = event.w, event.h
                screen = pygame.display.set_mode((screen_width, screen_height), pygame.RESIZABLE)

            # Pass events to upgrade manager if menu active
            upgrade_manager.handle_input(event)

        # --- PAUSE GAME WHEN LEVELING ---
        if not upgrade_manager.active:
            # Player input
            player.handle_input()
            # Projectiles
            player.update_projectiles()
            # Enemies
            enemy_manager.update()

            # Projectile → enemy collision with damage
            for proj in player.projectiles:
                if not proj.active:
                    continue
                for enemy in enemy_manager.enemies:
                    if not enemy.active:
                        continue
                    
                    # ----------------------------------------------------
                    # COLLISION CHECK: Circle-Rectangle AABB Check
                    # ----------------------------------------------------
                    
                    # 1. Find the closest point on the enemy's bounding box (AABB) to the projectile's center
                    closest_x = max(enemy.x, min(proj.x, enemy.x + enemy.width))
                    closest_y = max(enemy.y, min(proj.y, enemy.y + enemy.height))

                    # 2. Calculate the distance squared from this closest point to the projectile's center
                    distance_sq = (proj.x - closest_x)**2 + (proj.y - closest_y)**2
                    
                    # 3. Check if the distance is less than the projectile's radius squared
                    if hasattr(proj, 'radius'):
                        collision_detected = distance_sq < proj.radius**2
                    else:
                        # Fallback to simple center distance check if radius is missing (less accurate)
                        enemy_center_x = enemy.x + enemy.width / 2
                        enemy_center_y = enemy.y + enemy.height / 2
                        distance = math.sqrt((proj.x - enemy_center_x)**2 + (proj.y - enemy_center_y)**2)
                        collision_distance = enemy.width / 2 + 5 
                        collision_detected = distance < collision_distance
                    
                    if collision_detected:
                        # Apply damage through the new method
                        enemy.take_damage(player.damage)
                        proj.active = False
                        # Drop XP if dead
                        if not enemy.active:
                            xporbs.append(XPOrb(enemy.x + enemy.width / 2, enemy.y + enemy.height / 2))

            # Cleanup dead enemies
            enemy_manager.cleanup()

            # XP orbs update
            for orb in xporbs:
                orb.update(player)
            xporbs = [orb for orb in xporbs if orb.active]

            # Level up trigger (once)
            if player.level_up_pending:
                upgrade_manager.trigger_level_up()
                player.level_up_pending = False  # reset flag so it doesn't loop

        # Camera
        ideal_offset_x = player.x - (screen_width / (2 * CAMERA_ZOOM))
        ideal_offset_y = player.y - (screen_height / (2 * CAMERA_ZOOM))
        MIN_OFFSET_X, MIN_OFFSET_Y = 0, 0
        MAX_OFFSET_X = settings.MAP_WIDTH - (screen_width / CAMERA_ZOOM)
        MAX_OFFSET_Y = settings.MAP_HEIGHT - (screen_height / CAMERA_ZOOM)
        offset_x = max(MIN_OFFSET_X, min(ideal_offset_x, MAX_OFFSET_X))
        offset_y = max(MIN_OFFSET_Y, min(ideal_offset_y, MAX_OFFSET_Y))
        if screen_width / CAMERA_ZOOM > settings.MAP_WIDTH:
            offset_x = 0
        if screen_height / CAMERA_ZOOM > settings.MAP_HEIGHT:
            offset_y = 0

        # Draw background
        visible_rect = pygame.Rect(
            int(offset_x), int(offset_y),
            int(screen_width / CAMERA_ZOOM), int(screen_height / CAMERA_ZOOM)
        )
        visible_surface = map_image.subsurface(visible_rect)
        scaled_surface = pygame.transform.scale(visible_surface, (screen_width, screen_height))
        screen.blit(scaled_surface, (0, 0))

        # Draw XP orbs
        for orb in xporbs:
            orb.draw(screen, offset_x, offset_y, CAMERA_ZOOM)

        # Draw enemies (now includes health bar drawing)
        enemy_manager.draw(screen, offset_x, offset_y, CAMERA_ZOOM)

        # Draw player
        player_screen_x = (player.x - offset_x) * CAMERA_ZOOM
        player_screen_y = (player.y - offset_y) * CAMERA_ZOOM
        player.draw_scaled(screen, player_screen_x, player_screen_y, CAMERA_ZOOM)

        # Draw projectiles
        for proj in player.projectiles:
            # Call proj.draw, which handles offset and zoom correctly
            proj.draw(screen, offset_x, offset_y, CAMERA_ZOOM)


        # Draw XP bar
        bar_width, bar_height = 200, 20
        pygame.draw.rect(screen, (100, 100, 100), (10, 10, bar_width, bar_height))
        fill_width = int(bar_width * player.current_xp / player.next_level_xp)
        pygame.draw.rect(screen, (0, 255, 0), (10, 10, fill_width, bar_height))

        # Draw level above player
        level_text = font.render(f"LEVEL {player.level}", True, (255, 255, 255))
        screen.blit(level_text, (player_screen_x - 20, player_screen_y - 30))

        # Draw upgrade menu if active
        upgrade_manager.draw(screen)

        pygame.display.flip()
        clock.tick(settings.FPS)

    pygame.quit()


if __name__ == "__main__":
    main()