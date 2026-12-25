"""MongoDB helper for app4."""

import os
from datetime import UTC, datetime
from typing import Any

from dotenv import load_dotenv
from pymongo import DESCENDING, MongoClient
from pymongo.collection import Collection

# Load the project-root .env file for local Windows execution.
# Docker and GitHub Actions environment variables take precedence.
load_dotenv()

DEFAULT_MONGO_URI = "mongodb://127.0.0.1:27017"
DEFAULT_DB_NAME = "app4_db"
COLLECTION_NAME = "calculations"

_client: MongoClient[dict[str, Any]] | None = None


def get_client() -> MongoClient[dict[str, Any]]:
    global _client
    if _client is None:
        mongo_uri = os.getenv("MONGO_URI", DEFAULT_MONGO_URI)
        _client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    return _client


def get_collection() -> Collection[dict[str, Any]]:
    # App-specific setting is used locally and in Docker. The generic fallback
    # keeps the existing GitHub Actions workflows compatible.
    db_name = os.getenv("APP4_MONGO_DB_NAME") or os.getenv("MONGO_DB_NAME", DEFAULT_DB_NAME)
    return get_client()[db_name][COLLECTION_NAME]


def ping_db() -> None:
    get_client().admin.command("ping")


def save_calculation(record: dict[str, Any]) -> str:
    document = {
        **record,
        "created_at": datetime.now(UTC).isoformat(),
    }
    inserted = get_collection().insert_one(document)
    return str(inserted.inserted_id)


def get_history(limit: int = 50) -> list[dict[str, Any]]:
    cursor = get_collection().find().sort("_id", DESCENDING).limit(limit)
    history: list[dict[str, Any]] = []
    for doc in cursor:
        doc["id"] = str(doc.pop("_id"))
        history.append(doc)
    return history


def close_db() -> None:
    global _client
    if _client is not None:
        _client.close()
        _client = None
