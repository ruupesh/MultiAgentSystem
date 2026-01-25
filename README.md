# MultiAgent Intelligence System

A sophisticated multi-agent orchestration framework built using the Google Agent Development Kit (ADK). This system features a central Supervisor (Orchestrator) that manages specialized sub-agents and a suite of custom tools to solve complex, multi-step tasks.

## Architecture

Please refer to the diagrams below to understand the system architecture and the flow of communication between agents, tools, and MCP servers.

### System Flow
![Architecture Diagram](diagrams/MultiAgent-MVP.png)

### ADK Web Interface
![Web UI Demo](diagrams/Demo-1.png)

## Core Components

The system is composed of two primary agent types:

1.  **Supervisor (Orchestrator)**: The "brain" of the operation. It handles request decomposition, planning, and delegation.
    *   For detailed information, see [src/agents/orchestrator/README.md](src/agents/orchestrator/README.md).
2.  **Job Search Assistant**: A specialized sub-agent that searches for job opportunities using MCP tools and persists data to disk.
    *   For detailed information, see [src/agents/job_search/README.md](src/agents/job_search/README.md).

## Tools and Services

-   **DuckDuckGo MCP Server**: Provides real-time web search and content fetching capabilities.
-   **Custom Tools**:
    -   `check_weather`: Real-time weather data retrieval.
    -   `check_prime`: Numerical analysis tool.
    -   `write_to_disk`: CSV data persistence.
    -   `find_file_path`: Local file system utility.

## Getting Started

### Prerequisites

-   Python 3.10+
-   Google ADK installed
-   An `.env` file with necessary API keys and model configurations.

### Installation

```powershell
# Install dependencies
pip install -r src/requirements.txt
```

### Running the System

To see the system in action, you typically run the sub-agents first and then launch the Orchestrator via the ADK web interface.

1.  **Start the Job Search Agent**:
    ```powershell
    cd src
    uvicorn agents.job_search.agent:a2a_app --host localhost --port 8001
    ```

2.  **Launch the Orchestrator (ADK Web)**:
    ```powershell
    # From project root
    adk web src/agents
    ```

For specific configuration and deep dives into each agent, please **refer to the individual README files** located in their respective directories under `src/agents/`.
