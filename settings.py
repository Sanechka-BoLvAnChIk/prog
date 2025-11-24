import pygame
import os
import json

pygame.init()

# ---------- базовые настройки ----------

SAVE_FILE = os.path.join(os.path.dirname(__file__), "save.json")

pygame.display.set_caption("Pong Custom")

info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h

FPS = 60
CLOCK = pygame.time.Clock()

# цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (60, 60, 60)
YELLOW = (255, 215, 0)
RED = (220, 50, 50)
GREEN = (0, 200, 0)
BLUE = (40, 120, 255)
CYAN = (0, 200, 200)
MAGENTA = (200, 0, 200)

FONT_SMALL = pygame.font.SysFont("consolas", 24)
FONT_MED = pygame.font.SysFont("consolas", 32)
FONT_BIG = pygame.font.SysFont("consolas", 48)

# ---------- данные по умолчанию ----------


def default_save_data():
    return {
        "coins": 0,
        "total_bot_time": 0.0,
        "best_bot_session": 0.0,
        "owned_skins": {
            "scene": ["default"],
            "ball": ["default"],
            "paddle": ["default"]
        },
        "selected_skins": {
            "scene": "default",
            "ball": "default",
            "paddle": "default"
        }
    }
