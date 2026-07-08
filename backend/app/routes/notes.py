from fastapi import APIRouter, Depends, HTTPException, Header
from ..schemas import NoteCreate
from ..repositories.note_repo import NoteRepository
import jwt
from ..config import settings
from bson import ObjectId

router = APIRouter()
note_repo = NoteRepository()


def get_current_user(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="missing auth")
    token = authorization.split(" ")[-1]
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        return payload["sub"]
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="invalid token")


@router.post("/")
async def create_note(data: NoteCreate, user_id: str = Depends(get_current_user)):
    note = data.dict()
    note["user_id"] = user_id
    note["created_at"] = note["updated_at"] = None
    created = await note_repo.create(note)
    created["id"] = str(created.get("_id"))
    return created


@router.get("/")
async def list_notes(q: str = None, tags: str = None, user_id: str = Depends(get_current_user)):
    tag_list = tags.split(",") if tags else None
    items = await note_repo.list(user_id, tags=tag_list, q=q)
    for it in items:
        it["id"] = str(it.get("_id"))
    return items


@router.get("/{note_id}")
async def get_note(note_id: str, user_id: str = Depends(get_current_user)):
    note = await note_repo.get(note_id, user_id)
    if not note:
        raise HTTPException(status_code=404, detail="not found")
    note["id"] = str(note.get("_id"))
    return note


@router.put("/{note_id}")
async def update_note(note_id: str, data: NoteCreate, user_id: str = Depends(get_current_user)):
    updated = await note_repo.update(note_id, user_id, data.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="not found")
    updated["id"] = str(updated.get("_id"))
    return updated


@router.delete("/{note_id}")
async def delete_note(note_id: str, user_id: str = Depends(get_current_user)):
    await note_repo.delete(note_id, user_id)
    return {"deleted": True}
