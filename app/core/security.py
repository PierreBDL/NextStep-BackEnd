"""Hash des mots de passe et jetons JWT."""

from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from app.core.config import settings

# Argon2 (algorithme recommandé par défaut par pwdlib)
password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)


def create_access_token(subject: str) -> str:
    """Crée un JWT signé contenant l'id de l'utilisateur (`sub`)."""
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.token_expire_min)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


def decode_access_token(token: str) -> str | None:
    """Renvoie le `sub` du jeton, ou None s'il est invalide / expiré."""
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
    except jwt.InvalidTokenError:
        return None
    return payload.get("sub")
