from fastapi import FastAPI

from .routers import users

from . import database, models

app = FastAPI()

@app.on_event("startup")
def startup_event():
    models.Base.metadata.create_all(bind=database.engine)

@app.get("/health")
def health_check():
    return {"status": "ok"}

app.include_router(users.router)
