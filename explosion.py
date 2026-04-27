import pygame

class Explosion:
    def __init__(self, x, y, image):
        self.x = x
        self.y = y
        self.image = pygame.transform.scale(image, (50, 50))
        self.timer = 0

    def update(self):
        self.timer += 1

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def finished(self):
        return self.timer > 15