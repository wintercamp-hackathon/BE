from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.db import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    worker_profile = relationship("Worker", back_populates="user", uselist=False)

class Worker(Base):
    __tablename__ = "workers"
    id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    final_work = Column(DateTime)
    status = Column(Boolean, default=False)
    user = relationship("User", back_populates="worker_profile")

class Pos(Base):
    __tablename__ = "pos"

    id = Column(Integer, primary_key=True, index=True)
    x_pos = Column(Float, nullable=False)
    y_pos = Column(Float, nullable=False)
    level = Column(Integer)
    address = Column(String)
