"""Финальный проект: игра «Угадай число» (модуль 8).

Запуск: кнопка ▶ Run Python File в правом верхнем углу VS Code
или команда python guess_number.py.
"""

import random

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7


def ask_number(prompt: str) -> int:
    """Запрашивает целое число и повторяет вопрос при ошибке ввода."""
    while True:
        raw = input(prompt).strip()
        if raw.lstrip("-").isdigit():
            return int(raw)
        print("Введите целое число, например 42")


def play() -> None:
    """Основной цикл игры."""
    secret = random.randint(MIN_NUMBER, MAX_NUMBER)
    print(f"Я загадал число от {MIN_NUMBER} до {MAX_NUMBER}. У вас {MAX_ATTEMPTS} попыток!")
    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = ask_number(f"Попытка {attempt} из {MAX_ATTEMPTS}. Ваше число: ")
        if guess < secret:
            print("Больше!")
        elif guess > secret:
            print("Меньше!")
        else:
            print(f"Верно! Число {secret} угадано за {attempt} попыток.")
            return
    print(f"Попытки закончились. Я загадал {secret}.")


if __name__ == "__main__":
    play()
