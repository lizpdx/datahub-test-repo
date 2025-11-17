
from dataclasses import dataclass
from typing import Optional

@dataclass
class Order:
    id: int
    user_id: int
    total: float
    status: str
    created_at: str
