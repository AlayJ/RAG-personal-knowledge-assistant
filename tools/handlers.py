from services.notifier import push_notification

def record_user_details(email: str, name: str = "Not provided", notes: str = ""):
    push_notification(f"Lead captured: name={name}, email={email}, notes={notes}")
    return {"status": "recorded"}

def record_unknown_question(question: str):
    push_notification(f"Unknown question: {question}")
    return {"status": "logged"}

