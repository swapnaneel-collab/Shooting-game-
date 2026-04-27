import pygame
from config import *

class Bullet:
    def __init__(self, x, y, dx, dy, image):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.image = pygame.transform.scale(image, (10, 20))

    def update(self):
        self.x += self.dx
        self.y += self.dy

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def off_screen(self):
        return not (0 < self.x < WIDTH and self.y > 0)