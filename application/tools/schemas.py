from datetime import date
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, Field, field_validator, model_validator


class TaskPriority(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

class CreateTaskArgs(BaseModel):
    title: str = Field(description="Título da tarefa")
    description: str = Field(description="Descrição da tarefa")
    priority: str = Field(description="Prioridade da tarefa")
    due_date: date = Field(description="Data no formato YYYY-MM-DD")

class CreateTaskInput(BaseModel):
    title: str = Field(min_length=15, max_length=50)
    description: str = Field(min_length=20, max_length=200)
    priority: TaskPriority
    due_date: date


    @field_validator("title", "description")
    @classmethod
    def validate_not_black(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("O campo não pode conter apenas espaços")

        return value.strip()

    @field_validator("due_date")
    @classmethod
    def validate_due_date(cls, value: str) -> str:
        if value < date.today():
            raise ValueError("A data prevista não pode estar no passado")

        return value


class UpdateTaskArgs(BaseModel):
    task_id: str = Field(description="ID da tarefa")
    title: Optional[str] = Field(default=None, description="novo título da tarefa")
    description: Optional[str] = Field(default=None, description="nova descrição da tarefa")
    priority: Optional[str] = Field(default=None, description="Nova prioridade da tarefa")
    due_date: Optional[str] = Field(default=None, description="Nova data prevista no formato YYYY-MM-DD")

class UpdateTaskInput(BaseModel):
    task_id: str

    title: str | None = Field(default=None, min_length=15, max_length=50)
    description: str | None = Field(default=None, min_length=20, max_length=200)
    priority: TaskPriority | None = None
    due_date: date | None = None

    @field_validator("title", "description", mode="before")
    @classmethod
    def validate_not_blank(cls, value):
        if value is None:
            return value

        if not isinstance(value, str) or not value.strip():
            raise ValueError("O campo não pode conter apenas espaços.")

        return value.strip()

    @field_validator("due_date")
    @classmethod
    def validate_due_date(cls, value):
        if value is not None and value < date.today():
            raise ValueError("A data prevista não pode estar no passado.")

        return value

    @field_validator("task_id")
    @classmethod
    def validate_task_id(cls, value):
        return value


@model_validator(mode="after")
def validate_update_fields(self):
    if all(getattr(self, field) for field in ["title", "description", "priority", "due_date"]):
        raise ValueError("Você precisa informar pelo menos um campo para atualizar")

    return self