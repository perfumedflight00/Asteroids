import pygame


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass
    
    def collides_with(self, other) -> bool:
        # 1. Berechne den Abstand zwischen self.position und other.position
        # 2. Prüfe, ob dieser Abstand <= (self.radius + other.radius) ist
        # 3. Gib True zurück, wenn ja, sonst False
        if self.position.distance_to(other.position) <= (self.radius + other.radius):
            return True
        else:
            return False    
        