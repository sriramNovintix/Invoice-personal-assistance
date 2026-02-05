"""
Entry point for MCP Service.
Run from project root: python run_mcp_service.py
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import and run the service
from services.mcp_tools_service import mcp
from config.settings import MCP_SERVICE_PORT

if __name__ == "__main__":
    print("=" * 60)
    print("Invoice Intelligence - MCP Service")
    print("=" * 60)
    print(f"\nStarting server on port {MCP_SERVICE_PORT}")
    print(f"\nAvailable tools:")
    print("   - process_pdf")
    print("   - process_image")
    print("   - process_excel")
    print("   - process_word")
    print("   - perform_ocr")
    print("   - structure_invoice")
    print("   - validate_invoice")
    print(f"\nServer URL: http://127.0.0.1:{MCP_SERVICE_PORT}")
    print("=" * 60)
    
    mcp.run(transport="http", host="127.0.0.1", port=MCP_SERVICE_PORT)
  