#!/bin/sh

# Чекаємо, поки PostgreSQL стане доступним
echo "Waiting for postgres..."
while ! nc -z db 5432; do
  sleep 0.1
done
echo "PostgreSQL started"

# Застосовуємо міграції до останньої версії
echo "Applying database migrations..."
alembic upgrade head

# Запускаємо наш main.py, який заповнить базу
echo "Starting the application..."
python main.py