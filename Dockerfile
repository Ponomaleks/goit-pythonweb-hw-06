FROM python:3.14-slim

# Встановлюємо робочу директорію
WORKDIR /app

# Системні залежності для postgres
RUN apt-get update && apt-get install -y netcat-openbsd && rm -rf /var/lib/apt/lists/*

# Встановлюємо pipenv
RUN pip install --no-cache-dir pipenv

# Копіюємо файли залежностей
COPY Pipfile Pipfile.lock ./

# Встановлюємо залежності системно всередині контейнера (--system)
# --deploy гарантує, що версії збігаються з Pipfile.lock
RUN pipenv install --system --deploy

# Копіюємо решту коду
COPY . .

RUN chmod +x entrypoint.sh

# Команда запуску тепер прописана в docker-compose.yml через entrypoint.sh,
# тому тут можна залишити порожньо або вказати дефолт
CMD ["sh", "./entrypoint.sh"]