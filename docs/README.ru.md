<div align="center">

<img src="../app/static/img/android-chrome-192x192.png" width="96" alt="">

# Introductory Jinja

[English](../README.md) · **Русский** · [Español](README.es.md)

<img alt="Python 3.11+" src="https://img.shields.io/badge/Python%203.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"> <img alt="Flask 3.1" src="https://img.shields.io/badge/Flask%203.1-000000?style=for-the-badge&logo=flask&logoColor=white"> <img alt="Jinja2" src="https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white"> <img alt="Flask-SQLAlchemy 3.1" src="https://img.shields.io/badge/Flask--SQLAlchemy%203.1-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white"> <img alt="Flask-Migrate" src="https://img.shields.io/badge/Flask--Migrate-6BA81E?style=for-the-badge"> <img alt="Flask-RESTX" src="https://img.shields.io/badge/Flask--RESTX-85EA2D?style=for-the-badge&logo=swagger&logoColor=black">

Jinja2 на живом Flask-приложении: страницы, формы, база данных и REST API в одном небольшом проекте.

<a href="https://d9911.org/">Сайт автора</a>

<img src="demo.gif" width="900" alt="Introductory Jinja">

</div>

## Что здесь есть

<table>
<tr>
<td width="33%" valign="top"><h3>🧩 Шаблоны</h3>один базовый макет, блоки, вставки, фильтры, циклы, <code>groupby</code> и <code>selectattr</code> на живых данных</td>
<td width="33%" valign="top"><h3>🗂️ Категории</h3>создание, правка, удаление и разбивка на страницы, 52 категории для примера</td>
<td width="33%" valign="top"><h3>🛍️ Товары</h3>статистика, рейтинг, фильтры по категории и наличию</td>
</tr>
<tr>
<td width="33%" valign="top"><h3>🔌 REST API</h3>создание, чтение, правка и удаление категорий, товаров и пользователей; всё можно попробовать в Swagger</td>
<td width="33%" valign="top"><h3>🎨 Два вида</h3>переключатель внизу страницы включает расширенные стили и запоминает выбор</td>
<td width="33%" valign="top"><h3>🧱 Понятные слои</h3>страницы, сервисы и база данных разделены, у каждого своя папка</td>
</tr>
</table>

## Экраны

<table>
<tr>
<td width="50%"><img src="images/home.jpg" alt="Главная: профиль и примеры Jinja"><br><b>Главная: профиль и примеры Jinja</b></td>
<td width="50%"><img src="images/products.jpg" alt="Товары: статистика и фильтры"><br><b>Товары: статистика и фильтры</b></td>
</tr>
<tr>
<td width="50%"><img src="images/categories.jpg" alt="Категории: создать, изменить, удалить"><br><b>Категории: создать, изменить, удалить</b></td>
<td width="50%"><img src="images/swagger.jpg" alt="Swagger: все запросы API в одном месте"><br><b>Swagger: все запросы API в одном месте</b></td>
</tr>
</table>

## Запуск

Нужны Python 3.11 или новее и <code>make</code>.

```bash
git clone https://github.com/d9911/introductory-jinja.git
cd introductory-jinja
make dev   # создаёт .venv, ставит пакеты, заполняет базу, запускает приложение
```

Откройте <http://localhost:5006>.

<b>Важно:</b> <code>make dev</code> и <code>make run</code> останавливают программу, которая уже занимает порт 5006.

Настройки менять необязательно. Если нужно, скопируйте <code>env.example</code> в <code>.env</code>.

<details><summary><b>Без make</b></summary>

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
flask --app run.py init-db
flask --app run.py seed-db
python run.py
```

</details>

<details><summary><b>Через Docker с PostgreSQL</b></summary>

```bash
docker compose -f docker/docker-compose.yml up --build
```

</details>

### Полезные команды

| | |
|---|---|
| `make help` | все команды с описанием |
| `make test` | запустить тесты |
| `make lint` | проверить код |
| `make format` | отформатировать код |
| `make migrate-reset` | удалить локальную базу и создать её заново с примерами |

### Адреса

| | |
|---|---|
| `/` | главная |
| `/products` | товары |
| `/categories/` | категории |
| `/about` | о проекте |
| `/docs/` | справка по API |
| `/swagger/` | Swagger |

## Как это работает

Запрос идёт слева направо. Страницы и API используют одни и те же сервисы, поэтому правила написаны один раз.

```mermaid
flowchart LR
  U["Браузер"] --> P["Страницы: маршруты и шаблоны Jinja"]
  U --> A["REST API"]
  P --> S["Сервисы"]
  A --> S
  S --> R["Репозитории"]
  R --> D[("SQLite или PostgreSQL")]
```

## Структура

```text
app/                  весь код приложения
  core/               сборка приложения, настройки, расширения
  domain/             сущности и интерфейсы репозиториев, без Flask
  features/           папка на каждый раздел: маршруты и сервисы
  infra/db/           таблицы, репозитории, данные для примера
  interfaces/api/     REST API и Swagger
  interfaces/cli.py   команды init-db, seed-db, drop-db
  templates/          шаблоны Jinja
  static/             стили, скрипты, иконки
docker/               файлы Docker
docs/                 переводы, картинки, старые заметки
migrations/           миграции базы данных
tests/                модульные и интеграционные тесты
run.py                запускает приложение
```

## Технологии

| Технология | Что делает здесь | Где |
|---|---|---|
| <img alt="Python 3.11+" src="https://img.shields.io/badge/Python%203.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"> | на нём работает всё приложение | [requirements.txt](../requirements.txt) |
| <img alt="Flask 3.1" src="https://img.shields.io/badge/Flask%203.1-000000?style=for-the-badge&logo=flask&logoColor=white"> | маршруты, blueprints, сборка приложения | [app/core/__init__.py](../app/core/__init__.py) |
| <img alt="Jinja2" src="https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white"> | собирает каждую страницу из шаблонов | [app/templates](../app/templates) |
| <img alt="Flask-SQLAlchemy 3.1" src="https://img.shields.io/badge/Flask--SQLAlchemy%203.1-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white"> | таблицы и запросы | [app/infra/db](../app/infra/db) |
| <img alt="Flask-Migrate" src="https://img.shields.io/badge/Flask--Migrate-6BA81E?style=for-the-badge"> | миграции при изменении таблиц | [migrations](../migrations) |
| <img alt="Flask-RESTX" src="https://img.shields.io/badge/Flask--RESTX-85EA2D?style=for-the-badge&logo=swagger&logoColor=black"> | REST API и страница Swagger | [app/interfaces/api](../app/interfaces/api) |
| <img alt="PostgreSQL 15" src="https://img.shields.io/badge/PostgreSQL%2015-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"> | база данных в Docker | [docker/docker-compose.yml](../docker/docker-compose.yml) |
| <img alt="SQLite" src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white"> | база на вашем компьютере, без настройки | [app/core/config.py](../app/core/config.py) |
| <img alt="Docker Compose" src="https://img.shields.io/badge/Docker%20Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white"> | запускает приложение вместе с базой | [docker](../docker) |
| <img alt="pytest 9" src="https://img.shields.io/badge/pytest%209-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white"> | тесты страниц, API и сервисов | [tests](../tests) |
| <img alt="Ruff" src="https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black"> | проверяет и форматирует код | [pyproject.toml](../pyproject.toml) |
| <img alt="CSS" src="https://img.shields.io/badge/CSS-663399?style=for-the-badge&logo=css&logoColor=white"> | раскладка и два набора стилей | [app/static](../app/static) |
| <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"> | переключатель стилей, фильтры, меню | [app/static/styles/style-switcher.js](../app/static/styles/style-switcher.js) |

## Полезно знать

- Это учебный проект: входа по паролю нет, и любой, кто его откроет, может менять данные.
- «Add to Cart» и «Buy Now» — только примеры кнопок.
- В интерфейсе смешаны английский и русский.

## Автор и лицензия

© 2025–2026 <a href="https://d9911.org/">Денис Гуцуляк</a>. В файле <a href="../LICENSE">LICENSE</a> — текст GNU GPL v3 и дополнительные условия автора: личное использование и учёба разрешены; для публикации и коммерческого использования нужно письменное разрешение автора.

<img alt="License GPL v3" src="https://img.shields.io/badge/License%20GPL%20v3-A42E2B?style=for-the-badge&logo=gnu&logoColor=white"> <img alt="Additional terms" src="https://img.shields.io/badge/Additional%20terms-555555?style=for-the-badge">
