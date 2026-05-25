from groq import Groq

from app.config.settings import GROQ_API_KEY

from app.db.mongodb import (
    logs_collection,
    messages_collection
)

from datetime import datetime

import time

client = Groq(
    api_key=GROQ_API_KEY
)


async def generate_ai_response(
    session_id,
    message
):

    # GET LAST 4 MESSAGES

    previous_messages = await messages_collection.find(
        {"session_id": session_id}
    ).sort("timestamp", -1).limit(4).to_list(length=4)

    previous_messages.reverse()

    messages = []

    # SYSTEM MESSAGE

    messages.append({
        "role": "system",
        "content": "You are a helpful AI assistant."
    })

    # ADD HISTORY

    for msg in previous_messages:

        messages.append({
            "role": msg["role"],
            "content": str(msg["message"])
        })

    # CURRENT USER MESSAGE

    messages.append({
        "role": "user",
        "content": str(message)
    })

    start_time = time.time()

    status = "success"

    error = None

    ai_response = ""

    token_usage = 0

    try:

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages
        )

        ai_response = response.choices[0].message.content

        token_usage = response.usage.total_tokens

    except Exception as e:

        print("GROQ ERROR:", str(e))

        status = "error"

        error = str(e)

        ai_response = "Error generating response."

    latency_ms = round(
        (time.time() - start_time) * 1000,
        2
    )

    # STORE LOGS

    await logs_collection.insert_one({
        "session_id": session_id,
        "provider": "groq",
        "model": "llama-3.1-8b-instant",
        "latency_ms": latency_ms,
        "token_usage": token_usage,
        "status": status,
        "message": message,
        "response": ai_response,
        "error": error,
        "timestamp": datetime.utcnow()
    })

    return ai_response