"""Файл для задания 7.1: AI-автодополнение и docstring.

Начните печатать def calculate_average(numbers): — Copilot предложит
автодополнение, примите его клавишей Tab. Docstring ниже — пример того,
что должен сгенерировать AI после ввода трёх кавычек под функцией.
"""


def calculate_average(numbers):
    """Считает среднее арифметическое списка чисел.

    Args:
        numbers: список чисел (int или float).

    Returns:
        float: среднее арифметическое.

    Raises:
        ValueError: если список пуст.
    """
    if not numbers:
        raise ValueError("Список чисел пуст — среднее не определено")
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    print(calculate_average([2, 4, 6, 8]))
