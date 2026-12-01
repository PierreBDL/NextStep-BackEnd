"""Routes d'authentification : inscription, connexion, utilisateur courant."""

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.core.deps import CurrentUser, DbSession
from app.core.security import create_access_token, hash_password, verify_password
from app.models.user import User
from app.schemas.user import Token, UserCreate, UserLogin, UserRead

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post(
    "/register",
    response_model=UserRead,
    status_code=status.HTTP_201_CREATED,
    summary="Créer un compte",
)
async def register(data: UserCreate, db: DbSession) -> User:
    email = data.email.lower()

    existing = await db.scalar(select(User).where(User.email == email))
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Un compte existe déjà avec ce courriel",
        )

    user = User(
        first_name=data.first_name,
        last_name=data.last_name,
        email=email,
        hashed_password=hash_password(data.password),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


@router.post("/login", response_model=Token, summary="Se connecter")
async def login(data: UserLogin, db: DbSession) -> Token:
    user = await db.scalar(select(User).where(User.email == data.email.lower()))

    # Même message si le courriel ou le mot de passe est faux (ne pas révéler les comptes existants)
    if user is None or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Courriel ou mot de passe incorrect",
        )

    return Token(
        access_token=create_access_token(str(user.id)),
        user=UserRead.model_validate(user),
    )


@router.get("/me", response_model=UserRead, summary="Utilisateur connecté")
async def me(current_user: CurrentUser) -> User:
    return current_user
