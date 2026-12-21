Шмаков Глеб Алексеевич, группа 220042-11, вариант 9, лабораторная №8

Тема: инструменты разработки Python — Poetry, flake8, pytest, CI и публикация пакета.

Средняя сложность:
1. Установить Poetry и создать проект: Poetry установлен через pip, проект создан со src-структурой (src/lab8_geometry), зависимости и метаданные описаны в pyproject.toml, зависимости зафиксированы в poetry.lock.
2. Настроить flake8: конфигурация в файле .flake8 (максимальная длина строки 100, исключения, per-file-ignores). Проверка проходит без ошибок: poetry run flake8 src tests.
3. Создать класс с property (src/lab8_geometry/rectangle.py): класс Rectangle использует property-сеттеры для валидации сторон (запрет отрицательных значений) и вычисляемые property area и perimeter. Класс покрыт тестами pytest (tests/test_rectangle.py, 6 тестов).

Повышенная сложность:
4. Настроить CI GitHub Actions (pytest): workflow .github/workflows/ci.yml — на каждый push/PR в main устанавливается Poetry, ставятся зависимости, запускаются flake8 и pytest на матрице Python 3.10–3.12.
5. Создать свой пакет и опубликовать на PyPI (TestPyPI): пакет shmakov-gleb-lab8 собран командой poetry build (sdist + wheel в dist/) и опубликован на TestPyPI: https://test.pypi.org/project/shmakov-gleb-lab8/
Проверена установка из TestPyPI в чистое окружение:
  pip install -i https://test.pypi.org/simple/ shmakov-gleb-lab8

Команды:
  poetry install            — установка зависимостей
  poetry run pytest -v      — запуск тестов
  poetry run flake8 src tests — проверка стиля
  poetry build              — сборка пакета
  poetry publish -r testpypi — публикация на TestPyPI
