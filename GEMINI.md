# Project Overview

This project is a FastAPI-based web service that provides a chat interface for querying a product database. It uses a LangChain agent with `ollama` to understand and respond to user queries in natural language. The agent is equipped with tools to access the product database.

## Key Technologies

*   **Backend:** FastAPI, Python
*   **Database:** SQLAlchemy (assumed PostgreSQL from `sqlalchemy.dialects.postgresql`)
*   **LLM Integration:** LangChain, `langchain-ollama`
*   **API Specification:** The project uses `fastapi-mcp` to create tools for the LangChain agent.

## Architecture

The application is structured as follows:

*   `main.py`: The main entry point of the FastAPI application. It initializes the app and includes the API routers.
*   `api/`: Contains the API endpoints for the application.
    *   `chat.py`: The chat endpoint, which uses a LangChain agent to respond to user messages.
    *   `product.py`: CRUD endpoints for managing products.
    *   `items.py`: (Assumed) Another set of API endpoints.
*   `core/`: Core application logic.
    *   `database.py`: SQLAlchemy database setup and session management.
*   `models/`: SQLAlchemy database models.
    *   `product.py`: The `Product` model.
*   `schemas/`: Pydantic schemas for data validation.
    *   `product.py`: Pydantic models for product creation and response.
*   `mcp_backend/`: Contains FastAPI applications that serve as tools for the LangChain agent.
    *   `mcp_server_products.py`: Exposes the product database to the agent.
    *   `mcp_server_math.py`: (Assumed) Exposes math functions to the agent.

# Building and Running

## Installation

1.  Create a virtual environment:
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```
2.  Install the required packages. While a `requirements.txt` is not present, it can be inferred from the imports.
    ```bash
    pip install fastapi uvicorn sqlalchemy psycopg2-binary langchain langchain-ollama pydantic python-dotenv fastapi-mcp
    ```

## Running the Application

1.  **Run the MCP servers:**
    ```bash
    uvicorn mcp_backend.mcp_server_products:app --port 8001 &
    uvicorn mcp_backend.mcp_server_math:app --port 8002 &
    ```
2.  **Run the main application:**
    ```bash
    uvicorn main:app --port 8000 --reload
    ```

## Testing

To test the application, you can use the interactive API documentation provided by FastAPI at `http://localhost:8000/docs`.

To test the chat functionality, you can send a GET request to `http://localhost:8000/api/chat/chatbot?message=<your message>`.

# Development Conventions

*   **Database Migrations:** The project uses `alembic` for database migrations. To create a new migration, use `alembic revision --autogenerate -m "message"`. To apply migrations, use `alembic upgrade head`.
*   **Dependency Management:** The project uses a `.venv` directory for a virtual environment. A `requirements.txt` file should be created and maintained to track project dependencies.
*   **Styling:** The code appears to follow standard Python conventions (PEP 8).
