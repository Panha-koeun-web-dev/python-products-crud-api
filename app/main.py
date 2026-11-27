"""
Compatibility shim for `uvicorn app.main:app`.
Re-exports the application from `backend.main`.
"""
from backend.main import app

__all__ = ["app"]

