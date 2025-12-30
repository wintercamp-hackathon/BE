from sqlalchemy.orm import Session
from app.models.user import User, Pos
from app.schemas.user import UserCreate
from app.schemas.pos import UploadPos
from app.schemas.user import UserLogin


def create_user(db: Session, user: UserCreate):
    db_user = User(
        name=user.name,
        password=user.password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, user_data: UserLogin):
    user = db.query(User).filter(User.name == user_data.name).first()
    
    if not user:
        return None

    if user.password != user_data.password:
        return None
        
    return user

def create_pos(db: Session, pos: UploadPos):
    db_pos = Pos(
        spot_name=pos.spot_name,
        x_pos=pos.x_pos,
        y_pos=pos.y_pos,
        address=pos.address,
        pos_explain=pos.pos_explain,
        memo=pos.memo
    )
    db.add(db_pos)
    db.commit()
    db.refresh(db_pos)
    return db_pos

def delete_pos(db: Session, pos_id: int):
    pos = db.query(Pos).filter(Pos.id == pos_id).first()
    if pos:
        db.delete(pos)
        db.commit()
    return pos

def get_heatmap(db: Session):
    return db.query(Pos).all()