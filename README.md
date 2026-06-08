# Wallet Operations

REST API для управления балансом пользовательских кошельков.

## Возможности

- Пополнение и списание средств с кошелька
- Получение текущего баланса кошелька
- Асинхронная работа с базой данных
- Защита от race condition при одновременных операциях с одним кошельком

## Стек технологий

- **Backend**: FastAPI
- **БД**: PostgreSQL + SQLAlchemy 2.0 (async)
- **Миграции**: Alembic
- **Тестирование**: pytest + httpx
- **Контейнеризация**: Docker + Docker Compose

## Быстрый запуск

### 1. Клонируйте репозиторий
```bash
git clone <URL_репозитория>
cd wallet_operations
```
```
*Переменные окружения*
POSTGRES_USER
POSTGRES_PASSWORD
POSTGRES_DB
DATABASE_IP
**Для локальной разработки**
DATABASE_URL
```

### 2. Запустите приложение
docker-compose up --build

Приложение будет доступно по адресу: http://localhost:8000
Документация API:

-**Swagger: http://localhost:8000/docs**
-**ReDoc: http://localhost:8000/redoc**


## API Эндпоинты

### 1.Изменение баланса
POST /api/v1/wallets/{wallet_uuid}/operation
```
Body:
{
  "operation_type": "DEPOSIT",
  "amount": 5000
}
```
### 2. Получение баланса
GET /api/v1/wallets/{wallet_uuid}
