import pygame
import constants
import shot
from circleshape import CircleShape

class Player(CircleShape):

    my_group = pygame.sprite.Group()
    
    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0  # <--- Neu: Der Timer startet bei 0

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)
    
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        if self.shoot_timer > 0:
            self.shoot_timer -= dt
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        self.move(dt)

    def move(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            forward = pygame.Vector2(0, 1).rotate(self.rotation)
            self.position += forward * constants.PLAYER_SPEED * dt
        elif keys[pygame.K_s]:
            forward = pygame.Vector2(0, 1).rotate(self.rotation)
            self.position -= forward * constants.PLAYER_SPEED * dt

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return
        self.shoot_timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
        # 1. Erstelle einen neuen Schuss an der aktuellen Position des Spielers
        new_shot = shot.Shot(self.position.x, self.position.y)
        # 2. Setze die Geschwindigkeit des Schusses
        # Wir starten mit einem Vektor (0, 1) -> nach unten
        # Dann rotieren wir ihn in die Richtung, in die der Spieler schaut
        # Und skalieren ihn mit der PLAYER_SHOOT_SPEED
        new_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * constants.PLAYER_SHOOT_SPEED