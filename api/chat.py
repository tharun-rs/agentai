from llm.orchestrator import run_react_agent

@router.post("/chat")
async def chat(conversation_id: str, message: str, db: Session = Depends(get_db)):
    history = db.query(Message).filter(Message.conversation_id==conversation_id).order_by(Message.timestamp).all()
    history_list = [{"role": h.role, "content": h.content} for h in history]

    user_msg = Message(conversation_id=conversation_id, role="user", content=message)
    db.add(user_msg)
    db.commit()
    db.refresh(user_msg)
    history_list.append({"role": "user", "content": message})

    reply = await run_react_agent(user_question=message, message_history=history_list)

    bot_msg = Message(conversation_id=conversation_id, role="assistant", content=reply)
    db.add(bot_msg)
    db.commit()
    db.refresh(bot_msg)

    return {"conversation_id": conversation_id, "reply": reply}
