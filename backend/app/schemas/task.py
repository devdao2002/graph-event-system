from pydantic import BaseModel
from typing import List, Optional

class TaskCreate(BaseModel):
    title: str
    depends_on: Optional[List[int]] = []