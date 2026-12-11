"""Тесты для финального проекта (модуль 8, пункт «написать тесты»)."""

import unittest
from unittest.mock import patch

import guess_number
from guess_number import ask_number


class TestAskNumber(unittest.TestCase):
    @patch("builtins.input", side_effect=["abc", "42"])
    def test_repeats_on_bad_input(self, _mock_input):
        self.assertEqual(ask_number("Число: "), 42)

    @patch("builtins.input", side_effect=["-7"])
    def test_accepts_negative_integers(self, _mock_input):
        self.assertEqual(ask_number("Число: "), -7)


class TestLimits(unittest.TestCase):
    def test_limits_are_valid(self):
        self.assertTrue(guess_number.MIN_NUMBER < guess_number.MAX_NUMBER)
        self.assertGreater(guess_number.MAX_ATTEMPTS, 0)


if __name__ == "__main__":
    unittest.main()
