import pygame
import constants
class Character:
    def __init__(self, x, y):
        # Cargar imagen
        self.image = pygame.image.load("assets/character.png").convert_alpha()

        # Escalar 
        self.image = pygame.transform.scale(self.image, (50, 50))

        # Posición
        self.rect = self.image.get_rect()
        self.rect.center = (x, 500)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def move(self, dx, dy):
        self.rect.x += dx
        self.rect.y += dy

        # Límites de pantalla
        self.rect.x = max(0, min(self.rect.x, constants.WIDTH - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, constants.HEIGHT - self.rect.height))