# Habit Tracker

Курсовой проект: трекер полезных привычек с Telegram-ботом, Celery.

## Стек

- Python 3.14, Django 5.2, DRF
- Celery + Redis + Beat
- python-telegram-bot
- drf-spectacular (Swagger)

## CI/CD

Настроен GitHub Actions: тесты, линт, сборка Docker-образов, деплой на сервер.

## Запуск

```bash
poetry install
cp .env.template .env
python manage.py migrate
python manage.py runserver

# Worker (выполняет задачи)
celery -A config worker --loglevel=info -P gevent -c 1

# Beat (запускает задачи по расписанию)
celery -A config beat --loglevel=info

coverage run --source='.' manage.py test
coverage report

##  Локальный запуск через Docker

```bash
docker compose up -d --build