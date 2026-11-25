from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repository import users as users_repository
from app.schemas import UserRequest, UserResponse


def create_user(db: Session, user: UserRequest) -> UserResponse:
    if users_repository.get_user(db, user.login):
        raise HTTPException(
            status_code=400, detail=f"User '{user.login}' already exist"
        )

    user = users_repository.create_user(db, user.login)
    db.commit()
    return UserResponse.model_validate(user)
