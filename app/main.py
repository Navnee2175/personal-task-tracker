from contextlib import asynccontextmanager
from datetime import date
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

from app.database import create_tables, get_connection

Priority = Literal["Low", "Medium", "High"]
TaskStatus = Literal["To Do", "In Progress", "Completed"]


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(default="", max_length=1000)
    due_date: Optional[date] = None
    priority: Priority = "Medium"
    status: TaskStatus = "To Do"


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(default="", max_length=1000)
    due_date: Optional[date] = None
    priority: Priority
    status: TaskStatus


class Task(TaskCreate):
    id: int
    created_at: str
    updated_at: str


def row_to_dict(row):
    return dict(row) if row else None


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield


app = FastAPI(
    title="Personal Task Tracker API",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def home():
    return {"message": "Personal Task Tracker API is running"}


@app.get("/tasks", response_model=list[Task])
def get_tasks():
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT *
            FROM tasks
            ORDER BY
                CASE priority
                    WHEN 'High' THEN 1
                    WHEN 'Medium' THEN 2
                    ELSE 3
                END,
                due_date ASC
            """
        ).fetchall()

    return [row_to_dict(row) for row in rows]


@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Task not found")

    return row_to_dict(row)


@app.post(
    "/tasks",
    response_model=Task,
    status_code=status.HTTP_201_CREATED,
)
def create_task(task: TaskCreate):
    title = task.title.strip()

    if not title:
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty",
        )

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (
                title,
                description,
                due_date,
                priority,
                status
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                title,
                task.description.strip(),
                task.due_date.isoformat() if task.due_date else None,
                task.priority,
                task.status,
            ),
        )

        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()

    return row_to_dict(row)


@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskUpdate):
    title = task.title.strip()

    if not title:
        raise HTTPException(
            status_code=400,
            detail="Task title cannot be empty",
        )

    with get_connection() as connection:
        existing_task = connection.execute(
            "SELECT id FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

        if existing_task is None:
            raise HTTPException(status_code=404, detail="Task not found")

        connection.execute(
            """
            UPDATE tasks
            SET
                title = ?,
                description = ?,
                due_date = ?,
                priority = ?,
                status = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (
                title,
                task.description.strip(),
                task.due_date.isoformat() if task.due_date else None,
                task.priority,
                task.status,
                task_id,
            ),
        )

        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

    return row_to_dict(row)


@app.patch("/tasks/{task_id}/complete", response_model=Task)
def complete_task(task_id: int):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET status = 'Completed',
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (task_id,),
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")

        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

    return row_to_dict(row)


@app.patch("/tasks/{task_id}/reopen", response_model=Task)
def reopen_task(task_id: int):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            UPDATE tasks
            SET status = 'To Do',
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (task_id,),
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")

        row = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

    return row_to_dict(row)


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_task(task_id: int):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,),
        )

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Task not found")

    return Response(status_code=status.HTTP_204_NO_CONTENT)