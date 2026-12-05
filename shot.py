import pygame
from circleshape import CircleShape
from constants import *

class Shot(CircleShape):
    """A shot (bullet) that moves in a straight line."""

    def __init__(self, x: float, y: float) -> None:
        # Wir rufen den Konstruktor von CircleShape auf.
        # Der Radius ist SHOT_RADIUS aus der constants.py
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen: pygame.Surface) -> None:
        # Zeichnet den Schuss als weißen Kreis
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt: float) -> None:
        # Bewegt den Schuss basierend auf seiner Geschwindigkeit
        self.position += self.velocity * dt