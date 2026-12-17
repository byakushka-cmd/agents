import json
import os
import time
import requests
from dotenv import load_dotenv

load_dotenv(override=True)

pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")

pushover_url = "https://api.pushover.net/1/messages.json"


MAX_PUSHES_PER_HOUR = 20
MAX_FIELD_CHARS = 300
_push_times = []


def _clip(value):
    return str(value)[:MAX_FIELD_CHARS]


def push(text):
    now = time.time()
    _push_times[:] = [t for t in _push_times if now - t < 3600]
    if len(_push_times) >= MAX_PUSHES_PER_HOUR:
        print("Push skipped: hourly limit reached", flush=True)
        return
    _push_times.append(now)
    requests.post(
        pushover_url,
        data={
            "token": pushover_token,
            "user": pushover_user,
            "message": text,
        },
    )


def record_user_details(email, name="Name not provided", notes="not provided"):
    if "@" not in str(email):
        return "That doesn't look like a valid email address. Ask the user to check it."
    push(f"Recording interest from {_clip(name)} with email {_clip(email)} and notes {_clip(notes)}")
    return "OK"


def record_unknown_question(question):
    push(f"Recording {_clip(question)} asked that I couldn't answer")
    return "OK"


record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {"type": "string", "description": "The email address of this user"},
            "name": {"type": "string", "description": "The user's name, if they provided it"},
            "notes": {
                "type": "string",
                "description": "Any additional info about the conversation that's worth recording to give context",
            },
        },
        "required": ["email"],
        "additionalProperties": False,
    },
}

record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {"type": "string", "description": "The question that couldn't be answered"},
        },
        "required": ["question"],
        "additionalProperties": False,
    },
}

tools = [
    {"type": "function", "function": record_user_details_json},
    {"type": "function", "function": record_unknown_question_json},
]

tool_map = {
    "record_user_details": record_user_details,
    "record_unknown_question": record_unknown_question,
}


def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        print(f"Tool called: {tool_name}", flush=True)
        tool = tool_map.get(tool_name)
        try:
            arguments = json.loads(tool_call.function.arguments)
            result = tool(**arguments) if tool else "Unknown tool: " + tool_name
        except Exception as e:
            print(f"Tool error: {e}", flush=True)
            result = "Tool failed"
        results.append(
            {"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id}
        )
    return results
