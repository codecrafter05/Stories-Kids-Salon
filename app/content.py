"""Helpers the templates use: language, links, prices and simple formatting."""
import re
from datetime import date

from markdown import markdown
from markupsafe import Markup, escape
from sqlalchemy import select

from .config import SITE_URL
from .models import Page, Post, Price, Review, Setting

TOKEN = re.compile(r"\{(\w+)(?::([\w-]+))?\}")


class Site:
    """Everything one request needs, in one language."""

    def __init__(self, db, lang="en"):
        self.db, self.lang, self.ar = db, lang, lang == "ar"
        self.settings = {s.key: s for s in db.scalars(select(Setting))}
        self.prices = {p.code: p for p in db.scalars(select(Price)) if p.code}
        self.pages = {p.key: p for p in db.scalars(select(Page).order_by(Page.position))}

    # Text -----------------------------------------------------------------
    def t(self, obj, field):
        """Text of a field in the current language, English if Arabic is empty."""
        value = getattr(obj, f"{field}_{self.lang}") or getattr(obj, f"{field}_en")
        return TOKEN.sub(self._token, value)

    def s(self, key):
        """A value from the Settings screen."""
        return TOKEN.sub(lambda m: self._setting(m.group(1)) or m.group(0), self._setting(key))

    def _setting(self, key):
        row = self.settings.get(key)
        if not row:
            return ""
        return (row.value_ar if self.ar and row.kind != "single" else "") or row.value_en

    def _token(self, match):
        """{price:boys-haircut} becomes AED 60, {phone} becomes the phone number."""
        name, arg = match.groups()
        if name == "price" and arg in self.prices:
            return self.money(self.prices[arg].amount)
        return self.s(name) if name in self.settings else match.group(0)

    def md(self, text):
        """Paragraphs, **bold**, lists and [links](/services/)."""
        html = markdown(text)
        if self.ar:
            html = re.sub(r'href="/(?!ar/|static/)', 'href="/ar/', html)
        return Markup(html)

    def heading(self, text):
        """*word* is pink, _words_ get the yellow underline."""
        html = re.sub(r"\*(.+?)\*", r'<span class="pink">\1</span>', str(escape(text)))
        return Markup(re.sub(r"_(.+?)_", r'<span class="underlined">\1</span>', html))

    def plain(self, text):
        return re.sub(r"[*_]", "", text)

    # Links ----------------------------------------------------------------
    def url(self, path="", lang=None):
        prefix = "/ar/" if (lang or self.lang) == "ar" else "/"
        return prefix + (f"{path}/" if path else "")

    def absolute(self, path="", lang=None):
        return SITE_URL + self.url(path, lang)

    def image(self, name):
        """Uploaded pictures and the pictures that ship with the site."""
        return f"/static/{name}"

    @property
    def phone_link(self):
        return "tel:" + re.sub(r"[^\d+]", "", self.s("phone"))

    # Prices ---------------------------------------------------------------
    def money(self, amount):
        return f"{amount} درهم" if self.ar else f"AED {amount}"

    def price(self, row):
        text = self.money(row.amount)
        return f"{self.s('from')} {text}" if row.is_from else text

    def starts_at(self, page):
        amounts = [p.amount for p in page.prices if p.visible]
        return self.money(min(amounts)) if amounts else ""

    def featured_prices(self):
        rows = [p for p in self.prices.values() if p.featured and p.visible and p.page.published]
        return sorted(rows, key=lambda p: (p.page.position, p.position))

    # Pages ----------------------------------------------------------------
    def children(self, key):
        return [p for p in self.pages.values() if p.parent_id == self.pages[key].id and p.published]

    def live(self, key):
        return key in self.pages and self.pages[key].published

    def service_pages(self, page):
        """The hair, nails and treatment pages under this page (all six on hubs)."""
        if page.key in ("boys", "girls"):
            return self.children(page.key)
        return [p for group in self.children("services") for p in self.children(group.key)]

    def crumbs(self, page):
        trail = []
        while page:
            trail.insert(0, page)
            page = page.parent
        return [self.pages["home"], *trail]

    def posts(self, limit=None):
        query = select(Post).where(Post.published, Post.date <= date.today()).order_by(Post.date.desc())
        return self.db.scalars(query.limit(limit)).all()

    def reviews(self):
        return self.db.scalars(select(Review).where(Review.visible).order_by(Review.position)).all()

    # Data for Google ------------------------------------------------------
    def business_schema(self):
        return {
            "@context": "https://schema.org",
            "@type": "HairSalon",
            "name": "Stories Kids Salon",
            "url": self.absolute(),
            "image": f"{SITE_URL}/static/img/salon.jpg",
            "logo": f"{SITE_URL}/static/img/logo-main.png",
            "telephone": self.s("phone"),
            "priceRange": "AED",
            "currenciesAccepted": "AED",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": self.s("street"),
                "addressLocality": self.s("city"),
                "addressCountry": "AE",
            },
            "openingHoursSpecification": {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                "opens": self.s("opens"),
                "closes": self.s("closes"),
            },
            "sameAs": [link for link in (self.s("fresha"), self.s("instagram")) if link],
        }

    def crumbs_schema(self, crumbs):
        """crumbs is a list of (name, path)."""
        return {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": name, "item": self.absolute(path)}
                for i, (name, path) in enumerate(crumbs, 1)
            ],
        }
