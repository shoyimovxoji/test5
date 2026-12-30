"""Запуск всей игры: python start.py"""
import os
import sys
import traceback

FOLDER = os.path.dirname(os.path.abspath(__file__))
os.chdir(FOLDER)
sys.path.insert(0, FOLDER)

try:
    # порядок важен: каждый модуль надстраивается над предыдущими
    import fight      # noqa: F401  деревня и драка
    import effects    # noqa: F401  кровь, тела, кулак
    import inventory  # noqa: F401  инвентарь
    import fishing    # noqa: F401  квест с рыбалкой
    import game
    import menu

    if menu.run_menu():
        game.main()

except Exception:
    error = traceback.format_exc()
    print(error)
    with open("error.txt", "w", encoding="utf-8") as file:
        file.write(error)
    input("Игра упала. Ошибка в error.txt. Нажми Enter...")