"""Create the database, the tables, the content and the first account.

python -m seed           first run
python -m seed --reset   delete everything and start again
"""
import secrets
import sys

from sqlalchemy import create_engine, func, select, text

from app.auth import hash_password
from app.config import ADMIN_EMAIL, ADMIN_PASSWORD, DB_NAME, SERVER_URL
from app.db import Base, Session, engine
from app.models import Page, Setting, User

from .boys import BOYS
from .girls import GIRLS
from .home import HOME
from .other import OTHER, SERVICES
from .settings import SETTINGS

PARENTS = {"boys": "services", "girls": "services"}


def main():
    with create_engine(SERVER_URL).begin() as server:
        server.execute(text(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
    if "--reset" in sys.argv:
        if input(f'This deletes everything in "{DB_NAME}". Type yes to continue: ') != "yes":
            return
        Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session.begin() as db:
        if db.scalar(select(func.count(Page.id))):
            print("The database already has content. Nothing was changed.")
            return
        pages = {}
        for position, page in enumerate([HOME, SERVICES, *BOYS, *GIRLS, *OTHER]):
            page.position = position
            parent = PARENTS.get(page.key) or page.key.partition("-")[0]
            page.parent = pages.get(parent) if parent != page.key else None
            pages[page.key] = page
            db.add(page)
        for position, (group, key, label, kind, en, ar) in enumerate(SETTINGS):
            db.add(Setting(group=group, key=key, label=label, kind=kind, value_en=en, value_ar=ar, position=position))
        password = ADMIN_PASSWORD or secrets.token_urlsafe(9)
        db.add(User(email=ADMIN_EMAIL.lower(), password_hash=hash_password(password)))
    print(f"Done.\nDashboard: /admin\nEmail:     {ADMIN_EMAIL}")
    print("Password:  the one in your .env file" if ADMIN_PASSWORD else f"Password:  {password}   (save it now, it is not shown again)")


main()
