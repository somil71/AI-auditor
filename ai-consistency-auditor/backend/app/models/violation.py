from pydantic import BaseModel
from typing import Any, Dict, Union

class Violation(BaseModel):
    id: Union[str, int]  # Support both UUID strings and legacy int IDs
    rule_id: Union[str, int]
    data_id: str
    audit_id: Union[str, int]
    description: str
    severity: str
    details: Dict[str, Any]
