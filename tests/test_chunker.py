import pytest
from handoff.models import Message
from handoff.chunker import chunk_messages


def test_everything_fits_in_one_chunk():
    messages = [
        Message("user", "Hello"),
        Message("assistant", "Hi"),
        Message("user", "How are you?")
    ]

    result = chunk_messages(messages, max_chars=100)

    assert len(result) == 1
    assert result[0] == messages


def test_splits_when_over_limit():
    messages = [
        Message("user", "12345"),
        Message("assistant", "67890"),
        Message("user", "abcde")
    ]

    result = chunk_messages(messages, max_chars=10)

    assert len(result) == 2
    assert result[0] == messages[:2]
    assert result[1] == messages[2:]


def test_exact_limit_stays_together():
    messages = [
        Message("user", "12345"),
        Message("assistant", "67890")
    ]

    result = chunk_messages(messages, max_chars=10)

    assert len(result) == 1
    assert result[0] == messages


def test_oversized_message_in_middle():
    messages = [
        Message("user", "123"),
        Message("assistant", "X" * 20),
        Message("user", "456")
    ]

    result = chunk_messages(messages, max_chars=10)

    assert len(result) == 3
    assert result[0] == [messages[0]]
    assert result[1] == [messages[1]]
    assert result[2] == [messages[2]]


def test_order_preserved_and_nothing_lost():
    messages = [
        Message("user", "A"),
        Message("assistant", "B"),
        Message("user", "C"),
        Message("assistant", "D"),
        Message("user", "E")
    ]

    result = chunk_messages(messages, max_chars=2)

    flattened = [message for chunk in result for message in chunk]

    assert flattened == messages


def test_empty_input():
    assert chunk_messages([], max_chars=100) == []


def test_invalid_limit():
    with pytest.raises(ValueError):
        chunk_messages([], max_chars=0)

    with pytest.raises(ValueError):
        chunk_messages([], max_chars=-1)


def test_oversized_first_message():
    messages = [
        Message("user", "X" * 20),
        Message("assistant", "Hello")
    ]

    result = chunk_messages(messages, max_chars=10)

    assert len(result) == 2
    assert result[0] == [messages[0]]
    assert result[1] == [messages[1]]
