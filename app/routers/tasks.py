from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.database import get_db
from app.models import Task, User
from app.schemas import TaskResponse, CreateTask, UpdateTask
from collections.abc import Sequence
from app.services.task_service import calculate_priority



router = APIRouter()

@router.get('/', response_model=list[TaskResponse])
def get_tasks(db: Session = Depends(get_db)) -> Sequence[Task]:

    tasks = db.scalars(select(Task)).all()
    return tasks

@router.post('/', response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: CreateTask, db: Session = Depends(get_db))->Task:

    if task.user_id is not None:
        user_exists = db.scalars(select(User).where(User.id == task.user_id)).first()
        if not user_exists:
            raise HTTPException(status_code=404, detail="User not found")



    priority = task.priority or calculate_priority(task.title)
    new_task = Task(**task.model_dump( exclude={"priority"}),priority=priority)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@router.get('/{task_id}', response_model=TaskResponse)
def get_task(task_id:int, db:Session = Depends(get_db)) -> Task:
    task = db.scalars(select(Task).where(Task.id == task_id)).first()
    if  task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch('/{task_id}', response_model=TaskResponse)
def update_task(utask: UpdateTask, task_id: int, db: Session = Depends(get_db)) -> Task:
    
    task = db.scalars(select(Task).where(Task.id == task_id)).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    
    if utask.user_id is not None:
        user_exists = db.scalars(select(User).where(User.id == utask.user_id)).first()  
        if not user_exists:
            raise HTTPException(status_code=404, detail="User not found")
    
        
    updated_data = utask.model_dump(exclude_unset=True)
    if updated_data.get("priority") is None and "priority" in updated_data:
        updated_data["priority"] = "normal"

    for key, value in updated_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)
    return task

@router.delete('/{task_id}')
def delete_task(task_id:int,  db: Session = Depends(get_db)):

    task = db.scalars(select(Task).where(Task.id == task_id)).first()

    if task is None:
        raise HTTPException(status_code=404, detail="Task is not found!")

    db.delete(task)
    db.commit()

    return {"message":"Task was Deleted Successfully!"}
