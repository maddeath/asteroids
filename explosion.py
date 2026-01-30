import pygame, circleshape, constants, random
from logger import log_event


class Explosion(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius
        self.timer = constants.EXPLSION_TIME_LIMIT
        self.width = constants.LINE_WIDTH * 2
        
    def draw(self, screen):
        pygame.draw.line(screen, "orange", pygame.Vector2(self.position[0] + self.radius, self.position[1]), pygame.Vector2(self.position[0] - self.radius, self.position[1]), self.width)
        pygame.draw.line(screen, "orange", pygame.Vector2(self.position[0], self.position[1] + self.radius), pygame.Vector2(self.position[0], self.position[1] - self.radius), self.width)
        pygame.draw.line(screen, "orange", pygame.Vector2(self.position[0] + self.radius, self.position[1] + self.radius), pygame.Vector2(self.position[0] - self.radius, self.position[1] - self.radius), self.width)
        pygame.draw.line(screen, "orange", pygame.Vector2(self.position[0] - self.radius, self.position[1] + self.radius), pygame.Vector2(self.position[0] + self.radius, self.position[1] - self.radius), self.width)
    def update(self, dt):
        self.timer -= dt
        if self.timer <=0:
            self.kill()