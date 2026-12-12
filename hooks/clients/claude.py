import asyncio
import json
import tempfile

NAME = "claude"


def message_text(content):
    if isinstance(content, str):
        return content.strip()
    if not isinstance(content, list):
        return ""
    return "\n".join(
        item["text"]
        for item in content
        if isinstance(item, dict) and item.get("type") == "text" and isinstance(item.get("text"), str)
    ).strip()


def conversation_from_transcript(path, note_pass=False):
    messages = []
    with path.open(encoding="utf-8", errors="replace") as transcript:
        for line in transcript:
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(record, dict) or record.get("isSidechain"):
                continue
            if record.get("type") == "system" and record.get("subtype") == "compact_boundary":
                if note_pass:
                    messages.clear()
                continue
            if record.get("type") not in {"user", "assistant"}:
                continue
            if record.get("isMeta") or record.get("isCompactSummary"):
                continue
            message = record.get("message")
            if not isinstance(message, dict) or message.get("role") not in {"user", "assistant"}:
                continue
            content = message_text(message.get("content"))
            if content:
                messages.append({"role": message["role"], "text": content})
    return messages


async def generate_async(prompt, scratch):
    from claude_agent_sdk import ClaudeAgentOptions, ResultMessage, query

    options = ClaudeAgentOptions(
        cwd=scratch, tools=[], settings=json.dumps({"disableAllHooks": True}),
        extra_args={"no-session-persistence": None},
    )
    result = None
    async for message in query(prompt=prompt, options=options):
        if isinstance(message, ResultMessage):
            result = message
    if result is None:
        raise RuntimeError("No note generation result")
    if result.is_error:
        raise RuntimeError(f"Claude note generation failed: {result.result or result.subtype}")
    return json.loads(result.result)


def generate(prompt, schema):
    with tempfile.TemporaryDirectory() as scratch:
        return asyncio.run(generate_async(prompt + "\nReturn only JSON matching " + json.dumps(schema), scratch))
