from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
import json
import uuid
from datetime import datetime

from app.db.repositories.data_repo import DataRepository
from app.schemas.data_schema import DataSchema

router = APIRouter()
data_repo = DataRepository()

@router.post("/upload")
async def upload_data(file: UploadFile = File(...)):
    """
    Upload JSON data file and store it as a data state
    """
    try:
        # Read file content
        content = await file.read()
        data_text = content.decode('utf-8')

        # Parse JSON
        data = json.loads(data_text)

        # Create data state
        data_id = str(uuid.uuid4())
        data_state = {
            "id": data_id,
            "timestamp": datetime.utcnow(),
            "data": data,
            "version": "1.0",
            "filename": file.filename
        }

        # Save to repository
        data_repo.save(data_id, data_state)

        return {
            "data_id": data_id,
            "status": "uploaded",
            "filename": file.filename,
            "message": "Data uploaded successfully"
        }

    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON file")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@router.get("/")
async def get_data():
    """
    Get all stored data states
    """
    try:
        data_states = await data_repo.get_all()
        return {"data": data_states, "count": len(data_states)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve data: {str(e)}")

@router.get("/{data_id}")
async def get_data_by_id(data_id: str):
    """
    Get specific data state by ID
    """
    try:
        data_state = await data_repo.get(data_id)
        if not data_state:
            raise HTTPException(status_code=404, detail="Data not found")

        return data_state
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve data: {str(e)}")