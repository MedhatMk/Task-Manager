from datetime import date

from pydantic import BaseModel, Field, field_validator
from pydantic import ConfigDict
from enum import Enum

class Priority(str, Enum):
    HIGH = "high"
    NORMAL = "normal"


class CreateTask(BaseModel):
    title: str = Field(min_length = 3)
    user_id: int | None = None
    description: str | None = None
    completed: bool = False
    priority: Priority | None = None
    due_date: date | None = None


    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if not value.strip():
            raise ValueError("Title shouldn't be white spaces only")
        return value.strip()
    

class UpdateTask(BaseModel):
    title: str | None = None
    user_id: int | None = None
    description: str| None = None
    completed: bool | None = None
    priority: Priority | None = None
    due_date: date | None = None


    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if value is not None and not value.strip():
            raise ValueError("Title shouldn't be white spaces only")
        return value.strip() if value is not None else None

class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    user_id: int | None
    description: str | None
    completed: bool
    priority: Priority | None
    due_date: date | None

class CreateUser(BaseModel):
    name: str = Field(min_length=1, max_length=100)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name shouldn't be white spaces only")
        return value.strip()

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str

class UpdateUser(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if value is not None and not value.strip():
            raise ValueError("Name shouldn't be whitespace only")
        return value.strip() if value is not None else None