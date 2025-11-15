import pygame
import constants

def main_menu(screen):
    screen.fill(constants.BLACK)
    font = pygame.font.SysFont("ComicSans", 40)
    text = font.render("¡Bienvenido a Escape Volador!", True, constants.WHITE)
    screen.blit(text, (400 - text.get_width() // 2, 150))
    game_text = font.render("Presione ENTER para INCIAR EL JUEGO", True, constants.WHITE)
    screen.blit(game_text, (400 - game_text.get_width() // 2, 250))
    esc_text = font.render("Presione ESC para SALIR DEL JUEGO", True, constants.WHITE)
    screen.blit(esc_text, (400 - esc_text.get_width() // 2, 350))
    pygame.display.update()

def game_over(screen):
    screen.fill(constants.BLACK)
    font = pygame.font.SysFont("ComicSans", 40)
    text = font.render("¡FIN DEL JUEGO!", True, constants.RED)
    screen.blit(text, (400 - text.get_width() // 2, 150))
    text_reset = font.render("Presione R para REINICIAR EL NIVEL", True, constants.WHITE)
    screen.blit(text_reset, (400 - text_reset.get_width() // 2, 250))
    esc_text = font.render("Presione ESC para SALIR DEL JUEGO", True, constants.WHITE)
    screen.blit(esc_text, (400 - esc_text.get_width() // 2, 350))
    pygame.display.update()
