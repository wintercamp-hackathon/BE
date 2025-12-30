from pydantic import BaseModel

class UploadPos(BaseModel):
    spot_name: str
    x_pos: float
    y_pos: float
    address: str
    pos_explain: str
    memo: str


class DeletePos(BaseModel):
    pos_id: int

class HeatMapPoint(BaseModel):
    x_pos: float
    y_pos: float
    level: int
