import os
import uuid
from pathlib import Path

TOKEN_FOLDER = Path(os.getenv("LOCALAPPDATA")) / "DentalClinic"
TOKEN_FILE = TOKEN_FOLDER / "session_token.txt"


def create_token():
    TOKEN_FOLDER.mkdir(parents=True, exist_ok=True)
    token = str(uuid.uuid4())
    TOKEN_FILE.write_text(token)
    return token


def token_exists():
    return TOKEN_FILE.exists()


def delete_token():
    if TOKEN_FILE.exists():
        TOKEN_FILE.unlink()
