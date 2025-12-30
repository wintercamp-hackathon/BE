from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.db import get_db
from app.crud import user as crud_user
from app.schemas.user import UserCreate, UserResponse, UserLogin
from app.schemas.pos import UploadPos, HeatMapPoint
from app.schemas.worker import WorkerResponse
from app.models.user import User

router = APIRouter()


#User 관련
@router.post("/users/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=["Users"])
def signup(user: UserCreate, db: Session = Depends(get_db)):
    return crud_user.create_user(db=db, user=user)

@router.post("/login", tags=["Users"])
def login(user_credentials: UserLogin, db: Session = Depends(get_db)):
    user = crud_user.authenticate_user(db, user_credentials)
    if not user:
        raise HTTPException(status_code=401, detail="이름 또는 비밀번호가 잘못되었습니다.")
    return {"message": "로그인 성공!", "user_id": user.id}


#POS 관련
@router.post("/pos/", status_code=status.HTTP_201_CREATED, tags=["POS"])
def upload_location(pos: UploadPos, db: Session = Depends(get_db)):
    return crud_user.create_pos(db=db, pos=pos)

@router.get("/pos/heatmap", response_model=List[HeatMapPoint], tags=["POS"])
def get_heatmap_data(db: Session = Depends(get_db)):
    return crud_user.get_heatmap(db=db)

@router.delete("/pos/{pos_id}", tags=["POS"])
def remove_location(pos_id: int, db: Session = Depends(get_db)):
    deleted_pos = crud_user.delete_pos(db=db, pos_id=pos_id)
    if not deleted_pos:
        raise HTTPException(status_code=404, detail="해당 좌표를 찾을 수 없습니다.")
    return {"message": "삭제 완료", "id": pos_id}