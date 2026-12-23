<div align="center">

<img src="../app/static/img/android-chrome-192x192.png" width="96" alt="">

# Introductory Jinja

[English](../README.md) · [Русский](README.ru.md) · **Español**

<img alt="Python 3.11+" src="https://img.shields.io/badge/Python%203.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"> <img alt="Flask 3.1" src="https://img.shields.io/badge/Flask%203.1-000000?style=for-the-badge&logo=flask&logoColor=white"> <img alt="Jinja2" src="https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white"> <img alt="Flask-SQLAlchemy 3.1" src="https://img.shields.io/badge/Flask--SQLAlchemy%203.1-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white"> <img alt="Flask-Migrate" src="https://img.shields.io/badge/Flask--Migrate-6BA81E?style=for-the-badge"> <img alt="Flask-RESTX" src="https://img.shields.io/badge/Flask--RESTX-85EA2D?style=for-the-badge&logo=swagger&logoColor=black">

Jinja2 en una aplicación Flask real: páginas, formularios, base de datos y API REST en un proyecto pequeño.

<a href="https://d9911.org/">Web del autor</a>

<img src="demo.gif" width="900" alt="Introductory Jinja">

</div>

## Qué hay aquí

<table>
<tr>
<td width="33%" valign="top"><h3>🧩 Plantillas</h3>un diseño base, bloques, includes, filtros, bucles, <code>groupby</code> y <code>selectattr</code> con datos reales</td>
<td width="33%" valign="top"><h3>🗂️ Categorías</h3>crear, editar, borrar y recorrer por páginas 52 categorías de ejemplo</td>
<td width="33%" valign="top"><h3>🛍️ Productos</h3>estadísticas, valoraciones, filtros por categoría y disponibilidad</td>
</tr>
<tr>
<td width="33%" valign="top"><h3>🔌 API REST</h3>crear, leer, cambiar y borrar categorías, productos y usuarios; se puede probar en Swagger</td>
<td width="33%" valign="top"><h3>🎨 Dos estilos</h3>un interruptor al pie activa los estilos ampliados y recuerda la elección</td>
<td width="33%" valign="top"><h3>🧱 Capas claras</h3>páginas, servicios y base de datos están separados, cada uno en su carpeta</td>
</tr>
</table>

## Pantallas

<table>
<tr>
<td width="50%"><img src="images/home.jpg" alt="Inicio: perfil y ejemplos de Jinja"><br><b>Inicio: perfil y ejemplos de Jinja</b></td>
<td width="50%"><img src="images/products.jpg" alt="Productos: estadísticas y filtros"><br><b>Productos: estadísticas y filtros</b></td>
</tr>
<tr>
<td width="50%"><img src="images/categories.jpg" alt="Categorías: crear, editar, borrar"><br><b>Categorías: crear, editar, borrar</b></td>
<td width="50%"><img src="images/swagger.jpg" alt="Swagger: todas las peticiones de la API"><br><b>Swagger: todas las peticiones de la API</b></td>
</tr>
</table>

## Cómo ejecutarlo

Necesitas Python 3.11 o posterior y <code>make</code>.

```bash
git clone https://github.com/d9911/introductory-jinja.git
cd introductory-jinja
make dev   # crea .venv, instala paquetes, llena la base e inicia la aplicación
```

Abre <http://localhost:5006>.

<b>Atención:</b> <code>make dev</code> y <code>make run</code> cierran el programa que ya use el puerto 5006.

Los ajustes son opcionales. Para cambiarlos, copia <code>env.example</code> como <code>.env</code>.

<details><summary><b>Sin make</b></summary>

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
flask --app run.py init-db
flask --app run.py seed-db
python run.py
```

</details>

<details><summary><b>Con Docker y PostgreSQL</b></summary>

```bash
docker compose -f docker/docker-compose.yml up --build
```

</details>

### Comandos útiles

| | |
|---|---|
| `make help` | todos los comandos con su descripción |
| `make test` | ejecutar las pruebas |
| `make lint` | revisar el código |
| `make format` | dar formato al código |
| `make migrate-reset` | borrar la base local y crearla de nuevo con ejemplos |

### Direcciones

| | |
|---|---|
| `/` | inicio |
| `/products` | productos |
| `/categories/` | categorías |
| `/about` | sobre el proyecto |
| `/docs/` | guía de la API |
| `/swagger/` | Swagger |

## Cómo funciona

La petición va de izquierda a derecha. Las páginas y la API usan los mismos servicios, así que las reglas se escriben una sola vez.

```mermaid
flowchart LR
  U["Navegador"] --> P["Páginas: rutas y plantillas Jinja"]
  U --> A["API REST"]
  P --> S["Servicios"]
  A --> S
  S --> R["Repositorios"]
  R --> D[("SQLite o PostgreSQL")]
```

## Estructura

```text
app/                  todo el código de la aplicación
  core/               creación de la app, ajustes, extensiones
  domain/             entidades e interfaces de repositorios, sin Flask
  features/           una carpeta por sección: rutas y servicios
  infra/db/           tablas, repositorios, datos de ejemplo
  interfaces/api/     API REST y Swagger
  interfaces/cli.py   comandos init-db, seed-db, drop-db
  templates/          plantillas Jinja
  static/             estilos, scripts, iconos
docker/               archivos de Docker
docs/                 traducciones, imágenes, notas antiguas
migrations/           migraciones de la base
tests/                pruebas unitarias y de integración
run.py                inicia la aplicación
```

## Tecnologías

| Tecnología | Qué hace aquí | Dónde |
|---|---|---|
| <img alt="Python 3.11+" src="https://img.shields.io/badge/Python%203.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"> | ejecuta toda la aplicación | [requirements.txt](../requirements.txt) |
| <img alt="Flask 3.1" src="https://img.shields.io/badge/Flask%203.1-000000?style=for-the-badge&logo=flask&logoColor=white"> | rutas, blueprints, creación de la app | [app/core/__init__.py](../app/core/__init__.py) |
| <img alt="Jinja2" src="https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=white"> | construye cada página con plantillas | [app/templates](../app/templates) |
| <img alt="Flask-SQLAlchemy 3.1" src="https://img.shields.io/badge/Flask--SQLAlchemy%203.1-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white"> | tablas y consultas | [app/infra/db](../app/infra/db) |
| <img alt="Flask-Migrate" src="https://img.shields.io/badge/Flask--Migrate-6BA81E?style=for-the-badge"> | migraciones cuando cambian las tablas | [migrations](../migrations) |
| <img alt="Flask-RESTX" src="https://img.shields.io/badge/Flask--RESTX-85EA2D?style=for-the-badge&logo=swagger&logoColor=black"> | API REST y página de Swagger | [app/interfaces/api](../app/interfaces/api) |
| <img alt="PostgreSQL 15" src="https://img.shields.io/badge/PostgreSQL%2015-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"> | base de datos en Docker | [docker/docker-compose.yml](../docker/docker-compose.yml) |
| <img alt="SQLite" src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white"> | base de datos en tu equipo, sin configurar | [app/core/config.py](../app/core/config.py) |
| <img alt="Docker Compose" src="https://img.shields.io/badge/Docker%20Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white"> | inicia la aplicación junto con la base | [docker](../docker) |
| <img alt="pytest 9" src="https://img.shields.io/badge/pytest%209-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white"> | pruebas de páginas, API y servicios | [tests](../tests) |
| <img alt="Ruff" src="https://img.shields.io/badge/Ruff-D7FF64?style=for-the-badge&logo=ruff&logoColor=black"> | revisa y da formato al código | [pyproject.toml](../pyproject.toml) |
| <img alt="CSS" src="https://img.shields.io/badge/CSS-663399?style=for-the-badge&logo=css&logoColor=white"> | diseño y dos juegos de estilos | [app/static](../app/static) |
| <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"> | cambio de estilo, filtros, menú | [app/static/styles/style-switcher.js](../app/static/styles/style-switcher.js) |

## Conviene saber

- Es un proyecto para aprender: no hay inicio de sesión y quien lo abra puede cambiar los datos.
- «Add to Cart» y «Buy Now» son solo ejemplos de botones.
- La interfaz mezcla inglés y ruso.

## Autor y licencia

© 2025–2026 <a href="https://d9911.org/">Denis Gutsuliak</a>. El archivo <a href="../LICENSE">LICENSE</a> contiene el texto de la GNU GPL v3 y condiciones adicionales del autor: se permite el uso privado y el aprendizaje; para publicar o para uso comercial hace falta su permiso por escrito.

<img alt="License GPL v3" src="https://img.shields.io/badge/License%20GPL%20v3-A42E2B?style=for-the-badge&logo=gnu&logoColor=white"> <img alt="Additional terms" src="https://img.shields.io/badge/Additional%20terms-555555?style=for-the-badge">
