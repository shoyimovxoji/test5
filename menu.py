"""Главное меню: Играть, Настройки, Выйти. Вызывается из start.py."""
import json

import pygame

from main import SCREEN_H, SCREEN_W

SETTINGS_FILE = "settings.json"
CONTROLS = [
    "WASD: ходить    E: разговор",
    "F: удар    R: обыск    Q: оружие",
    "I: инвентарь    M: карта",
    "Пробел: рыбалка",
]

settings = {"fullscreen": False}
original_set_mode = pygame.display.set_mode


def load_settings():
    try:
        with open(SETTINGS_FILE, encoding="utf-8") as file:
            settings["fullscreen"] = bool(json.load(file).get("fullscreen", False))
    except (OSError, ValueError, AttributeError):
        pass  # файла нет или он повреждён: настройки по умолчанию


def save_settings():
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
            json.dump(settings, file)
    except OSError as error:
        print(f"Не удалось сохранить настройки: {error}")


def set_mode(size, *args, **kwargs):
    """Игра тоже открывает окно, поэтому режим экрана подставляем здесь."""
    flags = pygame.SCALED
    if settings["fullscreen"]:
        flags |= pygame.FULLSCREEN
    return original_set_mode(size, flags)


def open_window():
    pygame.display.quit()  # чистое переключение оконный/полный экран
    pygame.display.init()
    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
    pygame.display.set_caption("Деревня")
    return screen


def draw_button(screen, font, rect, text):
    hover = rect.collidepoint(pygame.mouse.get_pos())
    color = (150, 105, 60) if hover else (100, 70, 45)
    pygame.draw.rect(screen, color, rect, border_radius=12)
    pygame.draw.rect(screen, (210, 170, 90), rect, 4, border_radius=12)
    image = font.render(text, True, (255, 240, 210))
    screen.blit(image, image.get_rect(center=rect.center))


def draw_text(screen, font, text, y, color=(255, 230, 170)):
    image = font.render(text, True, color)
    screen.blit(image, image.get_rect(center=(SCREEN_W // 2, y)))


def run_menu():
    """True: начать игру, False: выйти."""
    pygame.init()
    load_settings()
    pygame.display.set_mode = set_mode
    screen = open_window()
    clock = pygame.time.Clock()
    title = pygame.font.SysFont("arial", 64, bold=True)
    font = pygame.font.SysFont("arial", 28, bold=True)
    page = "main"

    while True:
        buttons = [pygame.Rect(0, 0, 360, 64) for _ in range(3)]
        for i, rect in enumerate(buttons):
            rect.center = (SCREEN_W // 2, 260 + i * 90)
        back = buttons[2].move(0, 70)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                page = "main"
            if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
                continue
            if page == "main":
                if buttons[0].collidepoint(event.pos):
                    return True
                if buttons[1].collidepoint(event.pos):
                    page = "settings"
                elif buttons[2].collidepoint(event.pos):
                    return False
            elif buttons[0].collidepoint(event.pos):
                settings["fullscreen"] = not settings["fullscreen"]
                save_settings()
                screen = open_window()
            elif back.collidepoint(event.pos):
                page = "main"

        screen.fill((28, 48, 40))
        if page == "main":
            draw_text(screen, title, "Деревня", 130)
            for rect, text in zip(buttons, ("Играть", "Настройки", "Выйти")):
                draw_button(screen, font, rect, text)
        else:
            draw_text(screen, title, "Настройки", 130)
            mode = "вкл" if settings["fullscreen"] else "выкл"
            draw_button(screen, font, buttons[0], f"Полный экран: {mode}")
            for i, line in enumerate(CONTROLS):
                draw_text(screen, font, line, 340 + i * 36)
            draw_button(screen, font, back, "Назад")

        pygame.display.flip()
        clock.tick(60)
