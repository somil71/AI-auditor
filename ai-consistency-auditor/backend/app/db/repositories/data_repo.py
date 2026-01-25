from typing import List, Dict, Any
from app.core.database import database

# Shared in-memory data store (used when MongoDB is not available)
_in_memory_data_store = {}

class DataRepository:
    def __init__(self):
        if database.db:
            self.collection = database.db["data_states"]
            self.use_mongo = True
        else:
            self.data_store = _in_memory_data_store  # Use shared store
            self.use_mongo = False

    async def save(self, data_id: str, data: Dict[str, Any]):
        if self.use_mongo:
            data["_id"] = data_id
            await self.collection.insert_one(data)
        else:
            self.data_store[data_id] = data

    async def get(self, data_id: str) -> Dict[str, Any]:
        if self.use_mongo:
            return await self.collection.find_one({"_id": data_id})
        else:
            return self.data_store.get(data_id, {})

    async def get_all(self) -> List[Dict[str, Any]]:
        if self.use_mongo:
            data_list = await self.collection.find().to_list(length=None)
            return data_list
        else:
            return list(self.data_store.values())