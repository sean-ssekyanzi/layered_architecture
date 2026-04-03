from dotenv import load_dotenv
import os
from fastapi import FastAPI, HTTPException
from domain.models import Todo
from adapters.repositories import InmemoryTodoRepository
from application.usecases import TodoService
from adapters.sqllite_repository import SQLiteTodoRepository

load_dotenv()

repository_type = os.getenv("REPOSITORY_TYPE","memory")

if repository_type == 'sqlite':
    repository = SQLiteTodoRepository()
else:
    repository = InmemoryTodoRepository() 


app = FastAPI()

# repository = InmemoryTodoRepository()
service = TodoService(repository)

@app.get("/todos", response_model=list[Todo])
def list_todos():
    return service.get_all()

@app.post("/todos", response_model=Todo)
def create_todo(todo:Todo):
    return service.add(todo.title)

@app.post("/todos/{todo_id}/complete", response_model=Todo)
def complete_todo(todo_id:int):
    try:
        return service.complete(todo_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Todo not found")