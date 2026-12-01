"""Schémas Pydantic d'entrée / sortie pour l'authentification."""

from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

# Chaîne nettoyée des espaces autour, non vide
Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]


class UserCreate(BaseModel):
    """Données envoyées par le formulaire d'inscription."""

    first_name: Name
    last_name: Name
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    """Données envoyées par le formulaire de connexion."""

    email: EmailStr
    password: str


class UserRead(BaseModel):
    """Utilisateur renvoyé au front (jamais le mot de passe)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    email: EmailStr
    created_at: datetime


class Token(BaseModel):
    """Réponse de connexion : jeton JWT + utilisateur connecté."""

    access_token: str
    token_type: str = "bearer"
    user: UserRead
