from sqlalchemy.orm import Session
from app.models.user import User, Pos, Worker
from app.schemas.user import UserCreate
from app.schemas.pos import UploadPos
from app.schemas.user import UserLogin

def get_workers(db: Session):
    results = db.query(
        Worker.id,
        User.name.label("worker_name"),
        Worker.status,
        Worker.final_work
    ).join(User, Worker.id == User.id).all()
    
    return results

def create_worker_from_user(db: Session, user_id: int):
    db_worker = Worker(id=user_id, status=False)
    db.add(db_worker)
    db.commit()
    db.refresh(db_worker)
    return db_worker

def create_user(db: Session, user: UserCreate):
    db_user = User(
        password=user.password,
        name=user.name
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
        x_pos=pos.x_pos,
        y_pos=pos.y_pos,
        address=pos.address,
        level=0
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

def get_workers(db: Session):
    return db.query(Worker).all()

def update_status(db: Session, worker_id: int, status: bool):
    worker = db.query(Worker).filter(Worker.id == worker_id).first()
    if not worker:
        return None
    
    worker.status = status
    db.commit()
    db.refresh(worker)
    return worker