from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import analyze

app = FastAPI(title="Contract Clause Risk Analyzer", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze.router)

@app.get("/")
async def root():
    return {"message": "Contract Clause Risk Analyzer API", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
