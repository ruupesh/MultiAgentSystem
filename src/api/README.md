# Orchestrator Agent API

A simple FastAPI wrapper for the Orchestrator Agent built with Google ADK.

## Prerequisites

- Python 3.10+
- Google API Key or configured LiteLLM model
- Dependencies installed from `requirements.txt`

## Quick Start

### 1. Install Dependencies

```bash
cd src
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the `src` folder (or set environment variables):

```env
GOOGLE_API_KEY=your_google_api_key_here
AGENT_MODEL=gemini/gemini-2.0-flash
```

### 3. Start the API Server

```bash
cd src/api
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Or using Python directly:

```bash
python main.py
```

The server will start at `http://localhost:8000`

## API Endpoints

### Health Check

```
GET /health
```

Returns the health status of the API.

**Response:**
```json
{
    "status": "healthy",
    "agent": "Supervisor"
}
```

### Chat with Agent

```
POST /chat
```

Send a message to the orchestrator agent and get a response.

**Request Body:**
```json
{
    "message": "What is the weather in Tokyo?",
    "user_id": "user_123",
    "session_id": "session_abc"
}
```

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `message` | string | Yes | The user's message/query |
| `user_id` | string | No | User identifier (default: "default_user") |
| `session_id` | string | No | Session identifier (auto-generated if not provided) |

**Response:**
```json
{
    "response": "The weather in Tokyo is currently sunny with 22°C.",
    "session_id": "session_abc",
    "user_id": "user_123"
}
```

## Testing with Postman or REST Client

### Example 1: Health Check

```
GET http://localhost:8000/health
```

### Example 2: Simple Chat

```
POST http://localhost:8000/chat
Content-Type: application/json

{
    "message": "Hello, what can you do?"
}
```

### Example 3: Chat with Session

```
POST http://localhost:8000/chat
Content-Type: application/json

{
    "message": "Check if 17 is a prime number",
    "user_id": "test_user",
    "session_id": "my_session_001"
}
```

### Example 4: Using cURL

```bash
# Health check
curl http://localhost:8000/health

# Chat
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is 2 + 2?"}'
```

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Notes

- The API uses in-memory session storage. Sessions are lost when the server restarts.
- For production use, consider adding authentication and persistent session storage.
- The agent supports sub-agents (like job_search_assistant) and various tools.
