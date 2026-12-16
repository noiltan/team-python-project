# Student Management System

## Описание и цели
Командный консольный Python-проект для управления данными о студентах, оценки успеваемости и демонстрации полного цикла командной разработки: от работы с GitHub Issues и ветками до автоматических тестов, CI в GitHub Actions, релиза и сопровождения.

## Основные функции
- Добавление студентов с проверкой имени и оценок.
- Просмотр списка студентов и формирование отчёта об успеваемости.
- Поиск студента по ID / имени, фильтрация и сортировка по среднему баллу.
- Удаление студента.
- Обработка некорректного ввода без аварийного завершения.

## Используемые технологии
- Python 3.12 (локально также поддерживается Python 3.11+)
- pytest
- Ruff
- Git и GitHub
- GitHub Actions

## Установка
```bash
git clone [https://github.com/noiltan/team-python-project.git](https://github.com/noiltan/team-python-project.git)
cd team-python-project
pip install -r requirements.txt
```

## Запуск
```bash
python app.py
```

## Тестирование
```bash
pytest -v
```

## Проверка кода
```bash
ruff check .
```

## CI/CD
Workflow **Team Python Project CI** (`.github/workflows/ci.yml`) запускается на `ubuntu-latest` с Python `3.12` при `push` и `pull_request` в ветку `main`: устанавливает зависимости из `requirements.txt`, выполняет `ruff check .` и запускает `pytest -v`.

## Структура проекта
- `app.py` - консольный интерфейс и сценарии работы приложения.
- `student.py` - модель `Student` и вычисление среднего балла.
- `student_service.py` - логика добавления, поиска, удаления, фильтрации, сортировки и отчётов.
- `tests/test_student_service.py` - автоматизированные тесты на `pytest`.
- `requirements.txt` - зависимости проекта (`pytest`, `ruff`).
- `.github/workflows/ci.yml` - конфигурация CI в GitHub Actions.
- `README.md` - документация проекта.

## Команда проекта
- Участник 1 (`noiltan`) - Team Lead + Developer.
- Участник 2 - Developer.
- Участник 3 - Developer + QA.
- Участник 4 (`max-12390`) - DevOps + Documentation.

## Release
Версия `v1.0.0` публикуется в разделе Releases репозитория: https://github.com/noiltan/team-python-project/releases/tag/v1.0.0
