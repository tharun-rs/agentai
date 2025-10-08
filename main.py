from fastapi import FastAPI
from sqlalchemy import text
from db.base import engine, Base
from api import chat

app = FastAPI(title="AI Agent Backend")

# create DB tables on startup
@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"status": "ok"}

app.include_router(chat.router, prefix="/api")
