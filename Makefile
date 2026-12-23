# Makefile для Flask + Jinja2 проекта
# ---------------------------------------------------
# Все команды с описанием: make help
# ---------------------------------------------------

# ========== [ Общие переменные ] ==========
SHELL := /bin/bash
VENV := .venv
PY := $(VENV)/bin/python
PIP := $(VENV)/bin/pip
FLASK := $(VENV)/bin/flask
REQ := requirements.txt
DEFAULT_PORT := 5006
COMPOSE := docker compose -f docker/docker-compose.yml
DB_ENV ?= local
LOCAL_DATABASE_URL ?= sqlite:///app.db
PG_DB ?= jinja_app
PG_USER ?= postgres
PG_HOST ?= localhost

.PHONY: venv install run dev setup help test test-unit test-integration clean freeze \
        docker-dev docker-prod docker-stop docker-clean docker-db-clean docker-logs docker-shell docker-db-shell \
        init-db seed-db migrate-init migrate-create migrate migrate-downgrade drop-db-local recreate-db-local migrate-reset kill-port kill-all-ports lint format archive

# ========== [ HELP ] ==========
help: ## Показать справку
	@printf "\n\033[1;34mДоступные команды:\033[0m\n"
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-22s\033[0m %s\n", $$1, $$2}'
	@printf "\n\033[1;33mПримеры:\033[0m\n"
	@echo "  make migrate-reset DB_ENV=local   # полный сброс БД локально"
	@echo "  make migrate-reset DB_ENV=docker  # полный сброс БД в Docker"

# ========== [ VENV & DEPENDENCIES ] ==========
$(PIP):
	@echo "⚙️  Создаём виртуальное окружение .venv..."
	@python3 -m venv $(VENV)
	@echo "✅ Окружение готово."

venv: $(PIP) ## Создать виртуальное окружение

install: venv ## Создать окружение и установить зависимости
	@echo "📦 Устанавливаем зависимости из requirements.txt..."
	@$(PY) -m pip install --upgrade pip
	@$(PY) -m pip install -r $(REQ)
	@echo "✅ Зависимости установлены."

freeze: venv ## Заморозить зависимости
	@$(PY) -m pip freeze > $(REQ)
	@echo "✅ Зависимости заморожены в requirements.txt"

# ========== [ RUN & DEV ] ==========
run: ## Запустить приложение локально
	@echo "🔫 Очищаем порт $(DEFAULT_PORT)..."
	@lsof -ti:$(DEFAULT_PORT) | xargs kill -9 2>/dev/null || true
	@echo "✅ Порт $(DEFAULT_PORT) свободен."
	@echo "🚀 Запуск Flask на порту $(DEFAULT_PORT)..."
	@DATABASE_URL=$(LOCAL_DATABASE_URL) FLASK_APP=run.py FLASK_ENV=development FLASK_RUN_PORT=$(DEFAULT_PORT) $(FLASK) run

setup: install init-db seed-db ## Полная настройка проекта локально
	@echo "✅ Проект настроен локально."

dev: setup run ## Настройка и запуск для разработки локально
	@echo "✅ Локальная разработка запущена."

# ========== [ TESTS ] ==========
test: ## Запустить все тесты
	@echo "🧪 Запуск всех тестов..."
	@.venv/bin/python -m pytest tests/ -v
	@echo "✅ Все тесты завершены."

test-unit: ## Запустить unit тесты
	@echo "🧪 Запуск unit тестов..."
	@.venv/bin/python -m pytest tests/unit/ -v
	@echo "✅ Unit тесты завершены."

test-integration: ## Запустить integration тесты
	@echo "🧪 Запуск integration тестов..."
	@.venv/bin/python -m pytest tests/integration/ -v
	@echo "✅ Integration тесты завершены."

# ========== [ CLEAN ] ==========
clean: ## Очистить кэш Python
	@find . -type d \( -name .venv -o -name .git \) -prune -o -type d -name "__pycache__" -exec rm -rf {} +
	@rm -rf .pytest_cache .ruff_cache
	@echo "✅ Кэш Python очищен."

kill-port: ## Убить процесс на порту 5006
	@lsof -ti:$(DEFAULT_PORT) | xargs kill -9 2>/dev/null || echo "Порт $(DEFAULT_PORT) уже свободен"
	@echo "✅ Порт $(DEFAULT_PORT) очищен."

kill-all-ports: ## Убить все процессы на портах 5000-5010
	@for port in {5000..5010}; do \
		lsof -ti:$$port | xargs kill -9 2>/dev/null || true; \
	done
	@echo "✅ Все порты 5000-5010 очищены."

# ========== [ DOCKER BLOCK ] ==========
# --- Docker: запуск, остановка, логи, shell ---
docker-dev: ## Запустить всё в Docker (разработка)
	@echo "🐳 Запускаем приложение в Docker (разработка)..."
	@$(COMPOSE) up --build -d
	@sleep 10
	@echo "✅ Приложение запущено на http://localhost:$(DEFAULT_PORT)"
	@echo "📊 База данных доступна на localhost:5432"
	@echo "🔍 Логи: make docker-logs"

docker-prod: ## Запустить всё в Docker (продакшн)
	@echo "🐳 Запускаем приложение в Docker (продакшн)..."
	@FLASK_ENV=production $(COMPOSE) up --build -d
	@echo "✅ Приложение запущено в продакшн режиме"

docker-stop: ## Остановить Docker контейнеры
	@echo "🛑 Останавливаем Docker контейнеры..."
	@$(COMPOSE) down
	@echo "✅ Контейнеры остановлены"

docker-clean: ## Очистить только данные и контейнеры этого проекта (без глобального prune!)
	@echo "🧹 Очищаем только контейнеры и volume этого проекта..."
	@$(COMPOSE) down -v
	@echo "✅ Контейнеры и volume проекта удалены"

docker-db-clean: ## Удалить только volume базы данных проекта
	@echo "🧹 Удаляем volume postgres_data..."
	@$(COMPOSE) down
	@docker volume rm introductory-jinja_postgres_data || true
	@echo "✅ Volume базы данных удалён"

docker-logs: ## Показать логи Docker контейнеров
	@$(COMPOSE) logs -f

docker-shell: ## Войти в контейнер приложения
	@$(COMPOSE) exec web bash

docker-db-shell: ## Войти в контейнер базы данных
	@$(COMPOSE) exec db psql -U postgres -d jinja_app

# ========== [ DB MANAGEMENT BLOCK ] ==========
# --- Универсальные команды для локали и Docker ---
ifeq ($(DB_ENV),docker)
DB_EXEC = $(COMPOSE) exec web flask
DB_ENV_PREFIX =
else
DB_EXEC = $(FLASK)
DB_ENV_PREFIX = DATABASE_URL=$(LOCAL_DATABASE_URL)
endif

init-db: ## Инициализировать базу данных (локально или в Docker)
	@echo "Инициализация БД ($(DB_ENV))..."
	@$(DB_ENV_PREFIX) FLASK_APP=run.py $(DB_EXEC) init-db
	@echo "✅ База данных инициализирована."

seed-db: ## Заполнить базу данных тестовыми данными (локально или в Docker)
	@echo "Сидирование БД ($(DB_ENV))..."
	@$(DB_ENV_PREFIX) FLASK_APP=app.core:create_app $(DB_EXEC) seed-db
	@echo "✅ База данных заполнена тестовыми данными."

migrate-init: ## Инициализировать Flask-Migrate (локально или в Docker)
	@echo "Инициализация миграций ($(DB_ENV))..."
	@$(DB_ENV_PREFIX) FLASK_APP=app.core:create_app $(DB_EXEC) db init
	@echo "✅ Миграции инициализированы."

migrate-create: ## Создать новую миграцию (локально или в Docker)
	@echo "Создание миграции ($(DB_ENV))..."
	@$(DB_ENV_PREFIX) FLASK_APP=app.core:create_app $(DB_EXEC) db migrate -m "Auto migration"
	@echo "✅ Миграция создана."

migrate: ## Применить миграции (локально или в Docker)
	@echo "Применение миграций ($(DB_ENV))..."
	@$(DB_ENV_PREFIX) FLASK_APP=app.core:create_app $(DB_EXEC) db upgrade
	@echo "✅ Миграции применены."

migrate-downgrade: ## Откатить миграцию (локально или в Docker)
	@echo "Откат миграции ($(DB_ENV))..."
	@$(DB_ENV_PREFIX) FLASK_APP=app.core:create_app $(DB_EXEC) db downgrade
	@echo "✅ Миграция откатилась."

# --- Только для локальной среды ---
ifeq ($(DB_ENV),local)
drop-db-local: ## [LOCAL] Удалить базу данных PostgreSQL (jinja_app)
	@echo "Удаляем базу данных $(PG_DB)..."
	@PGPASSWORD=$(POSTGRES_PASSWORD) psql -U $(PG_USER) -h $(PG_HOST) -d postgres -c "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = '$(PG_DB)';" || true
	@PGPASSWORD=$(POSTGRES_PASSWORD) psql -U $(PG_USER) -h $(PG_HOST) -d postgres -c "DROP DATABASE IF EXISTS $(PG_DB);"
	@echo "✅ База данных $(PG_DB) удалена."

recreate-db-local: drop-db-local ## [LOCAL] Пересоздать базу данных PostgreSQL (jinja_app)
	@echo "Создаём базу данных $(PG_DB)..."
	@PGPASSWORD=$(POSTGRES_PASSWORD) psql -U $(PG_USER) -h $(PG_HOST) -d postgres -c "CREATE DATABASE $(PG_DB) OWNER $(PG_USER);"
	@echo "✅ База данных $(PG_DB) создана."
endif

# --- Полный сброс БД. Для Docker: make migrate-reset DB_ENV=docker ---
migrate-reset: ## Полный сброс: удалить БД, применить миграции, накатить сиды (локально или в Docker)
	@echo "🔄 Полный сброс базы данных ($(DB_ENV))..."
ifeq ($(DB_ENV),local)
ifneq ($(findstring postgresql,$(LOCAL_DATABASE_URL)),)
	$(MAKE) recreate-db-local
else
	@rm -f instance/app.db
endif
endif
ifeq ($(DB_ENV),docker)
	@echo "🧹 Очищаем volume базы данных Docker..."
	@$(COMPOSE) down -v
	@$(COMPOSE) up -d db
	@sleep 10
	@echo "✅ Volume базы данных Docker пересоздан."
endif
	@$(DB_ENV_PREFIX) FLASK_APP=app.core:create_app $(DB_EXEC) db upgrade
	@$(DB_ENV_PREFIX) FLASK_APP=app.core:create_app $(DB_EXEC) seed-db
	@echo "✅ База данных сброшена и заполнена тестовыми данными."

# ========== [ CODE & ARCHIVE ] ==========
lint: ## Проверить код
	@$(VENV)/bin/ruff check .
	@$(VENV)/bin/ruff format --check .
	@echo "✅ Код проверен"

format: ## Отформатировать код и исправить простые ошибки
	@$(VENV)/bin/ruff check --fix .
	@$(VENV)/bin/ruff format .
	@echo "✅ Код отформатирован"

archive: ## Упаковать последний коммит в zip рядом с папкой проекта
	@git archive --format=zip -o "../$(notdir $(CURDIR))_$$(date +%Y%m%d_%H%M%S).zip" HEAD
	@echo "✅ Архив создан рядом с папкой проекта"
