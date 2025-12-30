from pydantic import BaseModel

class UploadPos(BaseModel):
    x_pos: float
    y_pos: float
    address: str

class DeletePos(BaseModel):
    pos_id: int

class HeatMapPoint(BaseModel):
    x_pos: float
    y_pos: float
    level: int
