# DEPRECATED: This file is not used in the current implementation
# Database functionality has been moved to app/core/database.py
# which uses Motor (async MongoDB driver) with fallback to in-memory storage
#
# This file is kept for reference only and can be safely removed
# or used as a starting point if you want to add SQLAlchemy support in the future

def get_database():
    """Deprecated - use app.core.database.Database instead"""
    raise NotImplementedError("Use app.core.database.Database for database operations")

def create_tables():
    """Deprecated - MongoDB doesn't require schema creation"""
    raise NotImplementedError("MongoDB collections are created automatically")
