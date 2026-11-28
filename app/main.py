from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.routers import works

settings = get_settings()

app = FastAPI(title="AO3 Order")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(works.router)


@app.get("/health", tags=["infra"])
def health():
    return {"status": "ok"}
