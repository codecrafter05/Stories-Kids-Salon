"""Short helpers for writing the starting content. Every text is an (English, Arabic) pair."""
from app.models import Item, Page, Price, Section


def pair(name, value):
    en, ar = value
    return {f"{name}_en": en.strip(), f"{name}_ar": ar.strip()}


def texts(**values):
    out = {}
    for name, value in values.items():
        out.update(pair(name, value) if isinstance(value, tuple) else {name: value})
    return out


def item(title=("", ""), body=("", ""), **more):
    return Item(**texts(title=title, body=body, **more))


def section(kind, title=("", ""), body=("", ""), items=(), **more):
    row = Section(type=kind, **texts(title=title, body=body, **more))
    for position, each in enumerate(items):
        each.position = position
        row.items.append(each)
    return row


def price(code, name, duration, note, amount, **more):
    return Price(code=code, amount=amount, **texts(name=name, duration=duration, note=note, **more))


def page(key, path, sections=(), prices=(), **more):
    row = Page(key=key, path=path, **texts(**more))
    for position, each in enumerate(sections):
        each.position = position
        row.sections.append(each)
    for position, each in enumerate(prices):
        each.position = position
        row.prices.append(each)
    return row


def minutes(en):
    """"20 min" -> ("20 min", "20 دقيقة")"""
    return f"{en} min", f"{en} دقيقة"


def photos(*titles):
    return [item(title) for title in titles]
