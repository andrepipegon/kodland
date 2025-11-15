import pygame
import sys
import constants
import random
from character import Character
from world import World
from enemy import Enemy
from enemy import c_enemies
from menus import main_menu, game_over

pygame.init()
screen = pygame.display.set_mode((constants.WIDTH, constants.HEIGHT))
pygame.display.set_caption("Escape por los aires")

font = pygame.font.SysFont("ComicSans", 40)

#Esperar a que el jugador presione ENTER o ESC en el menú.
def wait_for_key_start(): 
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return "start"
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


#Espera a presionar R o ESC en Game Over.
def wait_for_key_restart():

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return "restart"
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

pygame.mixer.music.load('assets/music.mp3')
pygame.mixer.music.set_volume(0.2)

#Loop principal del juego.
def game_loop():
    
    clock = pygame.time.Clock()

    world = World(constants.WIDTH, constants.HEIGHT)
    character = Character(constants.WIDTH // 2, constants.HEIGHT // 2)
    enemies = c_enemies(20)

    lifes = 3
    running = True
    pygame.mixer.music.play(-1, 0.0)

    while running:

        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Movimiento del jugador
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            character.move(-5, 0)
        if keys[pygame.K_RIGHT]:
            character.move(5, 0)
        if keys[pygame.K_UP]:
            character.move(0, -5)
        if keys[pygame.K_DOWN]:
            character.move(0, 5)

        # Enemigos
        for enemy in enemies[:]:
            enemy.move()

            if enemy.rect.colliderect(character.rect):
                lifes -= 1
                enemies.remove(enemy)

                # Reponer enemigo
                new_enemy = Enemy(
                    random.randint(0, constants.WIDTH - 30),
                    random.randint(-150, -50)
                )
                enemies.append(new_enemy)

                if lifes <= 0:
                    return "game_over"

        # Dibujos
        world.draw(screen)
        lifes_text = font.render(f"Vidas: {lifes}", True, constants.BLACK)
        

        for enemy in enemies:
            enemy.draw(screen)

        screen.blit(lifes_text, (10, 10))

        character.draw(screen)

        pygame.display.flip()
        clock.tick(constants.FPS)


def main():
    while True:

        # MENÚ PRINCIPAL
        main_menu(screen)
        action = wait_for_key_start()

        if action == "start":
            while True:
                result = game_loop()

                if result == "game_over":
                    game_over(screen)
                    restart = wait_for_key_restart()

                    if restart == "restart":
                        continue  # reinicia el juego SIN volver al menú
                    else:
                        break



if __name__ == "__main__":
    main()
