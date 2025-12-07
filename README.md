# Service - Django Application

Простое Django приложение для управления выплатами с использованием PostgreSQL и Celery.

## Requirements

- Python 3.11+
- PostgreSQL 14+
- Redis (для Celery)
- Poetry (для управления зависимостями)

## Getting Started

### 1. Requirements installation

```bash
# Установить Poetry (если не установлен)
curl -sSL https://install.python-poetry.org | python3 -

# Установить зависимости проекта
poetry install

# Активировать виртуальное окружение
poetry shell
```

### 2. DB setup

```bash
# Создать базу данных PostgreSQL
sudo -u postgres psql -c "CREATE DATABASE service_db;"
sudo -u postgres psql -c "CREATE USER service_user WITH PASSWORD 'service_password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE service_db TO service_user;"
```

### 3. .env setup

Создайте файл `.env` в корне проекта:

```env
SECRET_KEY=ваш-секретный-ключ

DB_NAME=service_db
DB_USER=service_user
DB_PASSWORD=service_password
DB_HOST=localhost
DB_PORT=5432

REDIS_HOST=localhost
REDIS_PORT=6379
```

### 4. Run migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

### 5. Create superuser

```bash
python manage.py createsuperuser
```

## ▶️ Application run

### Run Django server

```bash
python manage.py runserver
```

Server will be available at http://localhost:8000

### Run Celery Worker

```bash
# In separate terminal
celery -A service worker --loglevel=info
```

## Run tests

```bash
python manage.py test
```

## 🔐 API Endpoints

- `GET /api/payouts/` - список выплат
- `POST /api/payouts/` - создание выплаты
- `GET /api/payouts/{id}/` - детали выплаты
- `PUT /api/payouts/{id}/` - обновление выплаты
- `DELETE /api/payouts/{id}/` - удаление выплаты

# Production infra

Project must be deployed on cloud server with docker-compose or k8s usage. Any update must be done via git push/merge request and CI/CD pipeline.

## Required services

- PostgreSQL
- Redis
- Celery worker
- Nginx
- Gunicorn
- Django app

### Optional services

- Prometheus + Grafana
- Sentry
- Certbot
