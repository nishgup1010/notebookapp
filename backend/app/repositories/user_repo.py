from ..db import get_db
from ..models import User
from bson import ObjectId


class UserRepository:
    def __init__(self):
        self._coll = get_db()["users"]

    async def create(self, user: dict):
        res = await self._coll.insert_one(user)
        user["_id"] = res.inserted_id
        return user

    async def find_by_username(self, username: str):
        return await self._coll.find_one({"username": username})

    async def find_by_id(self, id: str):
        return await self._coll.find_one({"_id": ObjectId(id)})
