"""
Entry point for Ingestion Service.
Run from project root: python run_ingestion_service.py
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import and run the service
if __name__ == "__main__":
    import uvicorn
    from controllers.ingestion_controller import app
    from config.settings import SERVICE_HOST, INGESTION_SERVICE_PORT
    
    print("=" * 60)
    print("Invoice Intelligence - Ingestion Service")
    print("=" * 60)
    print(f"\nStarting on http://{SERVICE_HOST}:{INGESTION_SERVICE_PORT}")
    print(f"\nAccess UI: http://localhost:{INGESTION_SERVICE_PORT}")
    print("=" * 60)
    
    uvicorn.run(app, host=SERVICE_HOST, port=INGESTION_SERVICE_PORT)
