from dataclasses import dataclass
from typing import Literal, get_args

Role = Literal["user", "assistant", "system"]


@dataclass(frozen=True)
class Message:
    role: Role
    content: str

    def __post_init__(self):
        if self.role not in get_args(Role):
            raise ValueError(f"invalid role: {self.role!r}")
        if not self.content.strip():
            raise ValueError("content is empty")