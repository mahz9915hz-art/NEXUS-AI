
import os
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash


password_hasher = PasswordHash.recommended()

JWT_ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 30


def get_secret_key():
    secret = os.getenv("JWT_SECRET_KEY")

    if not secret or len(secret) < 32:
        raise RuntimeError(
            "JWT_SECRET_KEY must contain at least 32 characters"
        )

    return secret


def hash_password(password):
    if not isinstance(password, str) or len(password) < 12:
        raise ValueError(
            "Password must contain at least 12 characters"
        )

    return password_hasher.hash(password)


def verify_password(password, hashed_password):
    return password_hasher.verify(
        password,
        hashed_password
    )


def create_access_token(user_id):
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + timedelta(
            minutes=TOKEN_EXPIRE_MINUTES
        )
    }

    return jwt.encode(
        payload,
        get_secret_key(),
        algorithm=JWT_ALGORITHM
    )


def verify_access_token(token):
    try:
        return jwt.decode(
            token,
            get_secret_key(),
            algorithms=[JWT_ALGORITHM]
        )
    except jwt.InvalidTokenError:
        return None
