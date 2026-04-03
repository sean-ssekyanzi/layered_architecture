import os
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import sessionmaker, declarative_base
from domain.models import Todo
from domain.ports import TodoRepositoryPort

Base = declarative_base()
engine = create_engine('sqlite:///.todos.db')
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

class TodoDB(Base):
    __tablename__ = 'todos'
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String, index=True)
    completed = Column(Boolean,default = False)

Base.metadata.create_all(bind=engine)

class SQLiteTodoRepository(TodoRepositoryPort):
    def __init__(self):
        self.session = SessionLocal()

    def list_todos(self):
        return [Todo.model_validate(todo) for todo in self.session.query(TodoDB).all()]
    
    def create_todo(self, todo:Todo):
        db_todo = TodoDB(title=todo.title,completed=todo.completed)
        self.session.add(db_todo)
        self.session.commit()
        self.session.refresh(db_todo)
        return Todo.model_validate(db_todo)

    def complete_todo(self,todo_id:int):
        db_todo = self.session.query(TodoDB).filter(TodoDB.id == todo_id).first()
        if not db_todo:
            raise ValueError("Todo not found")
        db_todo.completed = True
        self.session.commit()
        return Todo.model_validate(db_todo)
