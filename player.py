import pygame
from config import *

class Player:
    def __init__(self, image):
        self.image = pygame.transform.scale(image, (60, 40))
        self.x = WIDTH // 2
        self.y = 500

    def move(self, keys):
        if keys[pygame.K_LEFT]:
            self.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            self.x += PLAYER_SPEED

        self.x = max(0, min(WIDTH - 60, self.x))

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))