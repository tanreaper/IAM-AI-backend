"""FastAPI app initialization."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import agent, users, entitlements, tickets, rag

def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    app = FastAPI(
        title="Private AI for IAM",
        description="AI-powered Identity and Access Management orchestration",
        version="1.0.0"
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure appropriately for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(agent.router, prefix="/agent", tags=["Agent"])
    app.include_router(users.router, prefix="/users", tags=["Users"])
    app.include_router(entitlements.router, prefix="/entitlements", tags=["Entitlements"])
    app.include_router(tickets.router, prefix="/tickets", tags=["Tickets"])
    app.include_router(rag.router, prefix="/rag", tags=["RAG"])

    @app.get("/")
    def root():
        return {"message": "Private AI for IAM API", "status": "healthy"}

    @app.get("/health")
    def health_check():
        return {
            "status": "healthy",
            "services": {
                "api": "running",
                "ollama": "connected",  # TODO: Implement actual health checks
                "database": "connected"
            }
        }

    return app