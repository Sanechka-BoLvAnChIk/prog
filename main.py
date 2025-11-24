import pygame
from settings import WIDTH, HEIGHT
from game import (
    main_menu,
    GameState,
    play_vs_bot,
    play_vs_player,
    shop_menu,
    customize_menu,
)
import save_system  # импортируем весь модуль целиком


def main():
    save_system.load_save()  # загружаем сохранение, инициализируем save_system.SAVE
    if save_system.SAVE is None:
        print("Ошибка: сохранение не загружено")
        return

    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)

    running = True
    while running:
        state = main_menu(screen)
        if state == GameState.EXIT:
            running = False
        elif state == GameState.PLAY_VS_PLAYER:
            play_vs_player(screen)
        elif state == GameState.PLAY_VS_BOT:
            play_vs_bot(screen)
        elif state == GameState.SHOP:
            shop_menu(screen)
        elif state == GameState.CUSTOMIZE:
            customize_menu(screen)

    pygame.quit()


if __name__ == "__main__":
    main()
