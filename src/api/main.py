"""
Orchestrator Agent API

A FastAPI wrapper for the Orchestrator Agent built with Google ADK.
"""

import sys
import os

# Add parent directories to path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.dirname(current_dir)
sys.path.insert(0, src_dir)

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from models import ChatRequest, ChatResponse, HealthResponse, ErrorResponse

# Import the orchestrator agent
from agents.orchestrator.agent import root_agent

# Initialize FastAPI app
app = FastAPI(
    title="Orchestrator Agent API",
    description="A simple API for interacting with the Orchestrator Agent",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize session service and runner
session_service = InMemorySessionService()
runner = Runner(
    app_name="orchestrator_api",
    agent=root_agent,
    session_service=session_service
)


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(
        status="healthy",
        agent=root_agent.name
    )


@app.post(
    "/chat",
    response_model=ChatResponse,
    responses={500: {"model": ErrorResponse}}
)
async def chat(request: ChatRequest):
    """
    Send a message to the orchestrator agent and get a response.
    
    The agent can:
    - Hand off tasks to specialized sub-agents (like job_search_assistant)
    - Use tools directly (check_prime, check_weather, find_file_path, duckduckgo)
    """
    try:
        session_id = request.get_session_id()
        user_id = request.user_id
        
        # Get or create session
        session = await session_service.get_session(
            app_name="orchestrator_api",
            user_id=user_id,
            session_id=session_id
        )
        
        if session is None:
            session = await session_service.create_session(
                app_name="orchestrator_api",
                user_id=user_id,
                session_id=session_id
            )
        
        # Create the message content
        new_message = types.Content(
            role="user",
            parts=[types.Part(text=request.message)]
        )
        
        # Run the agent and collect response
        response_text = ""
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session.id,
            new_message=new_message
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if hasattr(part, 'text') and part.text:
                        response_text += part.text
        
        return ChatResponse(
            response=response_text.strip() or "No response generated.",
            session_id=session.id,
            user_id=user_id
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
