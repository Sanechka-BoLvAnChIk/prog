import pygame
import time
from settings import WIDTH, HEIGHT, FPS
from store import get_ball_skin, get_paddle_skin


class Paddle:
    def __init__(self, x, is_left=True):
        self.is_left = is_left
        self.apply_skin()
        self.x = x
        self.y = HEIGHT // 2 - self.height // 2
        self.speed = int(HEIGHT * 0.8 / FPS)

    def apply_skin(self):
        skin = get_paddle_skin()
        self.color = skin["color"]
        self.width = skin["width"]
        self.height = int(HEIGHT * skin["height_factor"])

    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)

    def move(self, dy):
        self.y += dy
        if self.y < 0:
            self.y = 0
        if self.y + self.height > HEIGHT:
            self.y = HEIGHT - self.height

    def update_skin_runtime(self):
        old_center = self.rect().centery
        self.apply_skin()
        self.y = old_center - self.height // 2

    def draw(self, surf):
        pygame.draw.rect(surf, self.color, self.rect())


class Ball:
    def __init__(self):
        self.reset(first=True)

    def apply_skin(self):
        skin = get_ball_skin()
        self.color = skin["color"]
        self.radius = skin["radius"]

    def reset(self, first=False):
        self.apply_skin()
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.base_speed = int(min(WIDTH, HEIGHT) * 0.0035)
        self.speed = self.base_speed * (1.5 if not first else 1.0)
        self.vx = self.speed if (time.time() % 2 > 1) else -self.speed
        self.vy = self.speed * (-1 if (time.time() * 3) % 2 > 1 else 1)

    def rect(self):
        return pygame.Rect(int(self.x - self.radius), int(self.y - self.radius),
                           self.radius * 2, self.radius * 2)

    def update(self):
        self.x += self.vx
        self.y += self.vy

        if self.y - self.radius <= 0:
            self.y = self.radius
            self.vy *= -1
        elif self.y + self.radius >= HEIGHT:
            self.y = HEIGHT - self.radius
            self.vy *= -1

    def bounce_from_paddle(self, paddle_rect):
        if self.rect().colliderect(paddle_rect):
            if self.vx < 0:
                self.x = paddle_rect.right + self.radius
            else:
                self.x = paddle_rect.left - self.radius
            self.vx *= -1
            # ускорение
            self.speed *= 1.05
            max_speed = self.base_speed * 4.0
            self.speed = min(self.speed, max_speed)
            signx = 1 if self.vx > 0 else -1
            signy = 1 if self.vy > 0 else -1
            self.vx = signx * self.speed
            self.vy = signy * self.speed
            return True
        return False

    def draw(self, surf):
        pygame.draw.circle(surf, self.color, (int(self.x), int(self.y)), self.radius)
