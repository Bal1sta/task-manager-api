from fastapi import APIRouter

from app.schemas.task import TaskCreate

router = APIRouter()
tasks = []
task_id_counter = 1

@router.get("/tasks")
def get_tasks():
    return {"tasks": tasks}

@router.post("/tasks")
def create_task(task: TaskCreate):
    task_data = task.model_dump()
    global task_id_counter
    task_data["id"] = task_id_counter

    tasks.append(task_data)
    task_id_counter += 1
    return task_data

@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return {"error": "Задача не найдена"}

@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return{"message": "Task deleted"}
    return {"error": "Задача не найдена"}