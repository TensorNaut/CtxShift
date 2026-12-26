
from handoff.models import Message

MARKERS = {"User:": "user", "Assistant:": "assistant"}


def _flush(messages, role, lines):
    if role is None:
        return

    content = "\n".join(lines).strip("\n")
    messages.append(Message(role=role, content=content))


def parse_chat(text: str) -> list[Message]:
    messages = []

    current_role = None
    current_lines = []
    inside_code_block = False

    for line in text.splitlines():

        marker_found = None

        if not inside_code_block:
            for marker, role in MARKERS.items():
                if line.startswith(marker):
                    marker_found = (marker, role)
                    break

        if marker_found:
            _flush(messages, current_role, current_lines)

            marker, current_role = marker_found

            content = line[len(marker):]
            if content.startswith(" "):
                content = content[1:]

            current_lines = [content]

        else:
            if current_role is None and line.strip():
                raise ValueError("text before first message marker")

            if current_role is not None:
                current_lines.append(line)

        # Check the stored content, not the original line.
        if current_lines and current_lines[-1].lstrip().startswith("```"):
            inside_code_block = not inside_code_block

    _flush(messages, current_role, current_lines)

    if not messages:
        raise ValueError("no messages found")

    return messages
