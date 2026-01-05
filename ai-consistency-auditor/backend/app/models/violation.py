from pydantic import BaseModel
from typing import Any, Dict

class Violation(BaseModel):
    id: int
    rule_id: int
    data_id: str
    audit_id: int
    description: str
    severity: str
    details: Dict[str, Any]