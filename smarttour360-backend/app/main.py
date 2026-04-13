"""
SmartTour360 Backend — FastAPI Entry Point
All six routers registered with versioned prefix.
"""
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

from app.routers import safety, booking, pricing, recommendations, explainability, health, sustainability, mesh

app = FastAPI(
    title="SmartTour360 Backend API",
    version="2.0.0",
    description=(
        "Ethical AI travel safety engine for decentralized travel intelligence. "
        "Aligned with TicketKaru Invention Disclosure (2026). "
        "Every safety decision is traceable, explainable, and tamper-proof in <500ms."
    ),
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ────────────────────────────────────────────────────────────────────
app.include_router(safety.router,           prefix="/api/v1/safety",          tags=["Safety"])
app.include_router(booking.router,          prefix="/api/v1/booking",         tags=["Booking"])
app.include_router(pricing.router,          prefix="/api/v1/pricing",         tags=["Pricing"])
app.include_router(recommendations.router,  prefix="/api/v1/recommendations", tags=["Recommendations"])
app.include_router(explainability.router,   prefix="/api/v1/explain",         tags=["Explainability"])
app.include_router(health.router,           prefix="/api/v1/health",          tags=["Health"])
app.include_router(sustainability.router,   prefix="/api/v1/sustainability",  tags=["Sustainability"])
app.include_router(mesh.router,             prefix="/ws/mesh",                tags=["Mesh"])


@app.get("/", tags=["Root"])
async def root():
    return {
        "service": "SmartTour360 Backend API",
        "version": "2.0.0",
        "docs": "/docs",
        "tester": "/tester",
        "health": "/api/v1/health",
    }


@app.get("/tester", include_in_schema=False)
async def serve_tester_ui():
    """Serves the SmartTour360 local frontend dashboard."""
    import os
    file_path = os.path.join(os.path.dirname(__file__), "..", "smarttour360_tester.html")
    if not os.path.exists(file_path):
        return {"error": "Dashboard HTML not found at the expected path."}
    return FileResponse(file_path)
