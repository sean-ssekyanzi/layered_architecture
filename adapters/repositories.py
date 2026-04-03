from domain.models import Todo
from domain.ports import TodoRepositoryPort
from typing import List

class InmemoryTodoRepository(TodoRepositoryPort):
    def __init__(self):
        self.todos = []
        self.counter = 1

    def list_todos(self) -> List[Todo]:
        return self.todos
    
    def create_todo(self, todo:Todo) -> Todo:
        todo.id = self.counter
        self.counter += 1
        self.todos.append(todo)
        return todo

    def complete_todo(self, todo_id: int) -> Todo:
        for todo in self.todos:
            if todo.id == todo_id:
                todo.completed = True
                return todo
        raise ValueError("Todo not found")