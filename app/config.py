"""Settings read from the .env file."""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy.engine import URL

BASE = Path(__file__).resolve().parent
load_dotenv(BASE.parent / ".env")

SECRET_KEY = os.getenv("SECRET_KEY", "")
if not SECRET_KEY:
    raise SystemExit("SECRET_KEY is missing. Add it to the .env file (see .env.example).")

SITE_URL = os.getenv("SITE_URL", "http://127.0.0.1:8000").rstrip("/")
DB_NAME = os.getenv("DB_NAME", "stories_kids_salon")
SERVER_URL = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""),
    host=os.getenv("DB_HOST", "127.0.0.1"),
    port=int(os.getenv("DB_PORT", "3306")),
    query={"charset": "utf8mb4"},
)
DB_URL = SERVER_URL.set(database=DB_NAME)

ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "admin@storieskidssalon.com")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
