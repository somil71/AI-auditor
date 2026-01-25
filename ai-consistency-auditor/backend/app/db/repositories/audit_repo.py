from typing import List
from app.models.audit_log import AuditLog
from app.core.database import database

# Shared in-memory store (used when MongoDB is not available)
_in_memory_audits = []

class AuditRepository:
    def __init__(self):
        if database.db:
            self.collection = database.db["audits"]
            self.use_mongo = True
        else:
            self.audits = _in_memory_audits  # Use shared store
            self.use_mongo = False

    async def save(self, audit: AuditLog):
        if self.use_mongo:
            await self.collection.insert_one(audit.dict())
        else:
            self.audits.append(audit)

    async def get_all(self) -> List[AuditLog]:
        if self.use_mongo:
            audits = await self.collection.find().to_list(length=None)
            return [AuditLog(**audit) for audit in audits]
        else:
            return self.audits

    async def get_by_id(self, audit_id: int) -> AuditLog:
        if self.use_mongo:
            audit = await self.collection.find_one({"id": audit_id})
            return AuditLog(**audit) if audit else None
        else:
            return next((audit for audit in self.audits if audit.id == audit_id), None)