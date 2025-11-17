from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    id: int
    email: str
    username: str
    created_at: str
    is_active: bool = True
