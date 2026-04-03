from typing import List 
from domain.models import Todo
from domain.ports import TodoRepositoryPort

class TodoService:
    def __init__(self, repository: TodoRepositoryPort):
        self.repository = repository

    def get_all(self) -> List[Todo]:
        return self.repository.list_todos()
    
    def add(self,title:str) -> Todo:
        todo = Todo(title=title)
        return self.repository.create_todo(todo)
    
    def complete(self, todo_id:int) -> Todo:
        return self.repository.complete_todo(todo_id)
    
