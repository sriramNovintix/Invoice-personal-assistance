"""
MongoDB Service Layer
Handles all MongoDB database operations for HR data.
"""

import json
from typing import Dict, Any, List, Optional
from pymongo import MongoClient
from utils.logger import setup_logger
from config.settings import MONGODB_URI, MONGODB_DATABASE

logger = setup_logger("MONGODB_SERVICE")


class MongoDBService:
    """Service class for MongoDB operations."""
    
    def __init__(self):
        """Initialize MongoDB connection."""
        self.client = None
        self.db = None
        
        if MONGODB_URI:
            try:
                self.client = MongoClient(MONGODB_URI)
                self.db = self.client[MONGODB_DATABASE]
                logger.info(f"action=mongodb_connected database={MONGODB_DATABASE}")
            except Exception as e:
                logger.error(f"action=mongodb_connection_failed error={str(e)}")
        else:
            logger.warning("action=mongodb_not_configured")
    
    def is_connected(self) -> bool:
        """Check if MongoDB is connected."""
        return self.db is not None
    
    def list_collections(self) -> List[str]:
        """List all collections in the database."""
        if not self.is_connected():
            return []
        return self.db.list_collection_names()
    
    def count_documents(self, collection_name: str) -> int:
        """Count documents in a collection."""
        if not self.is_connected():
            return 0
        return self.db[collection_name].count_documents({})
    
    def find_all(self, collection_name: str, limit: int = 10) -> List[Dict]:
        """Find all documents in a collection."""
        if not self.is_connected():
            return []
        
        documents = list(self.db[collection_name].find({}).limit(limit))
        
        # Convert ObjectId to string
        for doc in documents:
            if '_id' in doc:
                doc['_id'] = str(doc['_id'])
        
        return documents
    
    def search_by_field(self, collection_name: str, field_name: str, 
                       field_value: str, limit: int = 10) -> List[Dict]:
        """Search documents by field value (case-insensitive regex)."""
        if not self.is_connected():
            return []
        
        query = {field_name: {"$regex": field_value, "$options": "i"}}
        documents = list(self.db[collection_name].find(query).limit(limit))
        
        # Convert ObjectId to string
        for doc in documents:
            if '_id' in doc:
                doc['_id'] = str(doc['_id'])
        
        return documents
    
    def search_by_skills(self, skill: str, limit: int = 10) -> List[Dict]:
        """Search resumes by skill."""
        if not self.is_connected():
            return []
        
        query = {
            "$or": [
                {"skills": {"$regex": skill, "$options": "i"}},
                {"technical_skills": {"$regex": skill, "$options": "i"}},
                {"Skills": {"$regex": skill, "$options": "i"}},
                {"parsed_resume_json.skills": {"$regex": skill, "$options": "i"}}
            ]
        }
        
        documents = list(self.db["resumes"].find(query).limit(limit))
        
        # Convert ObjectId to string
        for doc in documents:
            if '_id' in doc:
                doc['_id'] = str(doc['_id'])
        
        return documents
    
    def get_database_schema(self) -> Dict[str, Any]:
        """Get database schema information."""
        if not self.is_connected():
            return {"status": "not_connected"}
        
        schema = {
            "database": MONGODB_DATABASE,
            "collections": {},
            "total_documents": 0
        }
        
        for collection_name in self.list_collections():
            count = self.count_documents(collection_name)
            schema["collections"][collection_name] = {"count": count}
            schema["total_documents"] += count
        
        return schema
