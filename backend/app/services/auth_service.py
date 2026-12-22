from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.user import User
from app.schemas.user import UserRegister


def register_user(db: Session, user_data: UserRegister) -> User:
    email = str(user_data.email).strip().lower()
    name = user_data.name.strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    existing_user = db.scalar(
        select(User).where(User.email == email)
    )

    if existing_user:
        raise ValueError("Email is already registered.")

    user = User(
        name=name,
        email=email,
        password_hash=hash_password(user_data.password),
        role="citizen",
    )

    db.add(user)

    try:
        db.commit()
        db.refresh(user)
    except IntegrityError:
        db.rollback()
        raise ValueError("Email is already registered.")

    return user
