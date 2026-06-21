# MCP Notes Server

A simple MCP (Model Context Protocol) server built with Python that lets authenticated users create and retrieve personal notes. Built as a learning project to understand MCP, OAuth authentication, and multi-user support.

## Stack

**Backend**
- [FastMCP](https://gofastmcp.com) (v3.4) — MCP server framework
- SQLAlchemy + SQLite — database
- Stytch — OAuth authentication via JWT verification

**Frontend**
- React + Vite
- @stytch/react — handles the OAuth login flow (IdentityProvider component)

**Dev Tools**
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) — for testing the server

## How It Works

- The MCP server runs over HTTP (Streamable HTTP transport) on `localhost:3000`
- Authentication uses Stytch Connected Apps with JWT verification (RS256)
- Each user's notes are scoped by the `sub` claim from their access token
- The frontend at `localhost:5173` handles the OAuth login flow when an MCP client connects

## MCP Tools

| Tool | Description |
|------|-------------|
| `get_my_notes` | Returns all notes for the authenticated user |
| `add_note` | Creates a new note with the given content |

## Running Locally

### Backend

```bash
cd backend
uv run main.py
```

Server starts at `http://127.0.0.1:3000/mcp`

### Frontend

```bash
cd frontend
npm run dev
```

Runs at `http://localhost:5173`

### Testing with MCP Inspector

```bash
npx @modelcontextprotocol/inspector
```

Connect using Streamable HTTP transport to `http://127.0.0.1:3000/mcp`.

## Environment Variables

Create a `.env` file in `backend/`:

```
STYTCH_PROJECT_ID=your-project-id
STYTCH_SECRET=your-secret
STYTCH_DOMAIN=https://your-domain.customers.stytch.dev
```

## Notes

- This is a learning project, not production-ready
- Stytch Connected Apps must be configured with Dynamic Client Registration enabled
- The Authorization URL in Stytch should point to your frontend (`http://localhost:5173`)
