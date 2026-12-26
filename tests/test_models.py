import pytest
from handoff.models import Message


def test_valid_message():
    message = Message(role="user", content="Hello")

    assert message.role == "user"
    assert message.content == "Hello"


def test_invalid_role():
    with pytest.raises(ValueError, match="invalid role"):
        Message(role="developer", content="Hello")


def test_empty_content():
    with pytest.raises(ValueError, match="content is empty"):
        Message(role="user", content="   ")