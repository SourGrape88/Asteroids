import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroids(CircleShape):

    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position = self.position + (self.velocity * dt)

    def split(self, radius: float):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            first_rock_vector = pygame.math.Vector2.rotate(self.velocity, random_angle)
            second_rock_vector = pygame.math.Vector2.rotate(self.velocity, -random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            rock_one = Asteroids(self.position.x, self.position.y, new_radius)
            rock_two = Asteroids(self.position.x, self.position.y, new_radius)
            rock_one.velocity = first_rock_vector * 1.2
            rock_two.velocity = second_rock_vector * 1.2
