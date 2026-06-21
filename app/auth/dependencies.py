from jose import jwt, JWTError

from fastapi import Depends
from fastapi import HTTPException

from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.user import User

from app.config import (
    SECRET_KEY,
    ALGORITHM
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials"
    )

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email = payload.get("sub")

        if email is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if user is None:
        raise credentials_exception

    return user

from fastapi import HTTPException


def require_admin(
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return current_user


def require_doctor(
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.role != "doctor":
        raise HTTPException(
            status_code=403,
            detail="Doctor access required"
        )

    return current_user


def require_patient(
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.role != "patient":
        raise HTTPException(
            status_code=403,
            detail="Patient access required"
        )

    return current_user