from pydantic import BaseModel
from typing import Any, Dict

class Rule(BaseModel):
    id: int
    name: str
    description: str
    conditions: Dict[str, Any]
    severity: str  # "low", "medium", "high"