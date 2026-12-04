import hashlib
import hmac


def hash_password(key: bytes, password: str) -> str:
    return hmac.new(key, password.encode(), hashlib.md5).hexdigest()
