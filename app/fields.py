"""Which fields the dashboard shows. To add one: add the column in models.py, then list it here.

Each field is (column, label, kind). Kinds ending in "2" have English and Arabic side by side.
"""
from .models import Item, Message, Page, Post, Price, Review, Section

MODELS = {"page": Page, "section": Section, "item": Item, "price": Price, "post": Post, "review": Review, "message": Message}

ICONS = ["services", "customers", "prices", "products", "timings", "reviews", "story", "location", "contact",
         "school", "store", "summer", "giveaways", "offers", "notification", "shop"]
COLORS = ["mint", "pink", "yellow", "beige"]

PAGE = [
    ("h1", "Main heading (H1)", "text2"), ("intro", "Introduction", "area2"),
    ("image", "Main picture", "image"), ("alt", "Picture description", "text2"),
    ("nav", "Name in the menu", "text2"), ("summary", "Card text", "area2"),
    ("icon", "Icon", "icon"), ("color", "Colour", "color"),
]
SEO = [("meta_title", "Google title", "text2"), ("meta_desc", "Google description", "area2")]

SECTION = [("eyebrow", "Small line above the title", "text2"), ("title", "Title (H2)", "text2"), ("body", "Text", "area2")]
SECTION_PICTURE = [("image", "Picture", "image"), ("alt", "Picture description", "text2")]

TITLE, BODY, ICON = ("title", "Title", "text2"), ("body", "Text", "area2"), ("icon", "Icon", "icon")
ITEMS = {  # what each section type can repeat
    "trust": [TITLE, BODY, ICON], "why": [TITLE, BODY, ICON], "who": [TITLE, BODY, ICON],
    "cards": [TITLE, BODY], "steps": [TITLE, BODY], "faq": [TITLE, BODY],
    "gallery": [("title", "Picture description", "text2"), ("image", "Picture", "image")],
}
SECTION_NAMES = {
    "trust": "Trust strip", "text": "Text", "services": "Service cards", "who": "Who we look after", "cards": "Cards",
    "gallery": "Gallery", "why": "Blue section", "steps": "Steps", "prices": "Price list", "reviews": "Reviews",
    "faq": "Questions", "visit": "Address and map", "contact": "Contact form", "cta": "Booking banner", "blog": "Latest articles",
}

PRICE = [
    ("name", "Service", "text2"), ("duration", "Duration", "text2"), ("note", "Details", "text2"),
    ("amount", "Price (AED)", "number"), ("old_amount", "Old price (optional)", "number"),
    ("is_from", "Show \"From\" before the price", "check"), ("featured", "Show on the homepage", "check"),
    ("visible", "Visible", "check"),
]

TABLES = {  # simple lists with an edit page
    "posts": {"model": Post, "kind": "post", "title": "Blog", "one": "article", "name": "title_en", "order": Post.date.desc(), "fields": [
        ("title", "Title", "text2"), ("slug", "Link name (first-haircut-tips)", "text"), ("topic", "Topic", "text2"),
        ("excerpt", "Short text", "area2"), ("body", "Article", "area2"), ("image", "Picture", "image"),
        ("alt", "Picture description", "text2"), ("author", "Author", "text"), ("date", "Date", "date"),
        *SEO, ("published", "Published", "check")]},
    "reviews": {"model": Review, "kind": "review", "title": "Reviews", "one": "review", "name": "name", "order": Review.position, "fields": [
        ("name", "Parent's name", "text"), ("source", "Source (Fresha or Google)", "text"), ("text", "Review", "area2"),
        ("position", "Order", "number"), ("visible", "Visible", "check")]},
}
