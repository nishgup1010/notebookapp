from fastapi import APIRouter, HTTPException, Depends
from ..schemas import UserCreate, Token
from ..repositories.user_repo import UserRepository
from passlib.hash import argon2
import jwt
from ..config import settings
from datetime import datetime, timedelta

router = APIRouter()
user_repo = UserRepository()


def create_tokens(user_id: str):
    now = datetime.utcnow()
    at_payload = {"sub": user_id, "exp": now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)}
    rt_payload = {"sub": user_id, "exp": now + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)}
    access = jwt.encode(at_payload, settings.SECRET_KEY, algorithm="HS256")
    refresh = jwt.encode(rt_payload, settings.SECRET_KEY, algorithm="HS256")
    return access, refresh


@router.post("/register", response_model=Token)
async def register(data: UserCreate):
    existing = await user_repo.find_by_username(data.username)
    if existing:
        raise HTTPException(status_code=400, detail="username exists")
    pw_hash = argon2.hash(data.password)
    user = {"username": data.username, "password_hash": pw_hash}
    created = await user_repo.create(user)
    access, refresh = create_tokens(str(created["_id"]))
    return {"access_token": access, "refresh_token": refresh}


@router.post("/login", response_model=Token)
async def login(data: UserCreate):
    user = await user_repo.find_by_username(data.username)
    if not user or not argon2.verify(data.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="invalid credentials")
    access, refresh = create_tokens(str(user["_id"]))
    return {"access_token": access, "refresh_token": refresh}
