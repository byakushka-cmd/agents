from openai import OpenAI
from pydantic import BaseModel
from context import TWIN_SYSTEM_PROMPT, EVALUATOR_SYSTEM_PROMPT
from tools import tools, handle_tool_calls
from styles import CSS, JS, HEAD, EXAMPLES, HEADER_HTML, HERO_HTML
from dotenv import load_dotenv
import gradio as gr

load_dotenv(override=True)

MODEL_NAME = "gpt-5.4-mini"

# Guardrails
MAX_INPUT_CHARS = 2000      # longest visitor message accepted
MAX_HISTORY_MESSAGES = 20   # earlier turns sent to the model
MAX_TOOL_ROUNDS = 5         # tool-call rounds per reply
MAX_REPLY_TOKENS = 2000     # cap on each completion
EVALUATE_REPLIES = True     # check each reply with a second call, retry once if rejected

FALLBACK_REPLY = "Sorry, I couldn't put together a good answer to that. Could you rephrase, or ask me about my work and experience?"

openai = OpenAI()

system = [{"role": "system", "content": TWIN_SYSTEM_PROMPT}]


class Evaluation(BaseModel):
    is_acceptable: bool
    feedback: str


def clean_history(history):
    """Keep only role/content of the last few turns."""
    return [
        {"role": h["role"], "content": h["content"]}
        for h in history[-MAX_HISTORY_MESSAGES:]
        if h.get("role") in ("user", "assistant") and isinstance(h.get("content"), str)
    ]


def respond(messages):
    response = openai.chat.completions.create(
        model=MODEL_NAME, messages=messages, tools=tools, max_completion_tokens=MAX_REPLY_TOKENS
    )
    rounds = 0
    while response.choices[0].finish_reason == "tool_calls" and rounds < MAX_TOOL_ROUNDS:
        rounds += 1
        msg = response.choices[0].message
        messages.append(msg)
        messages.extend(handle_tool_calls(msg.tool_calls))
        response = openai.chat.completions.create(
            model=MODEL_NAME, messages=messages, tools=tools, max_completion_tokens=MAX_REPLY_TOKENS
        )
    return response.choices[0].message.content or ""


def evaluate(reply, message, history):
    transcript = "\n".join(f"{h['role']}: {h['content']}" for h in history)
    user_prompt = (
        f"Conversation so far:\n{transcript}\n\n"
        f"Latest message from the visitor:\n{message}\n\n"
        f"Reply from the digital twin:\n{reply}\n\n"
        "Is this reply acceptable? Give brief feedback."
    )
    result = openai.chat.completions.parse(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": EVALUATOR_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        response_format=Evaluation,
    )
    return result.choices[0].message.parsed


def chat(message, history):
    message = (message or "").strip()
    if not message:
        return "Ask me anything about my work and experience."
    if len(message) > MAX_INPUT_CHARS:
        return f"That message is a bit long for me. Please keep it under {MAX_INPUT_CHARS} characters."

    history = clean_history(history)
    reply = respond(system + history + [{"role": "user", "content": message}])
    if not EVALUATE_REPLIES:
        return reply or FALLBACK_REPLY

    try:
        evaluation = evaluate(reply, message, history)
    except Exception as e:
        print(f"Evaluator failed: {e}", flush=True)
        return reply or FALLBACK_REPLY
    if evaluation.is_acceptable and reply:
        return reply

    print(f"Reply rejected: {evaluation.feedback}", flush=True)
    retry_system = TWIN_SYSTEM_PROMPT + (
        "\n\n## Previous answer rejected\nYour last attempt at this reply was rejected by quality control.\n"
        f"Your attempted answer:\n{reply}\n\nReason for rejection:\n{evaluation.feedback}\n"
    )
    retry = respond([{"role": "system", "content": retry_system}] + history + [{"role": "user", "content": message}])
    return retry or FALLBACK_REPLY


if __name__ == "__main__":
    gr.ChatInterface(
        chat,
        examples=EXAMPLES,
        cache_examples=False,
        description=HEADER_HTML,
        chatbot=gr.Chatbot(show_label=False, placeholder=HERO_HTML),
    ).launch(css=CSS, js=JS, head=HEAD, theme=gr.themes.Base(), ssr_mode=False)
