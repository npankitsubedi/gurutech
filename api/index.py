"""Vercel entrypoint for the public FastAPI gateway."""

from app.main import app

__all__ = ["app"]
