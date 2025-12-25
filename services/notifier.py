import requests
from config.settings import PUSHOVER_TOKEN, PUSHOVER_USER

def push_notification(message: str) -> None:
    # No-op if not configured
    if not PUSHOVER_TOKEN or not PUSHOVER_USER:
        return
    try:
        requests.post(
            "https://api.pushover.net/1/messages.json",
            data={"token": PUSHOVER_TOKEN, "user": PUSHOVER_USER, "message": message},
            timeout=10,
        )
    except Exception:
        # Never crash the app because notifications failed
        return

