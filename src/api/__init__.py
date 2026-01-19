"""API package initialization"""

from src.api.server import app
from src.api.client import VideoGenClient

__all__ = ["app", "VideoGenClient"]
