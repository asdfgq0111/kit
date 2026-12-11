"""Тесты для hello.py — задание «Написать тесты» (модуль 5).

Запуск: python -m unittest test_hello.py (или кнопкой ▶ в VS Code).
"""

import unittest

from hello import count_characters, goodbye, greet


class TestHello(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Аня"), "Привет, Аня!")

    def test_goodbye(self):
        self.assertEqual(goodbye("Аня"), "Пока, Аня! Возвращайся ещё.")

    def test_goodbye_default_name(self):
        self.assertEqual(goodbye(), "Пока, друг! Возвращайся ещё.")

    def test_count_characters(self):
        self.assertEqual(count_characters("Git"), 3)
        self.assertEqual(count_characters(""), 0)
        self.assertEqual(count_characters("Git и GitHub"), 12)

def test_count_characters_with_spaces(self):
    self.assertEqual(count_characters("a b"), 3)    


if __name__ == "__main__":
    unittest.main()
