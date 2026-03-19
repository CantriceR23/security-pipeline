# Bring in FastAPI framework to build our Rest API
from fastapi import FastAPI
from routers import ingest

app = FastAPI(title="Security Logs Api")

app.include_router(ingest.router)

    