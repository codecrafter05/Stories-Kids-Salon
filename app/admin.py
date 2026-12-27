"""Dashboard. Every form names its inputs model.id.column, so one function saves them all."""
import time
from datetime import date
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy import Boolean, Date, Integer, func, select
from sqlalchemy.exc import IntegrityError
from starlette.datastructures import UploadFile

from . import fields
from .auth import check_password, failed, hash_password, require_login, too_many_tries
from .content import Site
from .db import get_db
from .models import Item, Message, Page, Price, Section, Setting, User
from .uploads import save_image
from .views import templates

router = APIRouter(prefix="/admin")
private = APIRouter(dependencies=[Depends(require_login)])


def render(request, db, name, **data):
    unread = db.scalar(select(func.count(Message.id)).where(Message.is_read.is_(False)))
    notice = request.session.pop("notice", None)
    return templates.TemplateResponse(request, f"admin/{name}.html", {"f": fields, "unread": unread, "notice": notice, **data})


def back(request, url, notice=""):
    if notice:
        request.session["notice"] = notice
    return RedirectResponse(url, 303)


def find(db, model, row_id):
    row = db.get(model, row_id)
    if not row:
        raise HTTPException(404)
    return row


def convert(column, value):
    if isinstance(column.type, Boolean):
        return value == "1"
    if isinstance(column.type, Integer):
        return int(value) if value.strip() else (None if column.nullable else 0)
    if isinstance(column.type, Date):
        return date.fromisoformat(value) if value else date.today()
    return value.replace("\r\n", "\n").strip()


def save_form(db, form):
    """Save every "model.id.column" input. A picture is only replaced when a new one is chosen."""
    for name, value in form.multi_items():
        kind, _, rest = name.partition(".")
        row_id, _, column = rest.partition(".")
        if kind not in fields.MODELS or not row_id.isdigit():
            continue
        row = db.get(fields.MODELS[kind], int(row_id))
        if not row or column not in row.__table__.columns or column.endswith("id"):
            continue
        if isinstance(value, UploadFile):
            if value.filename:
                setattr(row, column, save_image(value))
        else:
            setattr(row, column, convert(row.__table__.columns[column], value))


def move(rows, row, step):
    """Swap a row with the one above or below it."""
    rows = list(rows)
    old = rows.index(row)
    new = max(0, min(len(rows) - 1, old + step))
    rows.insert(new, rows.pop(old))
    for position, each in enumerate(rows):
        each.position = position


# Login ------------------------------------------------------------------------
@router.get("/login")
def login_page(request: Request):
    return templates.TemplateResponse(request, "admin/login.html", {"error": ""})


@router.post("/login")
async def login(request: Request, db=Depends(get_db)):
    form, ip = await request.form(), request.client.host
    error = "Too many tries. Please wait 15 minutes."
    if not too_many_tries(ip):
        user = db.scalar(select(User).where(User.email == str(form.get("email", "")).strip().lower()))
        if user and check_password(str(form.get("password", "")), user.password_hash):
            failed.pop(ip, None)
            request.session["user"] = user.id
            return RedirectResponse("/admin/", 303)
        failed[ip].append(time.time())
        error = "Wrong email or password."
    return templates.TemplateResponse(request, "admin/login.html", {"error": error}, status_code=401)


@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/admin/login", 303)


# Pages ------------------------------------------------------------------------
@private.get("/")
def pages(request: Request, db=Depends(get_db)):
    return render(request, db, "pages", site=Site(db))


@private.get("/pages/{page_id}")
def edit_page(page_id: int, request: Request, db=Depends(get_db)):
    return render(request, db, "page", page=find(db, Page, page_id), site=Site(db))


@private.post("/pages/{page_id}")
async def save_page(page_id: int, request: Request, db=Depends(get_db)):
    page, form = find(db, Page, page_id), await request.form()
    save_form(db, form)
    action, _, row_id = str(form.get("action", "")).partition(":")
    row_id = int(row_id or 0)
    if action == "add-item":
        section = find(db, Section, row_id)
        section.items.append(Item(title_en="New item", position=len(section.items)))
    elif action == "add-price":
        page.prices.append(Price(name_en="New service", code=uuid4().hex[:8], position=len(page.prices)))
    elif action in ("delete-item", "delete-price"):
        db.delete(find(db, Item if action == "delete-item" else Price, row_id))
    elif action in ("up-item", "down-item"):
        item = find(db, Item, row_id)
        move(item.section.items, item, -1 if action.startswith("up") else 1)
    elif action in ("up-section", "down-section"):
        section = find(db, Section, row_id)
        move(page.sections, section, -1 if action.startswith("up") else 1)
    db.commit()
    return back(request, f"/admin/pages/{page_id}{form.get('open', '')}", "Saved")


# Prices -----------------------------------------------------------------------
@private.get("/prices")
def prices(request: Request, db=Depends(get_db)):
    site = Site(db)
    return render(request, db, "prices", site=site, groups=[p for p in site.pages.values() if p.prices])


@private.post("/prices")
async def save_prices(request: Request, db=Depends(get_db)):
    save_form(db, await request.form())
    db.commit()
    return back(request, "/admin/prices", "Saved")


# Settings ---------------------------------------------------------------------
@private.get("/settings")
def settings(request: Request, db=Depends(get_db)):
    groups = {}
    for row in db.scalars(select(Setting).order_by(Setting.position)):
        groups.setdefault(row.group, []).append(row)
    return render(request, db, "settings", groups=groups)


@private.post("/settings")
async def save_settings(request: Request, db=Depends(get_db)):
    form = await request.form()
    for row in db.scalars(select(Setting)):
        row.value_en = str(form.get(f"{row.key}.en", row.value_en)).strip()
        row.value_ar = str(form.get(f"{row.key}.ar", row.value_ar)).strip()
    db.commit()
    return back(request, "/admin/settings", "Saved")


# Messages ---------------------------------------------------------------------
@private.get("/messages")
def messages(request: Request, db=Depends(get_db)):
    return render(request, db, "messages", rows=db.scalars(select(Message).order_by(Message.id.desc())).all())


@private.post("/messages/{message_id}")
async def update_message(message_id: int, request: Request, db=Depends(get_db)):
    row, form = find(db, Message, message_id), await request.form()
    if form.get("action") == "delete":
        db.delete(row)
    else:
        row.is_read = not row.is_read
    db.commit()
    return back(request, "/admin/messages")


# Password ---------------------------------------------------------------------
@private.get("/password")
def password_page(request: Request, db=Depends(get_db)):
    return render(request, db, "password")


@private.post("/password")
async def change_password(request: Request, db=Depends(get_db)):
    form, user = await request.form(), find(db, User, request.session["user"])
    new = str(form.get("new", ""))
    if not check_password(str(form.get("old", "")), user.password_hash):
        return back(request, "/admin/password", "The current password is wrong")
    if len(new) < 8:
        return back(request, "/admin/password", "Use at least 8 characters")
    user.password_hash = hash_password(new)
    db.commit()
    return back(request, "/admin/password", "Password changed")


# Blog and reviews ---------------------------------------------------------------
def table(name: str):
    if name not in fields.TABLES:
        raise HTTPException(404)
    return {"key": name, **fields.TABLES[name]}


@private.get("/{name}")
def rows(request: Request, t=Depends(table), db=Depends(get_db)):
    return render(request, db, "rows", t=t, rows=db.scalars(select(t["model"]).order_by(t["order"])).all())


@private.post("/{name}")
def add_row(request: Request, t=Depends(table), db=Depends(get_db)):
    row = t["model"](slug=f"article-{uuid4().hex[:6]}") if t["key"] == "posts" else t["model"](visible=False)
    db.add(row)
    db.commit()
    return back(request, f"/admin/{t['key']}/{row.id}")


@private.get("/{name}/{row_id}")
def edit_row(row_id: int, request: Request, t=Depends(table), db=Depends(get_db)):
    return render(request, db, "row", t=t, row=find(db, t["model"], row_id))


@private.post("/{name}/{row_id}")
async def save_row(row_id: int, request: Request, t=Depends(table), db=Depends(get_db)):
    row, form = find(db, t["model"], row_id), await request.form()
    if form.get("action") == "delete":
        db.delete(row)
        db.commit()
        return back(request, f"/admin/{t['key']}", "Deleted")
    save_form(db, form)
    try:
        db.commit()
    except IntegrityError:
        return back(request, f"/admin/{t['key']}/{row_id}", "Not saved: another article already uses this link name")
    return back(request, f"/admin/{t['key']}/{row_id}", "Saved")


router.include_router(private)
