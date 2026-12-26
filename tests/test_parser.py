
import pytest
from handoff.parser import parse_chat
from handoff.models import Message


def test_two_turn_chat():
    text = """User: Hello
Assistant: Hi there!"""

    result = parse_chat(text)

    assert result == [
        Message(role="user", content="Hello"),
        Message(role="assistant", content="Hi there!")
    ]


def test_multiline_message_with_indented_code():
    text = """User: How do I reverse a list?
    nums = [1, 2, 3]
    reversed_nums = nums[::-1]
Assistant: Use slicing."""

    result = parse_chat(text)

    assert result[0].content == (
        "How do I reverse a list?\n"
        "    nums = [1, 2, 3]\n"
        "    reversed_nums = nums[::-1]"
    )


def test_user_marker_inside_code_block():
    text = """User: Show an example:
```python
User: This is not a new message
print("Hello")
```
Assistant: Here is the example."""

    result = parse_chat(text)

    assert len(result) == 2
    assert "User: This is not a new message" in result[0].content
    assert result[1].role == "assistant"


def test_text_before_first_marker():
    text = """Some random text
User: Hello"""

    with pytest.raises(ValueError):
        parse_chat(text)


def test_empty_input():
    with pytest.raises(ValueError):
        parse_chat("")


def test_code_fence_on_marker_line():
    text = """User: ```python
x = 1
```
Assistant: Done."""

    result = parse_chat(text)

    assert [m.role for m in result] == ["user", "assistant"]
