from sqlalchemy import Integer, String, Text, Boolean, ForeignKey
from app.database import Base
from datetime import date
from sqlalchemy.orm import Mapped, mapped_column, relationship


class Task(Base):
    __tablename__  = "tasks"

    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable= False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    priority: Mapped[str] = mapped_column(String, default="normal")
    due_date: Mapped[date | None] = mapped_column(nullable=True)
    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)  # Optional user_id field
    user: Mapped["User"] = relationship(back_populates="tasks")  # Relationship to User model

class User(Base):
    __tablename__ = "users"
    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    name:Mapped[str] = mapped_column(String(100), nullable=False)
    tasks: Mapped[list[Task]] = relationship(back_populates="user")  # Relationship to Task model


