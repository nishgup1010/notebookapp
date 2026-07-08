from ..db import get_db
from bson import ObjectId
from typing import List


class NoteRepository:
    def __init__(self):
        self._coll = get_db()["notes"]

    async def create(self, note: dict):
        res = await self._coll.insert_one(note)
        note["_id"] = res.inserted_id
        return note

    async def update(self, note_id: str, user_id: str, data: dict):
        await self._coll.update_one({"_id": ObjectId(note_id), "user_id": user_id}, {"$set": data})
        return await self._coll.find_one({"_id": ObjectId(note_id)})

    async def delete(self, note_id: str, user_id: str):
        await self._coll.delete_one({"_id": ObjectId(note_id), "user_id": user_id})

    async def get(self, note_id: str, user_id: str):
        return await self._coll.find_one({"_id": ObjectId(note_id), "user_id": user_id})

    async def list(self, user_id: str, tags: List[str] = None, q: str = None):
        filt = {"user_id": user_id}
        if tags:
            filt["tags"] = {"$in": tags}
        if q:
            filt["$or"] = [{"title": {"$regex": q, "$options": "i"}}, {"body": {"$regex": q, "$options": "i"}}]
        cursor = self._coll.find(filt).sort("updated_at", -1)
        return await cursor.to_list(length=100)
