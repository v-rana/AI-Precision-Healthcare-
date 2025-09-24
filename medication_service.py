import os
import json

def get_user_medications(user_id: str) -> list:
    """Retrieve user's medications from medications.json in the user's folder."""
    user_dir = os.path.join("data", "user", str(user_id))
    meds_path = os.path.join(user_dir, "medications.txt")
    if os.path.exists(meds_path):
        with open(meds_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_user_medications(user_id: str, medications: list):
    """Persist user's medications to medications.json in the user's folder."""
    user_dir = os.path.join("data", "user", str(user_id))
    os.makedirs(user_dir, exist_ok=True)
    meds_path = os.path.join(user_dir, "medications.txt")
    with open(meds_path, "w", encoding="utf-8") as f:
        json.dump(medications, f, indent=2)
