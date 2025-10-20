# entities/power.py

class Power:
    def __init__(self, name, description, apply_func):
        """
        name: str, name of the power
        description: str, description of the power
        apply_func: function(player) -> applies the effect
        """
        self.name = name
        self.description = description
        self.apply_func = apply_func

    def apply(self, player):
        """Apply the power effect to the player."""
        self.apply_func(player)


# --- Example powers ---

def increase_speed(player):
    """Increase player's movement speed by 1."""
    player.speed += 1

def increase_projectile_damage(player):
    """Increase player's projectile damage by 1."""
    if not hasattr(player, "projectile_damage"):
        player.projectile_damage = 1
    else:
        player.projectile_damage += 1

def increase_shoot_rate(player):
    """Decrease shoot cooldown (fire faster)."""
    player.shoot_cooldown = max(50, player.shoot_cooldown - 50)

def increase_projectile_size(player):
    """Increase projectile radius by 1."""
    if not hasattr(player, "projectile_radius"):
        player.projectile_radius = 5
    else:
        player.projectile_radius += 1

def increase_max_health(player):
    """Increase player max health by 10."""
    if not hasattr(player, "max_health"):
        player.max_health = 100
        player.health = 100
    else:
        player.max_health += 10
        player.health += 10


# List of test powers
test_powers = [
    Power("Speed +1", "Increase movement speed by 1", increase_speed),
    Power("Damage +1", "Increase projectile damage by 1", increase_projectile_damage),
    Power("Fire Rate +50ms", "Shoot faster", increase_shoot_rate),
    Power("Projectile Size +1", "Increase projectile size", increase_projectile_size),
    Power("Max Health +10", "Increase max health by 10", increase_max_health),
]
