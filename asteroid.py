import pygame
from pygame.transform import rotate; from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH; from circleshape import CircleShape
from logger import log_event; import random
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
    def split(self) -> list["Asteroid"]:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return []
        else:
            log_event("asteroid_split")
            asteroid_velocity = self.velocity.rotate(random.uniform(20, 50))
            asteroid1 = Asteroid(self.position.x, self.position.y, self.radius / 2)
            asteroid1.velocity = asteroid_velocity * 1.2
            asteroid2 = Asteroid(self.position.x, self.position.y, self.radius / 2)
            asteroid2.velocity = self.velocity.rotate(random.uniform(-20, -50))
            asteroid2.velocity = asteroid_velocity * 1.2
            return [asteroid1, asteroid2]

