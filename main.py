from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, RedirectResponse
import uuid

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Mock database
tasks = []

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "tasks": tasks}
    )

@app.post("/add")
async def add_task(title: str = Form(...), priority: str = Form(...), date: str = Form(None)):
    tasks.append({
        "id": str(uuid.uuid4()),
        "title": title,
        "priority": priority,
        "date": date,
        "completed": False
    })
    return RedirectResponse("/", status_code=303)

@app.post("/complete/{task_id}")
async def complete_task(task_id: str):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
    return RedirectResponse("/", status_code=303)

@app.post("/delete/{task_id}")
async def delete_task(task_id: str):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return RedirectResponse("/", status_code=303)