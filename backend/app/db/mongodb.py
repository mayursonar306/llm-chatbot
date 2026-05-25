from motor.motor_asyncio import AsyncIOMotorClient

from app.config.settings import (
    MONGO_URI,
    DATABASE_NAME
)

client = AsyncIOMotorClient(MONGO_URI)

db = client[DATABASE_NAME]

messages_collection = db["messages"]

logs_collection = db["inference_logs"]

conversations_collection = db["conversations"]