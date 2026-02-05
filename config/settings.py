"""
Configuration settings for the Invoice Intelligence System.
All environment variables and system configurations are centralized here.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ============================================================
# API KEYS
# ============================================================
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
MONGODB_URI = os.getenv("MONGODB_URI")
AZURE_CV_ENDPOINT = os.getenv("AZURE_CV_ENDPOINT")
AZURE_CV_KEY = os.getenv("AZURE_CV_KEY")

# ============================================================
# APPLICATION SETTINGS
# ============================================================
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Service Ports
INGESTION_SERVICE_PORT = int(os.getenv("INGESTION_SERVICE_PORT", 8001))
QUERY_SERVICE_PORT = int(os.getenv("QUERY_SERVICE_PORT", 8002))
MCP_SERVICE_PORT = int(os.getenv("MCP_SERVICE_PORT", 8000))

# Service Hosts
SERVICE_HOST = os.getenv("SERVICE_HOST", "0.0.0.0")

# ============================================================
# PATHS
# ============================================================
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
UPLOAD_DIR = DATA_DIR / "uploads"
VECTOR_DB_PATH = DATA_DIR / "vector_store"
LOG_FILE = BASE_DIR / "logs" / "application.log"
STATIC_DIR = BASE_DIR / "static"

# ============================================================
# RAG CONFIGURATION
# ============================================================
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 512))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 128))
TOP_K_RETRIEVAL = int(os.getenv("TOP_K_RETRIEVAL", 5))
TOP_K_RERANK = int(os.getenv("TOP_K_RERANK", 3))
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.7))

# ============================================================
# MODEL CONFIGURATION
# ============================================================
GEMINI_MODEL = "gemini-flash-latest"
EMBEDDING_MODEL = "models/text-embedding-004"

# ============================================================
# DATABASE CONFIGURATION
# ============================================================
MONGODB_DATABASE = "AI-HR"

# ============================================================
# CREATE DIRECTORIES
# ============================================================
DATA_DIR.mkdir(exist_ok=True)
UPLOAD_DIR.mkdir(exist_ok=True)
VECTOR_DB_PATH.mkdir(exist_ok=True)
(BASE_DIR / "logs").mkdir(exist_ok=True)
