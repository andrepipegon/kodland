import pygame
import constants
import random
from pygame.locals import *



class Enemy:
    def __init__(self, x, y):
        # Cargar imagen
        self.image = pygame.image.load("assets/enemy.png").convert_alpha()

        # Escalar si deseas
        self.image = pygame.transform.scale(self.image, (30, 70))

        # Posición
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def move(self):
        self.rect.y += 5

        if self.rect.y > constants.HEIGHT:
            self.rect.x = random.randint(0, constants.WIDTH - self.rect.width)
            self.rect.y = random.randint(-150, -50)

    def draw(self, screen):
        screen.blit(self.image, self.rect)



def c_enemies(count):
    enemies = []
    for _ in range(count):
        x = random.randint(0, constants.WIDTH - 60)
        y = random.randint(-150, -50)
        enemy = Enemy(x, y)
        enemies.append(enemy)
    return enemies

