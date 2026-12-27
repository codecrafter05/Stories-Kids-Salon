from fastapi.templating import Jinja2Templates

from .config import BASE

templates = Jinja2Templates(BASE / "templates")
templates.env.trim_blocks = templates.env.lstrip_blocks = True


def asset(path):
    """Adds the file time to the link, so browsers fetch a changed file."""
    return f"/static/{path}?v={int((BASE / 'static' / path).stat().st_mtime)}"


templates.env.globals["asset"] = asset
