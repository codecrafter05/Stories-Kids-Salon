"""Database tables. Text the visitor reads has an _en and an _ar column."""
from datetime import date, datetime

from sqlalchemy import Boolean, Column, Date, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from .db import Base


def line(size=255):
    return Column(String(size), nullable=False, default="")


def text():
    return Column(Text, nullable=False, default="")


class Page(Base):
    __tablename__ = "pages"
    id = Column(Integer, primary_key=True)
    key = Column(String(60), unique=True, nullable=False)
    path = Column(String(190), unique=True, nullable=False)  # "" is the homepage
    parent_id = Column(ForeignKey("pages.id"))
    position = Column(Integer, nullable=False, default=0)
    published = Column(Boolean, nullable=False, default=True)
    icon = line(60)
    color = line(20)
    nav_en, nav_ar = line(), line()
    summary_en, summary_ar = text(), text()
    meta_title_en, meta_title_ar = line(), line()
    meta_desc_en, meta_desc_ar = line(400), line(400)
    h1_en, h1_ar = line(), line()
    intro_en, intro_ar = text(), text()
    image = line()
    alt_en, alt_ar = line(), line()

    parent = relationship("Page", remote_side=[id], back_populates="children")
    children = relationship("Page", back_populates="parent", order_by="Page.position")
    sections = relationship("Section", back_populates="page", order_by="Section.position", cascade="all, delete-orphan")
    prices = relationship("Price", back_populates="page", order_by="Price.position", cascade="all, delete-orphan")


class Section(Base):
    __tablename__ = "sections"
    id = Column(Integer, primary_key=True)
    page_id = Column(ForeignKey("pages.id"), nullable=False)
    type = Column(String(30), nullable=False)  # name of the file in templates/sections
    position = Column(Integer, nullable=False, default=0)
    visible = Column(Boolean, nullable=False, default=True)
    eyebrow_en, eyebrow_ar = line(), line()
    title_en, title_ar = line(), line()
    body_en, body_ar = text(), text()
    image = line()
    alt_en, alt_ar = line(), line()

    page = relationship("Page", back_populates="sections")
    items = relationship("Item", back_populates="section", order_by="Item.position", cascade="all, delete-orphan")


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True)
    section_id = Column(ForeignKey("sections.id"), nullable=False)
    position = Column(Integer, nullable=False, default=0)
    title_en, title_ar = line(), line()
    body_en, body_ar = text(), text()
    icon = line(60)
    image = line()

    section = relationship("Section", back_populates="items")


class Price(Base):
    __tablename__ = "prices"
    id = Column(Integer, primary_key=True)
    page_id = Column(ForeignKey("pages.id"), nullable=False)
    code = Column(String(60), unique=True)  # used in texts as {price:code}
    position = Column(Integer, nullable=False, default=0)
    visible = Column(Boolean, nullable=False, default=True)
    featured = Column(Boolean, nullable=False, default=False)  # shown on the homepage
    name_en, name_ar = line(), line()
    duration_en, duration_ar = line(), line()
    note_en, note_ar = line(), line()
    amount = Column(Integer, nullable=False, default=0)
    old_amount = Column(Integer)
    is_from = Column(Boolean, nullable=False, default=False)

    page = relationship("Page", back_populates="prices")


class Setting(Base):
    __tablename__ = "settings"
    key = Column(String(60), primary_key=True)
    group = Column(String(60), nullable=False)
    position = Column(Integer, nullable=False, default=0)
    label = Column(String(120), nullable=False)
    kind = Column(String(20), nullable=False, default="text")  # text = two languages, single = one value
    value_en, value_ar = text(), text()


class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True)
    slug = Column(String(190), unique=True, nullable=False)
    published = Column(Boolean, nullable=False, default=False)
    date = Column(Date, nullable=False, default=date.today)
    author = line()
    topic_en, topic_ar = line(), line()
    title_en, title_ar = line(), line()
    excerpt_en, excerpt_ar = text(), text()
    body_en, body_ar = text(), text()
    image = line()
    alt_en, alt_ar = line(), line()
    meta_title_en, meta_title_ar = line(), line()
    meta_desc_en, meta_desc_ar = line(400), line(400)


class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True)
    visible = Column(Boolean, nullable=False, default=True)
    position = Column(Integer, nullable=False, default=0)
    name = line()
    source = line(60)
    text_en, text_ar = text(), text()


class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, nullable=False, default=datetime.now)
    is_read = Column(Boolean, nullable=False, default=False)
    name = line(120)
    phone = line(40)
    body = text()


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String(190), unique=True, nullable=False)
    password_hash = Column(String(100), nullable=False)
