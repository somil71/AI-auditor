from pydantic import BaseModel
from typing import Any, Dict
from datetime import datetime

class DataSchema(BaseModel):
    id: str
    timestamp: datetime
    data: Dict[str, Any]
    version: str