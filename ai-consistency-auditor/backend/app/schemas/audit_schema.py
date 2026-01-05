from pydantic import BaseModel
from datetime import datetime
from typing import List

class AuditSchema(BaseModel):
    timestamp: datetime
    status: str
    violations_found: int
    violations: List[int]