from pydantic import BaseModel
from typing import Any, Dict

class RuleSchema(BaseModel):
    name: str
    description: str
    conditions: Dict[str, Any]
    severity: str