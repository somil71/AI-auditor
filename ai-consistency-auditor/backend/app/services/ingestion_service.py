# DEPRECATED: This service is not used in the current implementation
# Data ingestion is handled directly in app/api/routes/data.py
#
# This file is kept for reference if you want to add more complex
# data transformation or validation logic during ingestion

from typing import Dict, Any
import json

class IngestionService:
    """Deprecated service - data ingestion is handled in data.py route"""
    
    def __init__(self):
        pass

    def ingest_data(self, data: Dict[str, Any]) -> str:
        """Not implemented - use POST /api/v1/data/upload endpoint instead"""
        raise NotImplementedError(
            "Data ingestion is handled by the data upload endpoint. "
            "See app/api/routes/data.py for implementation."
        )

    def get_data(self, data_id: str) -> Dict[str, Any]:
        """Not implemented - use DataRepository instead"""
        raise NotImplementedError(
            "Data retrieval is handled by DataRepository. "
            "See app/db/repositories/data_repo.py for implementation."
        )
