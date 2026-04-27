import pygame
import random
from config import *

class Enemy:
    def __init__(self, image):
        self.image = pygame.transform.scale(image, (50, 40))
        self.x = random.randint(0, WIDTH - 50)
        self.y = 0
        self.dx = random.choice([-2, -1, 1, 2])
        self.dy = random.uniform(ENEMY_SPEED_MIN, ENEMY_SPEED_MAX)

    def update(self):
        self.x += self.dx
        self.y += self.dy

        if self.x <= 0 or self.x >= WIDTH - 50:
            self.dx *= -1

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def off_screen(self):
        return self.y > HEIGHT