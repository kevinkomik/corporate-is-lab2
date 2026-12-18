# Corporate IS — Django + PostgreSQL + DRF

CRM для отдела продаж: Django-проект, подключённый к PostgreSQL (через Docker Compose), с REST API на Django REST Framework.

Модели: `Department` (отделы) и `Employee` (сотрудники), связанные через ForeignKey.

## Стек

- Python 3.12, Django 5.1
- PostgreSQL 16 (Docker Compose)
- Django REST Framework
- psycopg2-binary, python-dotenv

## Как запустить

1. Поднять базу данных:

   ```
   docker compose up -d
   ```

2. Установить зависимости (если окружение ещё не настроено):

   ```
   python -m venv venv --system-site-packages
   venv\Scripts\activate          # Windows
   pip install django djangorestframework psycopg2-binary python-dotenv
   ```

3. Создать файл `.env` с параметрами подключения (см. `.env.example`). Сам `.env` в репозиторий не коммитится.

4. Применить миграции и создать суперпользователя:

   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. Запустить сервер разработки:

   ```
   python manage.py runserver
   ```

   - Admin-панель: http://127.0.0.1:8000/admin/
   - REST API: http://127.0.0.1:8000/api/

## REST API

Базовый URL: `http://127.0.0.1:8000/api/`

| Метод | URL | Действие |
|---|---|---|
| GET | `/api/employees/` | список сотрудников |
| POST | `/api/employees/` | создать сотрудника |
| GET | `/api/employees/{id}/` | один сотрудник |
| PUT | `/api/employees/{id}/` | обновить сотрудника целиком |
| PATCH | `/api/employees/{id}/` | частично обновить |
| DELETE | `/api/employees/{id}/` | удалить |
| GET | `/api/departments/` | список отделов |
| POST | `/api/departments/` | создать отдел |

Поля сотрудника: `full_name` (строка), `position` (строка), `hired_at` (дата `YYYY-MM-DD`),
`department` (id отдела, можно не указывать).

### Примеры запросов

Список сотрудников:

```
curl http://127.0.0.1:8000/api/employees/
```

Создание отдела и сотрудника:

```
curl -X POST http://127.0.0.1:8000/api/departments/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Отдел продаж", "description": "Работа с клиентами"}'

curl -X POST http://127.0.0.1:8000/api/employees/ \
  -H "Content-Type: application/json" \
  -d '{"full_name": "Иванова Анна", "position": "Менеджер", "hired_at": "2026-09-15", "department": 1}'
```

Изменение сотрудника (частичное обновление — только переданные поля):

```
curl -X PATCH http://127.0.0.1:8000/api/employees/1/ \
  -H "Content-Type: application/json" \
  -d '{"position": "Старший менеджер"}'
```

Удаление сотрудника:

```
curl -X DELETE http://127.0.0.1:8000/api/employees/1/
```

Ответ списка сотрудников (поле `department_name` добавлено для удобства клиента):

```json
[
  {
    "id": 1,
    "full_name": "Иванова Анна",
    "position": "Менеджер",
    "hired_at": "2026-09-15",
    "department": 1,
    "department_name": "Отдел продаж"
  }
]
```

> Примеры выше рассчитаны на сервер, запущенный на `127.0.0.1:8000`. В PowerShell
> одинарные кавычки в `-d '...'` работают как есть; в cmd/bash при необходимости
> замените их на экранированные двойные.

## Идея мини-ИС (итоговый проект)

CRM для отдела продаж: учёт сотрудников, отделов, клиентов и сделок. Уже реализованы отделы (`Department`) и сотрудники (`Employee`) со связью ForeignKey; дальше добавятся клиенты, сделки и аутентификация в API.
