from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models import User
from app.schemas import CreateUser, UserResponse, UpdateUser, TaskResponse
from collections.abc import Sequence

router = APIRouter()


@router.get('/', response_model=list[UserResponse])
def get_user(db: Session = Depends(get_db)) -> Sequence[User]:

    users = db.scalars(select(User)).all()
    return users

@router.post('/', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: CreateUser, db: Session = Depends(get_db)) -> User:
    new_user = User(name=user.name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/{user_id}', response_model=UserResponse)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)) -> User:
    user = db.scalars(select(User).where(User.id == user_id)).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.patch('/{user_id}', response_model=UserResponse)
def update_user(
    updated_user: UpdateUser,
    user_id: int,
    db: Session = Depends(get_db)
) -> User:
    user = db.scalars(select(User).where(User.id == user_id)).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    updated_data = updated_user.model_dump(exclude_unset=True)

    for key, value in updated_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user

@router.delete('/{user_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)) -> None:
    user = db.scalars(select(User).where(User.id == user_id)).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()

@router.get('/{user_id}/tasks', response_model=list[TaskResponse])
def get_tasks(user_id: int, db:Session = Depends(get_db)):
    user = db.scalars(select(User).where(User.id == user_id)).first()

    if user is None:
        raise HTTPException(status_code= 404, detail="User doesn't exist!")

    return user.tasks
