from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.base import get_db
from model.message import Message
from llm.mock import generate_reply

router = APIRouter()

@router.post("/chat")
async def chat(conversation_id: str, message: str, db: Session = Depends(get_db)):
    # store user message
    user_msg = Message(conversation_id=conversation_id, role="user", content=message)
    db.add(user_msg)
    db.commit()

    # generate reply
    reply = await generate_reply(message)

    # store assistant message
    bot_msg = Message(conversation_id=conversation_id, role="assistant", content=reply)
    db.add(bot_msg)
    db.commit()

    return {"conversation_id": conversation_id, "reply": reply}
