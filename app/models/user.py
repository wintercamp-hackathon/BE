from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.db import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    worker_profile = relationship("Worker", back_populates="user", uselist=False)

class Pos(Base):
    __tablename__ = "pos"

    spot_name = Column(String)
    id = Column(Integer, primary_key=True, index=True)
    x_pos = Column(Float, nullable=False)
    y_pos = Column(Float, nullable=False)
    level = Column(Integer)
    address = Column(String)
    address = Column(String)
    pos_explain = Column(String)
    memo = Column(String)   
