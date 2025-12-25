Проект: Интернет-магазин палочек Оливандера

Кратко:
- Минимальное веб-приложение на Flask для управления палочками, покупателями и продажами.

Запуск (Windows):

1) Создать виртуальное окружение и установить зависимости:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2) Инициализировать БД и добавить тестовые данные:

```bash
python db_init.py
```

3) Запустить приложение:

```bash
set FLASK_APP=app.py
set FLASK_ENV=development
flask run
```

Или просто:

```bash
python app.py
```

Docker:

```bash
docker build -t ollivanders .
docker run -p 5000:5000 ollivanders
```

4) Запустить тесты:

```bash
pytest -q
```

Файлы:
- `app.py` — запуск Flask-приложения
- `models.py` — модели SQLAlchemy
- `db_init.py` — создание и заполнение БД
- `templates/` — Jinja2-шаблоны
- `tests/` — тесты
