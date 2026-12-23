"""Точка входа: `python run.py` или `flask --app run.py run --port 5006`."""

import os

from app.core import create_app

app = create_app()

if __name__ == "__main__":
    # По умолчанию приложение видно только на этом компьютере: в режиме отладки
    # Flask выполняет код из браузера. Docker задаёт HOST=0.0.0.0 внутри контейнера.
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=5006)
