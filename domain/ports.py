from abc import ABC, abstractmethod
from typing import List
from .models import Todo

class TodoRepositoryPort(ABC):
    @abstractmethod
    def list_todos(self)-> List[Todo]:
        pass
    
    @abstractmethod
    def create_todo(self, todo:Todo) -> Todo:
        pass

    @abstractmethod
    def complete_todo(self,todo_id:int) -> Todo:
        pass