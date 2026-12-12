import json
import os
import tempfile

NAME = "codex"


def message_text(content):
    if not isinstance(content, list):
        return ""
    return "\n".join(
        item["text"]
        for item in content
        if isinstance(item, dict)
        and item.get("type") in {"input_text", "output_text", "text"}
        and isinstance(item.get("text"), str)
    ).strip()


def conversation_from_transcript(path, note_pass=False):
    messages = []
    event_messages = []
    with path.open(encoding="utf-8", errors="replace") as transcript:
        for line in transcript:
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            record_type = record.get("type")
            payload = record.get("payload")
            if not isinstance(payload, dict):
                continue
            if note_pass and (record_type == "compacted" or (
                record_type == "response_item" and payload.get("type") == "compaction"
            )):
                messages.clear()
                event_messages.clear()
                continue
            if record_type == "response_item" and payload.get("type") == "message":
                role = payload.get("role")
                if role in {"user", "assistant"}:
                    content = message_text(payload.get("content"))
                    if content:
                        messages.append({"role": role, "text": content})
            elif note_pass and record_type == "response_item" and payload.get("type") == "agent_message":
                content = message_text(payload.get("content"))
                if content:
                    messages.append({"role": "assistant", "author": payload.get("author", "agent"), "text": content})
            elif record_type == "event_msg":
                role = {"user_message": "user", "agent_message": "assistant"}.get(payload.get("type"))
                content = payload.get("message")
                if role and isinstance(content, str) and content.strip():
                    event_messages.append({"role": role, "text": content.strip()})
    return messages or event_messages


def generate(prompt, schema):
    from openai_codex import Codex, CodexConfig, Sandbox

    with tempfile.TemporaryDirectory() as scratch, Codex(
        CodexConfig(config_overrides=("features.hooks=false", "features.shell_tool=false"))
    ) as codex:
        model = os.environ.get("NOTES_CODEX_MODEL")
        if not model:
            models = codex.models().data
            model = next((item.model for item in models if item.is_default), models[0].model)
        thread = codex.thread_start(cwd=scratch, ephemeral=True, sandbox=Sandbox.read_only, model=model)
        return json.loads(thread.run(prompt, output_schema=schema).final_response)
