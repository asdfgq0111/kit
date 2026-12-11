# my-first-project — учебный проект курса

Практикум «Git + GitHub в VS Code без командной строки»: всё делается
кнопками Source Control, вкладками Issues и Projects на GitHub.

## Файлы
| Файл | Что это | Модуль курса |
|---|---|---|
| hello.py | Приветствия: greet, goodbye, счётчик символов | 2, 3, 4, 6 |
| ai_test.py | Упражнение по AI-автодополнению и docstring | 7 |
| guess_number.py | Финальный проект — игра «Угадай число» | 8 |
| test_hello.py | Тесты hello.py | 5, 8 |
| test_guess_number.py | Тесты финального проекта | 8 |
| practice/conflict/ | Материалы для упражнения с конфликтом | 3 |
| github/ | Тексты issues, PR и заметки к релизу v1.0 | 4–8 |

## Запуск
- Игра: кнопка ▶ у guess_number.py.
- Тесты: python -m unittest discover -v.

## Рабочий цикл (повторяйте для каждой задачи)
issue → Create new branch → код → Commit (✓) → Publish Branch →
PR на GitHub → ревью → Merge pull request → Sync Changes на main.
## Примеры вызова функций

```python
from hello import greet, goodbye, count_characters

print(greet("Мир"))
print(goodbye("Мир"))
print(count_characters("Git и GitHub"))
```
