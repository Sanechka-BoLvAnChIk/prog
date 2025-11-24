import time
import pygame
from enum import Enum, auto

from settings import WIDTH, HEIGHT, FPS, CLOCK, FONT_BIG, FONT_MED, FONT_SMALL, WHITE, YELLOW, GRAY
from entities import Paddle, Ball
from store import get_scene_skin, SCENE_SKINS, BALL_SKINS, PADDLE_SKINS
from save_system import SAVE, save_save
from ui import draw_text_center, draw_text_left, draw_pause_overlay


class GameState(Enum):
    MAIN_MENU = auto()
    PLAY_VS_BOT = auto()
    PLAY_VS_PLAYER = auto()
    SHOP = auto()
    CUSTOMIZE = auto()
    EXIT = auto()


class ShopCategory(Enum):
    SCENE = auto()
    BALL = auto()
    PADDLE = auto()


def pause_menu(screen):
    selected = 0
    options = ["Продолжить", "В главное меню"]

    while True:
        draw_pause_overlay(screen)

        for i, text in enumerate(options):
            color = YELLOW if i == selected else WHITE
            draw_text_center(screen, text, FONT_MED, color, WIDTH // 2,
                             HEIGHT // 2 + 60 + i * 40)

        pygame.display.flip()
        CLOCK.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "menu"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "continue"
                if event.key in (pygame.K_UP, pygame.K_w):
                    selected = (selected - 1) % len(options)
                if event.key in (pygame.K_DOWN, pygame.K_s):
                    selected = (selected + 1) % len(options)
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if selected == 0:
                        return "continue"
                    else:
                        return "menu"


def main_menu(screen):
    options = [
        ("Играть против бота", GameState.PLAY_VS_BOT),
        ("Играть вдвоём", GameState.PLAY_VS_PLAYER),
        ("Магазин", GameState.SHOP),
        ("Кастомизация", GameState.CUSTOMIZE),
        ("Выход", GameState.EXIT),
    ]
    selected = 0

    while True:
        from ui import draw_main_menu
        scene = get_scene_skin()
        draw_main_menu(screen)

        for i, (text, state) in enumerate(options):
            color = YELLOW if i == selected else WHITE
            draw_text_center(screen, text, FONT_MED, color, WIDTH // 2,
                             HEIGHT // 3 + 60 * i)

        pygame.display.flip()
        CLOCK.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return GameState.EXIT
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return GameState.EXIT
                if event.key in (pygame.K_UP, pygame.K_w):
                    selected = (selected - 1) % len(options)
                if event.key in (pygame.K_DOWN, pygame.K_s):
                    selected = (selected + 1) % len(options)
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return options[selected][1]


def bot_ai_update(bot_paddle, ball):
    target_y = ball.y - bot_paddle.height / 2
    if bot_paddle.y < target_y:
        bot_paddle.move(bot_paddle.speed * 0.9)
    elif bot_paddle.y > target_y:
        bot_paddle.move(-bot_paddle.speed * 0.9)


def play_vs_player(screen):
    left = Paddle(x=WIDTH * 0.05, is_left=True)
    right = Paddle(x=WIDTH * 0.95, is_left=False)
    ball = Ball()

    score_left = 0
    score_right = 0

    running = True
    while running:
        scene = get_scene_skin()
        screen.fill(scene["bg_color"])
        pygame.draw.line(screen, scene["mid_color"],
                         (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    res = pause_menu(screen)
                    if res == "menu":
                        return

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            left.move(-left.speed)
        if keys[pygame.K_s]:
            left.move(left.speed)

        if keys[pygame.K_UP]:
            right.move(-right.speed)
        if keys[pygame.K_DOWN]:
            right.move(right.speed)

        ball.update()
        ball.bounce_from_paddle(left.rect())
        ball.bounce_from_paddle(right.rect())

        if ball.x < 0:
            score_right += 1
            ball.reset()
        elif ball.x > WIDTH:
            score_left += 1
            ball.reset()

        left.draw(screen)
        right.draw(screen)
        ball.draw(screen)

        draw_text_center(screen, str(score_left), FONT_BIG, WHITE, WIDTH // 4, 40)
        draw_text_center(screen, str(score_right), FONT_BIG, WHITE, WIDTH * 3 // 4, 40)

        pygame.display.flip()
        CLOCK.tick(FPS)


def play_vs_bot(screen):
    from save_system import SAVE, save_save

    left = Paddle(x=WIDTH * 0.05, is_left=True)
    right = Paddle(x=WIDTH * 0.95, is_left=False)
    ball = Ball()

    coins_earned = 0
    session_start = time.time()

    running = True
    while running:
        scene = get_scene_skin()
        screen.fill(scene["bg_color"])
        pygame.draw.line(screen, scene["mid_color"],
                         (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 2)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    res = pause_menu(screen)
                    if res == "menu":
                        running = False
                        break

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            left.move(-left.speed)
        if keys[pygame.K_s]:
            left.move(left.speed)

        bot_ai_update(right, ball)

        ball.update()

        if ball.bounce_from_paddle(left.rect()):
            coins_earned += 1
        ball.bounce_from_paddle(right.rect())

        if ball.x < 0 or ball.x > WIDTH:
            ball.reset()

        left.draw(screen)
        right.draw(screen)
        ball.draw(screen)

        session_time = time.time() - session_start
        draw_text_left(screen, f"Монеты: {SAVE['coins']} (+{coins_earned})",
                       FONT_SMALL, YELLOW, 20, 20)
        draw_text_left(screen, f"Сессия: {int(session_time)} c",
                       FONT_SMALL, WHITE, 20, 50)
        draw_text_left(screen, f"Всего с ботом: {int(SAVE['total_bot_time'])} c",
                       FONT_SMALL, WHITE, 20, 80)

        pygame.display.flip()
        CLOCK.tick(FPS)

    session_time = time.time() - session_start
    SAVE["coins"] += coins_earned
    SAVE["total_bot_time"] += session_time
    SAVE["best_bot_session"] = max(SAVE["best_bot_session"], session_time)
    save_save()


def shop_menu(screen):
    from save_system import SAVE, save_save

    current_category = ShopCategory.SCENE
    index = 0

    def current_list_and_dict():
        if current_category == ShopCategory.SCENE:
            return list(SCENE_SKINS.keys()), SCENE_SKINS, "scene"
        if current_category == ShopCategory.BALL:
            return list(BALL_SKINS.keys()), BALL_SKINS, "ball"
        return list(PADDLE_SKINS.keys()), PADDLE_SKINS, "paddle"

    while True:
        scene = get_scene_skin()
        screen.fill(scene["bg_color"])

        draw_text_center(screen, "МАГАЗИН", FONT_BIG, scene["mid_color"], WIDTH // 2, HEIGHT // 8)

        cats = ["Сцена", "Мяч", "Ракетки"]
        cat_order = [ShopCategory.SCENE, ShopCategory.BALL, ShopCategory.PADDLE]
        for i, cat in enumerate(cat_order):
            name = cats[i]
            color = YELLOW if cat == current_category else WHITE
            draw_text_center(screen, name, FONT_MED, color,
                             WIDTH // 2 + (i - 1) * 220, HEIGHT // 4)

        keys_list, dict_skins, save_key = current_list_and_dict()
        if index >= len(keys_list):
            index = 0
        skin_id = keys_list[index]
        skin = dict_skins[skin_id]

        owned = skin_id in SAVE["owned_skins"][save_key]
        selected = SAVE["selected_skins"][save_key] == skin_id

        draw_text_center(screen, skin["name"], FONT_BIG, WHITE, WIDTH // 2, HEIGHT // 2 - 40)
        draw_text_center(screen, f"Цена: {skin['price']} монет", FONT_MED, YELLOW, WIDTH // 2, HEIGHT // 2 + 10)

        status_text = "Уже куплено" if owned else "Не куплено"
        if selected:
            status_text += " (выбрано)"
        draw_text_center(screen, status_text, FONT_MED, WHITE, WIDTH // 2, HEIGHT // 2 + 60)

        draw_text_center(screen, "← / → - листать, ↑/↓ - категория", FONT_SMALL, GRAY,
                         WIDTH // 2, HEIGHT - 120)
        draw_text_center(screen, "Enter - купить/выбрать, Esc - назад", FONT_SMALL, GRAY,
                         WIDTH // 2, HEIGHT - 90)

        draw_text_left(screen, f"Монеты: {SAVE['coins']}", FONT_SMALL, YELLOW, 20, 20)

        pygame.display.flip()
        CLOCK.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    save_save()
                    return
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    index = (index - 1) % len(keys_list)
                if event.key in (pygame.K_RIGHT, pygame.K_d):
                    index = (index + 1) % len(keys_list)
                if event.key in (pygame.K_UP, pygame.K_w):
                    if current_category == ShopCategory.SCENE:
                        current_category = ShopCategory.BALL
                    elif current_category == ShopCategory.BALL:
                        current_category = ShopCategory.PADDLE
                    else:
                        current_category = ShopCategory.SCENE
                    index = 0
                if event.key in (pygame.K_DOWN, pygame.K_s):
                    if current_category == ShopCategory.SCENE:
                        current_category = ShopCategory.PADDLE
                    elif current_category == ShopCategory.PADDLE:
                        current_category = ShopCategory.BALL
                    else:
                        current_category = ShopCategory.SCENE
                    index = 0
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    owned = skin_id in SAVE["owned_skins"][save_key]
                    if not owned:
                        if SAVE["coins"] >= skin["price"]:
                            SAVE["coins"] -= skin["price"]
                            SAVE["owned_skins"][save_key].append(skin_id)
                            SAVE["selected_skins"][save_key] = skin_id
                            save_save()
                        else:
                            pass
                    else:
                        SAVE["selected_skins"][save_key] = skin_id
                        save_save()


def customize_menu(screen):
    from save_system import SAVE, save_save

    category = ShopCategory.SCENE
    idx = 0

    def owned_list_and_key():
        if category == ShopCategory.SCENE:
            return SAVE["owned_skins"]["scene"], "scene"
        if category == ShopCategory.BALL:
            return SAVE["owned_skins"]["ball"], "ball"
        return SAVE["owned_skins"]["paddle"], "paddle"

    while True:
        scene = get_scene_skin()
        screen.fill(scene["bg_color"])

        draw_text_center(screen, "КАСТОМИЗАЦИЯ", FONT_BIG, scene["mid_color"], WIDTH // 2, HEIGHT // 8)

        cats = ["Сцена", "Мяч", "Ракетки"]
        cat_order = [ShopCategory.SCENE, ShopCategory.BALL, ShopCategory.PADDLE]
        for i, cat in enumerate(cat_order):
            color = YELLOW if cat == category else WHITE
            draw_text_center(screen, cats[i], FONT_MED, color,
                             WIDTH // 2 + (i - 1) * 220, HEIGHT // 4)

        owned_ids, save_key = owned_list_and_key()
        if not owned_ids:
            draw_text_center(screen, "Нет доступных скинов", FONT_MED, WHITE, WIDTH // 2, HEIGHT // 2)
        else:
            idx %= len(owned_ids)
            sid = owned_ids[idx]
            if save_key == "scene":
                skin = SCENE_SKINS[sid]
            elif save_key == "ball":
                skin = BALL_SKINS[sid]
            else:
                skin = PADDLE_SKINS[sid]

            draw_text_center(screen, skin["name"], FONT_BIG, WHITE, WIDTH // 2, HEIGHT // 2 - 20)
            selected = SAVE["selected_skins"][save_key] == sid
            draw_text_center(screen, "Выбрано" if selected else "Не выбрано",
                             FONT_MED, YELLOW if selected else WHITE, WIDTH // 2, HEIGHT // 2 + 40)

        draw_text_center(screen, "← / → - листать, ↑/↓ - категория", FONT_SMALL, GRAY,
                         WIDTH // 2, HEIGHT - 120)
        draw_text_center(screen, "Enter - применить, Esc - назад", FONT_SMALL, GRAY,
                         WIDTH // 2, HEIGHT - 90)

        pygame.display.flip()
        CLOCK.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    save_save()
                    return
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    if owned_ids:
                        idx = (idx - 1) % len(owned_ids)
                if event.key in (pygame.K_RIGHT, pygame.K_d):
                    if owned_ids:
                        idx = (idx + 1) % len(owned_ids)
                if event.key in (pygame.K_UP, pygame.K_w):
                    if category == ShopCategory.SCENE:
                        category = ShopCategory.BALL
                    elif category == ShopCategory.BALL:
                        category = ShopCategory.PADDLE
                    else:
                        category = ShopCategory.SCENE
                    idx = 0
                if event.key in (pygame.K_DOWN, pygame.K_s):
                    if category == ShopCategory.SCENE:
                        category = ShopCategory.PADDLE
                    elif category == ShopCategory.PADDLE:
                        category = ShopCategory.BALL
                    else:
                        category = ShopCategory.SCENE
                    idx = 0
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if owned_ids:
                        sid = owned_ids[idx]
                        SAVE["selected_skins"][save_key] = sid
                        save_save()
