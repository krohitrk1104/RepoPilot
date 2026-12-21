# RepoPilot

RepoPilot is an AI-assisted GitHub repository management project. Its goal is to let a user ask questions and request repository tasks in natural language, then see clear results in a web interface.

The project is being built as a prototype. The current frontend is a React demo, the FastAPI backend provides authentication and demo repository data, and the MCP server currently exposes a connectivity check. Live GitHub access and the full AI-driven workflow are planned next steps.

## What is MCP?

**MCP** stands for **Model Context Protocol**. It is an open protocol that gives AI applications a consistent way to connect to external tools and context. An MCP server can describe capabilities, such as tools or resources, and an MCP client can discover and use them.

For example, an MCP server could offer tools to list repositories, read a file, inspect a pull request, or start a GitHub Actions workflow. The AI application can discover the available tools and their input formats rather than relying on a custom integration for every tool.

MCP defines how the client and server communicate; it does not itself provide GitHub access, decide whether a user is authorized, or guarantee that an AI response is correct. Those responsibilities belong to the application and server implementation.

## Why RepoPilot uses MCP

RepoPilot plans to use MCP as the connection between its backend AI orchestration and a dedicated GitHub capability server:

1. A user asks a question or describes a task in the React interface.
2. The backend handles the request and, when needed, uses an MCP client to discover and call a suitable tool.
3. The RepoPilot MCP server validates the request and is intended to access GitHub through a controlled adapter.
4. The backend presents the result in natural language and the interface.

This keeps the UI, application logic, AI orchestration, and GitHub operations in separate components. The planned design also includes server-side permission checks and explicit approval for actions that change GitHub data. At the current prototype stage, these GitHub operations and approval flows are not yet implemented.

## Project components

| Folder | Purpose | Current state |
| --- | --- | --- |
| `Client/` | React and Vite web interface | Interactive demo with sample responses |
| `server/` | FastAPI application, sessions, and repository endpoints | Local authentication and demo repository data |
| `MCP_Server/` | Python MCP server | `health` tool using the MCP stdio transport |
| `Docs/` | Requirements, architecture, MCP server specification, and roadmap | Project design and planned capabilities |

## Run locally

Each component has more detailed instructions in its own guide. Start each service in a separate PowerShell terminal.

### 1. Start the MCP server check

Follow [MCP server setup](MCP_Server/Steps.md). It creates a Python virtual environment, installs the pinned MCP SDK, and runs a smoke check that discovers and calls the `health` tool.

### 2. Start the backend

Follow [backend setup](server/Steps.md). The API can run with FastAPI/Uvicorn or the included Python development runner. The backend guide also explains how to create a local development session and try the API endpoints.

### 3. Start the frontend

Follow [frontend setup](Client/Steps.md). It installs the npm dependencies and starts the Vite development server, usually at `http://localhost:5173/`.

## Project documentation

- [System architecture](Docs/02_System_Architecture.md)
- [MCP server module specification](Docs/03_MCP_Server_Module_Specification.md)
- [Execution roadmap](Docs/04_Execution_Roadmap.md)
- [Requirements and SRS](Docs/01_Project_Requirements_and_SRS%20%281%29.md)

## Current limitations

- Repository responses in the backend are demo data; GitHub authentication and live repository access are not connected yet.
- The MCP server currently provides only a health check. The GitHub tools in the specification are planned capabilities.
- The frontend uses sample chat responses; it is not yet connected to the complete backend and MCP flow.
- AI orchestration and approval-gated GitHub write actions remain future work.
