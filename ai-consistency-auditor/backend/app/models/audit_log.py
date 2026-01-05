from pydantic import BaseModel
from datetime import datetime
from typing import List

class AuditLog(BaseModel):
    id: int
    timestamp: datetime
    status: str  # "running", "completed", "failed"
    violations_found: int
    violations: List[int]  # List of violation IDs