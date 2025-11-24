import pygame
from settings import FONT_SMALL, FONT_MED, FONT_BIG, WIDTH, HEIGHT, YELLOW, WHITE, GRAY
from store import get_scene_skin
from save_system import SAVE


def draw_text_center(surf, text, font, color, x, y):
    img = font.render(text, True, color)
    rect = img.get_rect(center=(x, y))
    surf.blit(img, rect)


def draw_text_left(surf, text, font, color, x, y):
    img = font.render(text, True, color)
    rect = img.get_rect(topleft=(x, y))
    surf.blit(img, rect)


def draw_main_menu(screen):
    scene = get_scene_skin()
    screen.fill(scene["bg_color"])
    draw_text_center(screen, "PONG CUSTOM", FONT_BIG, scene["mid_color"], WIDTH // 2, HEIGHT // 4)

    coins = SAVE.get("coins", 0) if SAVE else 0
    draw_text_left(screen, f"Монеты: {coins}", FONT_SMALL, YELLOW, 20, 20)

    total_time = int(SAVE.get("total_bot_time", 0)) if SAVE else 0
    best_session = int(SAVE.get("best_bot_session", 0)) if SAVE else 0

    draw_text_left(screen, f"Время с ботом всего: {total_time} c", FONT_SMALL, WHITE, 20, 50)
    draw_text_left(screen, f"Лучшая сессия: {best_session} c", FONT_SMALL, WHITE, 20, 80)



def draw_pause_overlay(screen):
    scene = get_scene_skin()
    draw_text_center(screen, "ПАУЗА", FONT_BIG, scene["mid_color"], WIDTH // 2, HEIGHT // 3)
    draw_text_center(screen, "Enter - продолжить, Esc - в меню",
                     FONT_MED, WHITE, WIDTH // 2, HEIGHT // 2)
