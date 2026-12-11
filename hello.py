"""Модуль с приветствиями для курса «Git + GitHub в VS Code».

История файла повторяет модули курса:
модуль 2 – print("Hello, Git!"), модуль 3 – greet(),
модуль 4 – goodbye(), модуль 6 – count_characters().
"""


def greet(name: str) -> str:
    """Возвращает приветствие для переданного имени."""
    return f"Привет, {name}! Добро пожаловать в Git."


def goodbye(name: str = "друг") -> str:
    """Возвращает прощание для переданного имени."""
    return f"Пока, {name}! Возвращайся ещё."


def count_characters(text: str) -> int:
    """Считает количество символов в строке, включая пробелы."""
    return len(text)


def welcome(name: str) -> str:
    """Новое приветствие для ветки feature/greeting."""
    return f"Привет, {name}! Добро пожаловать в Git."


if __name__ == "__main__":
    print("Hello, Git!")
    print(greet("Мир"))
    print(goodbye("Мир"))
    print(f"Символов в строке 'Git and GitHub': {count_characters('Git and GitHub')}")
