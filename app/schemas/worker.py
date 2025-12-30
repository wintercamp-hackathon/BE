from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class WorkerResponse(BaseModel):
    id: int
    worker_name: str 
    status: bool
    final_work: Optional[datetime]

    class Config:
        from_attributes = True 