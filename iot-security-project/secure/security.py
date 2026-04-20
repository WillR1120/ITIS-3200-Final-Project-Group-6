import hmac
import hashlib

SECRET_KEY = b"iot-secret-key"

def sign_message(message: str) -> str:
    return hmac.new(SECRET_KEY, message.encode(), hashlib.sha256).hexdigest()

def verify_message(message: str, signature: str) -> bool:
    expected = sign_message(message)
    return hmac.compare_digest(expected, signature)