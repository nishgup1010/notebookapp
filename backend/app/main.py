from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import auth, notes
from .config import settings
from .db import get_client

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[str(o) for o in (settings.CORS_ORIGINS if isinstance(settings.CORS_ORIGINS, list) else [settings.CORS_ORIGINS])],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth")
app.include_router(notes.router, prefix="/notes")


@app.on_event("startup")
async def startup_event():
    # initialize DB client
    get_client()


@app.get("/")
async def root():
    return {"status": "ok"}
