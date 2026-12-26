
from handoff.models import Message


def chunk_messages(
    messages: list[Message],
    max_chars: int = 12000
) -> list[list[Message]]:

    if max_chars <= 0:
        raise ValueError("max_chars must be greater than zero")

    if not messages:
        return []

    chunks = []
    current_chunk = []
    current_chars = 0

    for message in messages:
        message_chars = len(message.content)

        if current_chunk and current_chars + message_chars > max_chars:
            chunks.append(current_chunk)
            current_chunk = []
            current_chars = 0

        current_chunk.append(message)
        current_chars += message_chars

    if current_chunk:
        chunks.append(current_chunk)

    return chunks
