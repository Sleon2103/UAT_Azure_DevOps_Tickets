import hmac


def sign_api_key(key: bytes, api_key: bytes) -> bytes:
    return hmac.digest(key, api_key, "sha1")
