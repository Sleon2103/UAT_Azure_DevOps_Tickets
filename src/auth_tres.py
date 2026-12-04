import hmac
from hashlib import md5


def sign_session(key: bytes, user) -> str:
    return hmac.new(key, msg=user.session_token, digestmod=md5).hexdigest()
