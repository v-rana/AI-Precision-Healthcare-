import os

def create_user_folder(user_id: str) -> str:
    """Create a user-specific folder under 'data/user/{user_id}' and return its path."""
    user_dir = os.path.join("data", "user", str(user_id))
    os.makedirs(user_dir, exist_ok=True)
    return user_dir
