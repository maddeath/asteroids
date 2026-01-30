import pygame, circleshape, constants

class Shot(circleshape.CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.SHOT_RADIUS)
        self.color = "red"


    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, constants.LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt