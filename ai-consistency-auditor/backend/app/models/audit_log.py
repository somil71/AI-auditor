from pydantic import BaseModel
from datetime import datetime
from typing import List, Union

class AuditLog(BaseModel):
    id: Union[str, int]  # Support both UUID strings and legacy int IDs
    timestamp: datetime
    status: str  # "running", "completed", "failed"
    violations_found: int
    violations: List[Union[str, int]]  # List of violation IDs
