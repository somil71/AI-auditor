from typing import List
from app.models.violation import Violation
from app.core.database import database

# Shared in-memory store (used when MongoDB is not available)
_in_memory_violations = []

class ViolationRepository:
    def __init__(self):
        if database.db:
            self.collection = database.db["violations"]
            self.use_mongo = True
        else:
            self.violations = _in_memory_violations  # Use shared store
            self.use_mongo = False

    async def save(self, violation: Violation):
        if self.use_mongo:
            await self.collection.insert_one(violation.dict())
        else:
            self.violations.append(violation)

    async def get_all(self) -> List[Violation]:
        if self.use_mongo:
            violations = await self.collection.find().to_list(length=None)
            return [Violation(**v) for v in violations]
        else:
            return self.violations

    async def get_by_audit_id(self, audit_id: int) -> List[Violation]:
        if self.use_mongo:
            violations = await self.collection.find({"audit_id": audit_id}).to_list(length=None)
            return [Violation(**v) for v in violations]
        else:
            return [v for v in self.violations if v.audit_id == audit_id]