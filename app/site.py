"""Public pages. English lives at / and Arabic at /ar/."""
from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import PlainTextResponse, RedirectResponse
from sqlalchemy import select

from .config import SITE_URL
from .content import Site
from .db import get_db
from .models import Message, Page, Post
from .views import templates

router = APIRouter()


def split_language(path):
    if path == "ar" or path.startswith("ar/"):
        return "ar", path[3:]
    return "en", path


@router.get("/robots.txt")
def robots():
    return PlainTextResponse(f"User-agent: *\nDisallow: /admin/\n\nSitemap: {SITE_URL}/sitemap.xml\n")


@router.get("/sitemap.xml")
def sitemap(request: Request, db=Depends(get_db)):
    site = Site(db)
    paths = [p.path for p in site.pages.values() if p.published]
    if site.live("blog"):
        paths += [f"blog/{post.slug}" for post in site.posts()]
    return templates.TemplateResponse(request, "sitemap.xml", {"site": site, "paths": paths}, media_type="application/xml")


@router.post("/contact/send")
async def contact(request: Request, db=Depends(get_db)):
    form = await request.form()
    site = Site(db, "ar" if form.get("lang") == "ar" else "en")
    name, phone, body = (str(form.get(k, "")).strip() for k in ("name", "phone", "message"))
    # "website" is hidden from people, only bots fill it in
    if name and phone and body and not form.get("website"):
        db.add(Message(name=name[:120], phone=phone[:40], body=body[:3000]))
        db.commit()
    return RedirectResponse(site.url("contact") + "?sent=1#form", 303)


@router.get("/{path:path}")
def show(path: str, request: Request, db=Depends(get_db)):
    if path and not path.endswith("/"):
        return RedirectResponse(f"/{path.lstrip('/' + chr(92))}/", 301)
    lang, path = split_language(path.strip("/"))
    site = Site(db, lang)
    is_admin = "user" in request.session

    if path.startswith("blog/") and site.live("blog"):
        post = db.scalar(select(Post).where(Post.slug == path[5:]))
        if post and (post.published or is_admin):
            related = [p for p in site.posts(4) if p.id != post.id][:3]
            return templates.TemplateResponse(request, "post.html", {"site": site, "post": post, "path": path, "related": related})

    page = db.scalar(select(Page).where(Page.path == path))
    if not page or not (page.published or is_admin):
        raise HTTPException(404)
    return templates.TemplateResponse(request, "page.html", {"site": site, "page": page, "path": path})


def not_found(request, db):
    lang, _ = split_language(request.url.path.strip("/"))
    return templates.TemplateResponse(request, "404.html", {"site": Site(db, lang), "path": ""}, status_code=404)
