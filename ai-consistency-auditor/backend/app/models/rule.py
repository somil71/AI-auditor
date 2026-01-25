from pydantic import BaseModel
from typing import Any, Dict, Union

class Rule(BaseModel):
    id: Union[str, int]  # Support both UUID strings and legacy int IDs
    name: str
    description: str
    conditions: Dict[str, Any]
    severity: str  # "low", "medium", "high"
