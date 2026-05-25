from fastapi import APIRouter

from datetime import datetime

from app.services.llm_service import (
    generate_ai_response
)

from app.db.mongodb import (
    messages_collection,
    conversations_collection
)

router = APIRouter()


@router.post("/")
async def chat(payload: dict):

    session_id = payload.get("session_id")

    message = payload.get("message")

    if not session_id or not message:

        return {
            "error": "session_id and message required"
        }

    # GET LAST 5 MESSAGES

    previous_messages = await messages_collection.find(
        {"session_id": session_id}
    ).sort("timestamp", -1).limit(5).to_list(length=5)

    previous_messages.reverse()

    history = []

    for msg in previous_messages:

        if isinstance(msg.get("message"), str):

            history.append({
            "role": msg["role"],
            "message": str(msg["message"])
        })

    # GENERATE AI RESPONSE

    ai_response = await generate_ai_response(
        session_id,
        message
    )

    timestamp = datetime.utcnow()

    # SAVE USER MESSAGE

    await messages_collection.insert_one({
        "session_id": session_id,
        "role": "user",
        "message": message,
        "timestamp": timestamp
    })

    # SAVE ASSISTANT MESSAGE

    await messages_collection.insert_one({
        "session_id": session_id,
        "role": "assistant",
        "message": ai_response,
        "timestamp": timestamp
    })

    # CREATE CONVERSATION

    existing_conversation = await conversations_collection.find_one({
        "session_id": session_id
    })

    if not existing_conversation:

        await conversations_collection.insert_one({
            "session_id": session_id,
            "created_at": timestamp
        })

    return {
        "response": ai_response
    }