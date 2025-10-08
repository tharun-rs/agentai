from fastapi import FastAPI
from sqlalchemy import text
from db.base import engine, Base
from api import chat

def lifespan(app: FastAPI):
    # create DB tables on startup
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="AI Agent Backend", lifespan=lifespan)

@app.get("/")
def root():
    return {"status": "ok"}

app.include_router(chat.router, prefix="/api")
