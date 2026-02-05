# Invoice Intelligence System

AI-powered document processing and intelligent querying system integrating LangChain, LangGraph, MCP, Neuro-Symbolic AI, and Advanced RAG.

## System Overview

Three independent microservices:
1. **Ingestion Service** (Port 8001) - Document upload and processing
2. **Query Service** (Port 8002) - Intelligent multi-source querying
3. **MCP Service** (Port 8000) - Agent tools backend

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Create `.env` file in root directory:
```env
GOOGLE_API_KEY=your_gemini_api_key
MONGODB_URI=your_mongodb_connection_string
AZURE_CV_ENDPOINT=your_azure_cv_endpoint
AZURE_CV_KEY=your_azure_cv_key
```

### 3. Start Services

**Terminal 1 - MCP Service:**
```bash
python mcp_service.py
```

**Terminal 2 - Ingestion Service:**
```bash
python ingestion_service.py
```

**Terminal 3 - Query Service:**
```bash
python query_service.py
```

### 4. Access Services
- Ingestion UI: http://localhost:8001
- Query UI: http://localhost:8002
- MCP Service: http://localhost:8000

## Project Structure

```
invoice-intelligence-system-v2/
├── config/
│   └── settings.py              # Centralized configuration
├── services/
│   ├── mongodb_service.py       # MongoDB operations
│   ├── rag_service.py           # RAG system
│   ├── agent_service.py         # LangChain agent
│   ├── workflow_service.py      # LangGraph orchestration
│   └── mcp_tools_service.py     # MCP tools
├── controllers/
│   ├── ingestion_controller.py  # Ingestion service (Port 8001)
│   └── query_controller.py      # Query service (Port 8002)
├── utils/
│   └── logger.py                # Logging utility
├── data/
│   ├── uploads/                 # Uploaded documents
│   └── vector_store/            # FAISS index
├── static/
│   ├── ingestion_ui/            # Ingestion UI files
│   └── query_ui/                # Query UI files
├── logs/
│   └── application.log          # Application logs
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (not in git)
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## Technology Stack

| Technology | Purpose |
|------------|---------|
| **LangChain** | Agent framework, RAG, embeddings |
| **LangGraph** | Workflow orchestration |
| **FastMCP** | Microservices for agent tools |
| **Neuro-Symbolic AI** | Business rule validation |
| **FAISS** | Vector store for semantic search |
| **MongoDB** | Structured data storage |
| **FastAPI** | REST API framework |
| **Gemini** | LLM for generation and structuring |

## Example Queries

### MongoDB Queries (HR Data)
```
How many resumes do we have?
Find candidates with Python skills
List all job descriptions
```

### RAG Queries (Invoice Data)
```
What is the total invoice amount?
Who is the vendor?
Show me all invoices from Acme Corporation
```

## API Endpoints

### Ingestion Service (Port 8001)
- `POST /upload` - Upload and process documents
- `GET /health` - Health check

### Query Service (Port 8002)
- `POST /query` - Ask questions in natural language
- `GET /health` - Health check

### MCP Service (Port 8000)
- Internal service - provides tools to other services

## Architecture

### How Technologies Are Integrated

#### 1. LangChain
- **Agent Framework**: `services/agent_service.py` - Tool-based agent with `create_agent()`
- **RAG System**: `services/rag_service.py` - Semantic search with embeddings
- **Tools**: MongoDB and RAG tools for agent

#### 2. LangGraph
- **Workflow Orchestration**: `services/workflow_service.py`
- **Conditional Routing**: Ingestion → OCR (if needed) → Structuring → Validation
- **State Management**: StateGraph with document processing pipeline

#### 3. FastMCP
- **Microservices**: `services/mcp_tools_service.py`
- **7 Agent Tools**: PDF processing, OCR, Excel, Word, structuring, validation
- **Tool Isolation**: Each tool is independent and reusable

#### 4. Neuro-Symbolic AI
- **Business Rules**: `services/mcp_tools_service.py` - `validate_invoice()`
- **5 Validation Rules**: Total calculation, positive amounts, required fields, date validity, line items consistency
- **Deterministic Logic**: No LLM hallucination in validation

#### 5. Advanced RAG
- **Semantic Search**: `services/rag_service.py`
- **FAISS Vector Store**: Persistent index for fast similarity search
- **Metadata Filtering**: Query by vendor, date, amount
- **Chunking Strategy**: Semantic chunking with overlap

### Data Flow

**Ingestion Flow:**
```
Upload → LangGraph Workflow → MCP Tools → Validation → RAG Indexing
```

**Query Flow:**
```
Question → LangChain Agent → Tool Selection (MongoDB/RAG) → Answer
```

## Key Features

✅ **True Agent Intelligence** - LangChain agent with tool selection  
✅ **Workflow Orchestration** - LangGraph conditional routing  
✅ **Microservices Architecture** - FastMCP tool isolation  
✅ **Deterministic Validation** - Neuro-symbolic business rules  
✅ **Semantic Search** - Advanced RAG with metadata filtering  
✅ **Multi-Source Querying** - Unified interface for MongoDB + RAG  
✅ **Production Ready** - Logging, error handling, separation of concerns  

