import pygame
import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            surface=screen,
            color="white",
            center=self.position,
            radius=self.radius,
            width=LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rnd_angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        ast_1 = Asteroid(self.position[0], self.position[1], new_radius)
        new_vec_1 = self.velocity.rotate(rnd_angle)
        ast_1.velocity = new_vec_1 * 1.2

        ast_2 = Asteroid(self.position[0], self.position[1], new_radius)
        new_vec_2 = self.velocity.rotate(rnd_angle * -1)
        ast_2.velocity = new_vec_2 * 1.2
