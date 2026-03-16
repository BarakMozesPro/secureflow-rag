"""FastAPI app creation, logger configuration and main API routes."""

from secureflow_rag.di import global_injector
from secureflow_rag.launcher import create_app

app = create_app(global_injector)
