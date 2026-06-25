from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.routes.performance_metrics import performance_metrics_router

app = FastAPI(title="UTMB API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://endura-app.onrender.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(performance_metrics_router)

# uvicorn app.main:app --reload