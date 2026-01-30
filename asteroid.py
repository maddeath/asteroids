import pygame, circleshape, constants, random
from explosion import Explosion
from logger import log_event

screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.color = "white"


    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, constants.LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return 5
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
        new_asteroid_one = Asteroid(self.position[0], self.position[1], new_radius)
        new_asteroid_two = Asteroid(self.position[0], self.position[1], new_radius)
        new_asteroid_one.velocity = self.velocity.rotate(random_angle) * 1.2
        new_asteroid_two.velocity = self.velocity.rotate(random_angle) * -1.2
        return 1

    def explode(self):
        boom = Explosion(self.position[0], self.position[1], self.radius)
