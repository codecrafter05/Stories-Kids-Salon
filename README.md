# Stories Kids Salon

Website and dashboard. FastAPI, MySQL and Jinja2. English at `/`, Arabic at `/ar/`.

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m seed
uvicorn app.main:app --reload
```

Website: http://127.0.0.1:8000, dashboard: http://127.0.0.1:8000/admin

MySQL must be running. Its port, user and password are in `.env` (copy `.env.example` if it is missing).
`python -m seed` creates the database, the content and the first account, and prints the password.
`python -m seed --reset` deletes everything and starts again.

## Where things are

| Path | What it holds |
| --- | --- |
| `app/models.py` | Database tables |
| `app/fields.py` | Which fields the dashboard shows |
| `app/site.py`, `app/admin.py` | Website pages, dashboard |
| `app/content.py` | Language, links, prices, SEO data |
| `app/templates/components/` | Header, footer, hero, buttons |
| `app/templates/sections/` | One file per section type |
| `app/static/css/style.css`, `admin.css` | Styles |
| `seed/` | Starting content in both languages |

## Good to know

- Write `{price:boys-haircut}`, `{phone}` or `{hours_text}` inside a text and the current value appears.
- To add a section type: add `templates/sections/name.html`, then its name and fields in `app/fields.py`.
- On the server, set `SITE_URL=https://storieskidssalon.com` in `.env`.
- `index.html` and `assets/` are the first demo shown on GitHub Pages. The new site does not use them.
