from fastapi import APIRouter, HTTPException

from app.schemas.task import TaskCreate

router = APIRouter()
tasks = []
task_id_counter = 1


@router.get("/tasks")
def get_tasks():
    # return {"tasks": tasks}
    return {
        "status": "success",
        "data": tasks,
    }


@router.post("/tasks")
def create_task(task: TaskCreate):
    task_data = task.model_dump()
    global task_id_counter
    task_data["id"] = task_id_counter

    tasks.append(task_data)
    task_id_counter += 1
    # return task_data
    return {
        "status": "success",
        "data": task_data,
    }


@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            # return task
            return {
                "status": "success",
                "data": task,
            }
    # return {"error": "Задача не найдена"}
    raise HTTPException(status_code=404, detail="Задача не найдена")


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            # return{"message": "Task deleted"}
            return {
                "status": "success",
                "data": task,
            }
    # return {"error": "Задача не найдена"}
    raise HTTPException(status_code=404, detail="Задача не найдена")


@router.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskCreate):
    task_data = task.model_dump()
    task_data["id"] = task_id

    for index, old_task in enumerate(tasks):
        if old_task["id"] == task_id:
            tasks[index] = task_data
            # return task_data
            return {
                "status": "success",
                "data": task_data,
            }
    # return {"error": "Задача не найдена"}
    raise HTTPException(status_code=404, detail="Задача не найдена")