<div align="center">

<img src="app/static/img/android-chrome-192x192.png" width="96" alt="">

# Introductory Jinja

**English** · [Русский](docs/README.ru.md) · [Español](docs/README.es.md)

<img alt="Python 3.11+" src="https://img.shields.io/badge/Python%203.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"> <img alt="Flask 3.1" src="https://img.shields.io/badge/Flask%203.1-000000?style=for-the-badge&logo=flask&logoColor=white"> <img alt="Jinja2" src="https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white"> <img alt="Flask-SQLAlchemy 3.1" src="https://img.shields.io/badge/Flask--SQLAlchemy%203.1-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white"> <img alt="Flask-Migrate" src="https://img.shields.io/badge/Flask--Migrate-6BA81E?style=for-the-badge"> <img alt="Flask-RESTX" src="https://img.shields.io/badge/Flask--RESTX-85EA2D?style=for-the-badge&logo=swagger&logoColor=black">

Learn Jinja2 on a real Flask app: pages, forms, a database and a REST API in one small project.

<a href="https://d9911.org/">Author’s site</a>

<img src="docs/demo.gif" width="900" alt="Introductory Jinja">

</div>

## What you can see here

<table>
<tr>
<td width="33%" valign="top"><h3>🧩 Templates</h3>one base layout, blocks, includes, filters, loops, <code>groupby</code> and <code>selectattr</code> on live data</td>
<td width="33%" valign="top"><h3>🗂️ Categories</h3>create, edit, delete and page through 52 sample categories</td>
<td width="33%" valign="top"><h3>🛍️ Products</h3>statistics, ratings, filters by category and stock</td>
</tr>
<tr>
<td width="33%" valign="top"><h3>🔌 REST API</h3>create, read, update and delete categories, products and users; try it in Swagger</td>
<td width="33%" valign="top"><h3>🎨 Two looks</h3>a switch in the footer turns the extended styles on and remembers the choice</td>
<td width="33%" valign="top"><h3>🧱 Clear layers</h3>pages, services and the database are kept apart, and each has its own folder</td>
</tr>
</table>

## Screens

<table>
<tr>
<td width="50%"><img src="docs/images/home.jpg" alt="Home: user profile and Jinja examples"><br><b>Home: user profile and Jinja examples</b></td>
<td width="50%"><img src="docs/images/products.jpg" alt="Products: statistics and filters"><br><b>Products: statistics and filters</b></td>
</tr>
<tr>
<td width="50%"><img src="docs/images/categories.jpg" alt="Categories: create, edit, delete"><br><b>Categories: create, edit, delete</b></td>
<td width="50%"><img src="docs/images/swagger.jpg" alt="Swagger: every API request in one place"><br><b>Swagger: every API request in one place</b></td>
</tr>
</table>

## Run it

You need Python 3.11 or newer and <code>make</code>.

```bash
git clone https://github.com/d9911/introductory-jinja.git
cd introductory-jinja
make dev   # creates .venv, installs packages, fills the database, starts the app
```

Open <http://localhost:5006>.

<b>Note:</b> <code>make dev</code> and <code>make run</code> stop any program that already uses port 5006.

Settings are optional. To change them, copy <code>env.example</code> to <code>.env</code>.

<details><summary><b>Without make</b></summary>

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
flask --app run.py init-db
flask --app run.py seed-db
python run.py
```

</details>

<details><summary><b>With Docker and PostgreSQL</b></summary>

```bash
docker compose -f docker/docker-compose.yml up --build
```

</details>

### Useful commands

| | |
|---|---|
| `make help` | all commands with descriptions |
| `make test` | run the tests |
| `make lint` | check the code |
| `make format` | format the code |
| `make migrate-reset` | delete the local database and create it again with sample data |

### Addresses

| | |
|---|---|
| `/` | home |
| `/products` | products |
| `/categories/` | categories |
| `/about` | about the project |
| `/docs/` | API guide |
| `/swagger/` | Swagger |

## How it works

A request goes from left to right. Pages and the API use the same services, so the rules are written once.

```mermaid
flowchart LR
  U["Browser"] --> P["Pages: routes and Jinja templates"]
  U --> A["REST API"]
  P --> S["Services"]
  A --> S
  S --> R["Repositories"]
  R --> D[("SQLite or PostgreSQL")]
```

## Structure

```text
app/                  all application code
  core/               app factory, settings, extensions
  domain/             entities and repository interfaces, without Flask
  features/           one folder per section: routes and services
  infra/db/           tables, repositories, sample data
  interfaces/api/     REST API and Swagger
  interfaces/cli.py   commands init-db, seed-db, drop-db
  templates/          Jinja templates
  static/             styles, scripts, icons
docker/               Docker files
docs/                 translations, images, old notes
migrations/           database migrations
tests/                unit and integration tests
run.py                starts the app
```

## Technologies

| Technology | What it does here | Where |
|---|---|---|
| <img alt="Python 3.11+" src="https://img.shields.io/badge/Python%203.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"> | runs the whole app | [requirements.txt](requirements.txt) |
| <img alt="Flask 3.1" src="https://img.shields.io/badge/Flask%203.1-000000?style=for-the-badge&logo=flask&logoColor=white"> | routes, blueprints, app factory | [app/core/__init__.py](app/core/__init__.py) |
| <img alt="Jinja2" src="https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white"> | builds every page from templates | [app/templates](app/templates) |
| <img alt="Flask-SQLAlchemy 3.1" src="https://img.shields.io/badge/Flask--SQLAlchemy%203.1-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white"> | tables and queries | [app/infra/db](app/infra/db) |
| <img alt="Flask-Migrate" src="https://img.shields.io/badge/Flask--Migrate-6BA81E?style=for-the-badge"> | migrations when tables change | [migrations](migrations) |
| <img alt="Flask-RESTX" src="https://img.shields.io/badge/Flask--RESTX-85EA2D?style=for-the-badge&logo=swagger&logoColor=black"> | REST API and Swagger page | [app/interfaces/api](app/interfaces/api) |
| <img alt="PostgreSQL 15" src="https://img.shields.io/badge/PostgreSQL%2015-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"> | database in Docker | [docker/docker-compose.yml](docker/docker-compose.yml) |
| <img alt="SQLite" src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white"> | database on your computer, no setup | [app/core/config.py](app/core/config.py) |
| <img alt="Docker Compose" src="https://img.shields.io/badge/Docker%20Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white"> | starts the app together with the database | [docker](docker) |
| <img alt="pytest 9" src="https://img.shields.io/badge/pytest%209-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white"> | tests of pages, API and services | [tests](tests) |
| <img alt="Ruff" src="https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black"> | checks and formats the code | [pyproject.toml](pyproject.toml) |
| <img alt="CSS" src="https://img.shields.io/badge/CSS-663399?style=for-the-badge&logo=css&logoColor=white"> | layout and two sets of styles | [app/static](app/static) |
| <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"> | style switch, filters, menu | [app/static/styles/style-switcher.js](app/static/styles/style-switcher.js) |

## Good to know

- It is a learning project: there is no sign-in, and anyone who opens it can change the data.
- “Add to Cart” and “Buy Now” are only examples of buttons.
- The interface mixes English and Russian.

## Author and licence

© 2025–2026 <a href="https://d9911.org/">Denis Gutsuliak</a>. The <a href="LICENSE">LICENSE</a> file holds the GNU GPL v3 text and the author’s additional terms: private use and learning are allowed; publishing and commercial use need the author’s written permission.

<img alt="License GPL v3" src="https://img.shields.io/badge/License%20GPL%20v3-A42E2B?style=for-the-badge&logo=gnu&logoColor=white"> <img alt="Additional terms" src="https://img.shields.io/badge/Additional%20terms-555555?style=for-the-badge">
