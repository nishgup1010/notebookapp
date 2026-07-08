from typing import List, Optional
from pydantic import BaseModel, Field
from datetime import datetime


class User(BaseModel):
    id: Optional[str]
    username: str
    password_hash: str


class Note(BaseModel):
    id: Optional[str]
    user_id: str
    title: str
    body: str
    tags: List[str] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
