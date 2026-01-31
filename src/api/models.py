"""
Pydantic models for the Orchestrator Agent API.

Defines request and response schemas for the FastAPI endpoints.
"""

from typing import Optional
from pydantic import BaseModel, Field
import uuid


class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    
    message: str = Field(
        ...,
        description="The user's message or query to send to the agent",
        min_length=1,
        examples=["What is the weather in Tokyo?", "Check if 17 is a prime number"]
    )
    user_id: str = Field(
        default="default_user",
        description="Unique identifier for the user"
    )
    session_id: Optional[str] = Field(
        default=None,
        description="Session identifier for conversation continuity. Auto-generated if not provided."
    )

    def get_session_id(self) -> str:
        """Return session_id or generate a new one if not provided."""
        return self.session_id or str(uuid.uuid4())


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    
    response: str = Field(
        ...,
        description="The agent's response to the user's message"
    )
    session_id: str = Field(
        ...,
        description="The session identifier used for this conversation"
    )
    user_id: str = Field(
        ...,
        description="The user identifier"
    )


class HealthResponse(BaseModel):
    """Response model for health check endpoint."""
    
    status: str = Field(
        ...,
        description="Health status of the API",
        examples=["healthy"]
    )
    agent: str = Field(
        ...,
        description="Name of the loaded agent"
    )


class ErrorResponse(BaseModel):
    """Response model for error cases."""
    
    detail: str = Field(
        ...,
        description="Error message describing what went wrong"
    )
