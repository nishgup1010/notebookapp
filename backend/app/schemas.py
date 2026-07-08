from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class UserCreate(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class NoteCreate(BaseModel):
    title: str
    body: str
    tags: List[str] = []


class NoteOut(NoteCreate):
    id: Optional[str]
    user_id: str
    created_at: datetime
    updated_at: datetime
