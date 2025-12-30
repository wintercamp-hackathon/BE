# app/utils/authentication.py
from fastapi import HTTPException, status

def fake_verify_token(token: str):
    if token != "secret":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
