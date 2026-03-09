# Python ChatBot in LangGraph

A comprehensive chatbot project demonstrating various implementations using LangGraph, LangChain, and Streamlit. This project showcases different chatbot architectures including basic conversation, tool integration, RAG (Retrieval-Augmented Generation), database persistence, and Model Context Protocol (MCP) integration.

## Features

### Backend Implementations
- **Basic Chatbot** (`langgraph_backend.py`): Simple conversational AI with memory using LangGraph
- **Database Backend** (`langgraph_database_backend.py`): SQLite-based persistence for conversation history
- **Tool Integration** (`langgraph_tool_backend.py`): Calculator and web search tools
- **Async Chatbot** (`chatbot_async.py`): Asynchronous operations with tool support
- **MCP Backend** (`langgraph_mcp_backend.py`): Model Context Protocol integration for multi-server tool access
- **RAG Backend** (`langraph_rag_backend.py`): PDF document ingestion and retrieval-augmented generation using FAISS vector store

### Frontend Interfaces
- **Basic Frontend** (`streamlit_frontend.py`): Simple chat interface
- **Streaming Frontend** (`streamlit_frontend_streaming.py`): Real-time streaming responses
- **Threading Frontend** (`streamlit_frontend_threading.py`): Multi-threaded conversation handling
- **Database Frontend** (`streamlit_frontend_database.py`): Persistent chat with database storage
- **MCP Frontend** (`streamlit_frontend_mcp.py`): Interface for MCP-enabled chatbot
- **RAG Frontend** (`streamlit_rag_frontend.py`): Document upload and RAG-powered chat

## Prerequisites

- Python 3.8+
- OpenAI API key (for LLM functionality)
- Required Python packages (see `requirements.txt`)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd PythonChatBotInLangGraph
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
Create a `.env` file in the root directory with your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

### Running Different Chatbot Variants

1. **Basic Chatbot**:
```bash
streamlit run streamlit_frontend.py
```

2. **Streaming Chatbot**:
```bash
streamlit run streamlit_frontend_streaming.py
```

3. **Database-Persistent Chatbot**:
```bash
streamlit run streamlit_frontend_database.py
```

4. **Tool-Enabled Chatbot**:
```bash
streamlit run streamlit_frontend_threading.py
```

5. **MCP-Integrated Chatbot**:
```bash
streamlit run streamlit_frontend_mcp.py
```

6. **RAG Chatbot** (with PDF upload):
```bash
streamlit run streamlit_rag_frontend.py
```

### Backend Components

Each backend can be imported and used independently:

```python
from langgraph_backend import chatbot
# or
from langraph_rag_backend import chatbot as rag_chatbot
```

## Architecture

The project demonstrates different LangGraph patterns:

- **State Management**: TypedDict-based state with message history
- **Node Functions**: Modular processing nodes for different operations
- **Checkpointers**: Memory and SQLite-based persistence
- **Tool Integration**: Custom tools and LangChain community tools
- **Streaming**: Real-time response generation
- **RAG Pipeline**: Document ingestion, chunking, embedding, and retrieval

## Key Technologies

- **LangGraph**: Graph-based workflow orchestration
- **LangChain**: LLM framework and tool integration
- **Streamlit**: Web interface for chat applications
- **OpenAI GPT**: Language model backend
- **FAISS**: Vector similarity search for RAG
- **SQLite**: Database persistence
- **MCP**: Model Context Protocol for tool servers

## Project Structure

```
├── langgraph_backend.py              # Basic chatbot with memory
├── langgraph_database_backend.py     # SQLite-persistent chatbot
├── langgraph_tool_backend.py         # Tool-integrated chatbot
├── langraph_rag_backend.py           # RAG with PDF ingestion
├── langgraph_mcp_backend.py          # MCP-integrated chatbot
├── chatbot_async.py                  # Async chatbot implementation
├── streamlit_frontend*.py            # Various Streamlit interfaces
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

