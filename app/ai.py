"""Everything that talks to Claude (Anthropic)."""
import anthropic

from .config import settings

# How many earlier exchanges of the same user are sent back as context
HISTORY = 6

client = anthropic.Anthropic(api_key=settings.anthropic_api_key, timeout=30.0)


def _ask(system: str, messages: list[dict], max_tokens: int) -> str:
    response = client.messages.create(
        model=settings.anthropic_model,
        max_tokens=max_tokens,
        thinking={"type": "disabled"},  # short chat answers: faster and cheaper
        system=system,
        messages=messages,
    )
    text = "".join(block.text for block in response.content if block.type == "text").strip()
    if response.stop_reason == "refusal" or not text:
        return "Sorry, I can't answer this question."
    return text


def answer(user_message: str, history: list[tuple[str, str]]) -> str:
    """Answer the user, knowing only their own previous exchanges."""
    messages = []
    for question, reply in history:
        messages += [{"role": "user", "content": question}, {"role": "assistant", "content": reply}]
    messages.append({"role": "user", "content": user_message})
    return _ask(
        "You are a friendly assistant. Answer in the language of the user, in a few short sentences of plain text.",
        messages, 600)


def summarize(previous_summary: str, user_message: str, reply: str) -> str:
    """Keep a short running summary of the conversation."""
    return _ask(
        "Summarize the conversation in at most three short sentences, in the language of the user. Give only the summary.",
        [{"role": "user", "content": f"Summary so far: {previous_summary or 'none'}\n\nUser: {user_message}\nAssistant: {reply}"}],
        250)
