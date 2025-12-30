from fastapi import FastAPI
from app.db import Base, engine
from app.models import user as user_model 
from app.routers import user as user_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_router.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "API Server is running"}