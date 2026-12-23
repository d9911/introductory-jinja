# Archive

Old files that the app no longer uses. Paths inside them describe the previous structure.

| File | What it was |
|---|---|
| `legacy_app.py`, `templates/` | the first version of the app in one file, with its pages |
| `api_resources.py`, `unused_utils.py`, `interfaces-style.css` | code replaced by `app/interfaces/api` or never used |
| `self_destruct.py` | a 7-day timer that stops the app; nothing imports it |
| `clean_project.py`, `clean_config.json` | cleanup script; `make clean` does this now |
| `flake8.ini`, `prettierignore.txt` | settings replaced by `pyproject.toml` |
| `notes/`, `diagrams/` | notes and diagrams about the previous structure |
