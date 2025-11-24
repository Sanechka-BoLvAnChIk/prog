from settings import BLACK, GRAY, YELLOW, WHITE, RED, GREEN, BLUE, CYAN, MAGENTA
import save_system  # импорт модуля целиком


# ---------- определение скинов ----------


SCENE_SKINS = {
    "default": {"name": "Классика", "bg_color": BLACK, "mid_color": GRAY, "price": 0},
    "neon": {"name": "Неон", "bg_color": (5, 5, 30), "mid_color": CYAN, "price": 50},
    "sunset": {"name": "Закат", "bg_color": (60, 20, 30), "mid_color": YELLOW, "price": 75},
}


BALL_SKINS = {
    "default": {"name": "Белый мяч", "color": WHITE, "radius": 10, "price": 0},
    "redfast": {"name": "Красный", "color": RED, "radius": 10, "price": 40},
    "bigblue": {"name": "Большой синий", "color": BLUE, "radius": 14, "price": 80},
}


PADDLE_SKINS = {
    "default": {"name": "Стандарт", "color": WHITE, "width": 10, "height_factor": 0.18, "price": 0},
    "slim": {"name": "Тонкая", "color": GREEN, "width": 8, "height_factor": 0.22, "price": 60},
    "fat": {"name": "Толстая", "color": MAGENTA, "width": 14, "height_factor": 0.16, "price": 80},
}


def get_scene_skin():
    sid = save_system.SAVE["selected_skins"]["scene"]
    return SCENE_SKINS[sid]


def get_ball_skin():
    sid = save_system.SAVE["selected_skins"]["ball"]
    return BALL_SKINS[sid]


def get_paddle_skin():
    sid = save_system.SAVE["selected_skins"]["paddle"]
    return PADDLE_SKINS[sid]
