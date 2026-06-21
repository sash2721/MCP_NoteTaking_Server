import os
from fastmcp import FastMCP, Context
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware import Middleware
from starlette.requests import Request as StarletteRequest
from starlette.responses import JSONResponse
from fastmcp.server.auth import JWTVerifier
from fastmcp.server.dependencies import get_access_token, AccessToken
from database import NoteRepository

load_dotenv() # loading the env variables

# setting up the auth
auth = JWTVerifier(
    jwks_uri=f"{os.getenv('STYTCH_DOMAIN')}/.well-known/jwks.json",
    issuer=os.getenv('STYTCH_DOMAIN'),
    algorithm="RS256",
    audience=os.getenv('STYTCH_PROJECT_ID')
)

# creating the mcp server
mcp = FastMCP(name="Custom App", auth=auth)

# mcp routes
@mcp.custom_route("/.well-known/oauth-protected-resource", methods=["GET", "OPTIONS"])
def oauth_metadata(request: StarletteRequest) -> JSONResponse:
    base_url: str = str(request.base_url).rstrip("/")

    return JSONResponse(
        {
            "resource": base_url,
            "authorization_servers": [os.getenv("STYTCH_DOMAIN")], # Authorization server
            "scopes_supported": [],
            "bearer_methods_supported": ["header", "body"], # look these 2 places for token
        }
    )

# mcp tools
@mcp.tool()
def get_my_notes() -> str:
    """Get all notes for a user"""
    access_token: AccessToken = get_access_token()
    user_id = access_token.claims["sub"]

    repo = NoteRepository()
    notes = repo.get_notes_by_user(user_id=user_id)

    if not notes:
        return "No notes found."

    result: str = f"Your Notes:\n"
    for note in notes:
        result += f"{note.id}: {note.content}\n"

    return result

@mcp.tool()
def add_note(content: str) -> str:
    """Add a note for a user"""
    access_token: AccessToken = get_access_token()
    user_id = access_token.claims["sub"]

    repo = NoteRepository()
    new_note = repo.create_note(user_id=user_id, content=content)

    if new_note:
        return f"Note added successfully with content: {new_note.content}"
    else:
        return "Failed to add note."


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=3000,
        middleware=[
            Middleware(
                CORSMiddleware,
                allow_origins=["*"],
                allow_credentials=True,
                allow_methods=["*"],
                allow_headers=["*"]
            )
        ]
    )