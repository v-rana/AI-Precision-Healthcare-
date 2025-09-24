import os
import json

def get_user_info(user_id: str) -> dict:
    """Retrieve user info from user_info.json in the user's folder."""
    user_dir = os.path.join("data", "user", str(user_id))
    info_path = os.path.join(user_dir, "user_basic_info.txt")
    if os.path.exists(info_path):
        with open(info_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_user_info(user_id: str, info: dict):
    """Persist user info to user_info.json in the user's folder."""
    user_dir = os.path.join("data", "user", str(user_id))
    os.makedirs(user_dir, exist_ok=True)
    info_path = os.path.join(user_dir, "user_basic_info.txt")
    with open(info_path, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2)
