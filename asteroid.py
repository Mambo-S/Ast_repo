import random
import pygame
from circleshape import *
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rotation_angle = random.uniform(20, 50)
            new_vector_0 = self.velocity.rotate(rotation_angle)
            new_vector_1 = self.velocity.rotate(-rotation_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            split_ast_0 = Asteroid(self.position.x, self.position.y, new_radius)
            split_ast_1 = Asteroid(self.position.x, self.position.y, new_radius)
            split_ast_0.velocity = new_vector_0 * 1.2
            split_ast_1.velocity = new_vector_1 * 1.2
