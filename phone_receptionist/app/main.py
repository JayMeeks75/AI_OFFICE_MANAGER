"""
AI Receptionist API
Production-ready FastAPI entrypoint
"""

import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv

from app.api.routes.health import router as health_router
from app.api.routes.calls import router as calls_router
from app.api.routes.tenants import router as tenants_router
from app.api.routes.subscriptions import router as subscriptions_router
from app.api.routes.usage import router as usage_router
from app.api.routes.twilio_voice_webhook import router as twilio_router

from app.core.logging import configure_logging
from app.core.config import settings


# --------------------------------------------------
# ENVIRONMENT
# --------------------------------------------------

# load .env properly
load_dotenv()

# ensure runtime folders exist
Path("audio").mkdir(exist_ok=True)
Path("storage").mkdir(exist_ok=True)

# configure logging
configure_logging()


# --------------------------------------------------
# APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="AI Receptionist API",
    description="AI powered phone receptionist platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # lock down later for SaaS
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# ROUTES
# --------------------------------------------------

# system routes
app.include_router(health_router, tags=["health"])

# core API
app.include_router(calls_router, prefix="/calls", tags=["calls"])
app.include_router(tenants_router, prefix="/tenants", tags=["tenants"])
app.include_router(subscriptions_router, prefix="/subscriptions", tags=["subscriptions"])
app.include_router(usage_router, prefix="/usage", tags=["usage"])

# telephony
app.include_router(twilio_router, prefix="/voice", tags=["twilio"])


# --------------------------------------------------
# STATIC
# --------------------------------------------------

app.mount("/audio", StaticFiles(directory="audio"), name="audio")


# --------------------------------------------------
# STARTUP EVENTS
# --------------------------------------------------

@app.on_event("startup")
async def startup_event():
    print("🚀 AI Receptionist starting...")
    print(f"ENV: {settings.APP_ENV}")
    print(f"HOST: {settings.HOST}")
    print(f"PORT: {settings.PORT}")


@app.on_event("shutdown")
async def shutdown_event():
    print("🛑 AI Receptionist shutting down")


# --------------------------------------------------
# ROOT
# --------------------------------------------------

@app.get("/")
def root():
    return {
        "service": "AI receptionist",
        "status": "running",
        "environment": settings.APP_ENV,
        "version": "1.0.0",
    }