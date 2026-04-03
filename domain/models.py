from typing import Optional
from pydantic import BaseModel,ConfigDict


class Todo(BaseModel):
    id:Optional[int] = None
    title:str
    completed: bool = False

    model_config = ConfigDict(from_attributes=True)

    

