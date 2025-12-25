record_user_details_tool = {
    "name": "record_user_details",
    "description": "Capture user contact details when they want to get in touch.",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {"type": "string", "description": "User email address"},
            "name": {"type": "string", "description": "User name if provided"},
            "notes": {"type": "string", "description": "Any helpful context"},
        },
        "required": ["email"],
        "additionalProperties": False,
    },
}

record_unknown_question_tool = {
    "name": "record_unknown_question",
    "description": "Log any question the assistant could not answer.",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {"type": "string", "description": "The unknown question"},
        },
        "required": ["question"],
        "additionalProperties": False,
    },
}

TOOLS = [
    {"type": "function", "function": record_user_details_tool},
    {"type": "function", "function": record_unknown_question_tool},
]

