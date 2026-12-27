"""Dashboard login."""
import time

import bcrypt
from fastapi import HTTPException, Request

MAX_TRIES, WAIT = 5, 15 * 60  # five wrong passwords, then wait 15 minutes
failed = {}


def hash_password(password):
    return bcrypt.hashpw(password.encode()[:72], bcrypt.gensalt()).decode()


def check_password(password, hashed):
    return bcrypt.checkpw(password.encode()[:72], hashed.encode())


def too_many_tries(ip):
    failed[ip] = [t for t in failed.get(ip, []) if t > time.time() - WAIT]
    return len(failed[ip]) >= MAX_TRIES


def require_login(request: Request):
    if "user" not in request.session:
        raise HTTPException(303, headers={"Location": "/admin/login"})
