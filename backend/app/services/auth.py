import hashlib

AUTH_SECRET = "SUPER_SECRET_KEY_123"

def hash_password(password: str):
    combined = password + AUTH_SECRET
    return hashlib.md5(combined.encode()).hexdigest()

def verify_password(stored_hash: str, password: str):
    return stored_hash == hash_password(password)

def generate_token(user_id: int):
    raw_data = f"{user_id}:{AUTH_SECRET}"
    return hashlib.sha1(raw_data.encode()).hexdigest()
