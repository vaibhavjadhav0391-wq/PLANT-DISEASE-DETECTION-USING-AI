"""Root ASGI entrypoint exporting FastAPI `app` for PaaS auto-discovery."""

from backend.main import app

__all__ = ["app"]
