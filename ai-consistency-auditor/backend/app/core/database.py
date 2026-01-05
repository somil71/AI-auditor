from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import ConnectionFailure
import os

class Database:
    client: AsyncIOMotorClient = None
    db = None

    @classmethod
    async def connect_db(cls):
        mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017")
        cls.client = AsyncIOMotorClient(mongo_url)
        try:
            # Test connection
            await cls.client.admin.command('ping')
            cls.db = cls.client["ai_consistency_auditor"]
            print("Connected to MongoDB")
        except Exception as e:
            print(f"Failed to connect to MongoDB: {e}. Using in-memory storage.")
            cls.db = None

    @classmethod
    async def close_db(cls):
        if cls.client:
            cls.client.close()
            print("Disconnected from MongoDB")

database = Database()