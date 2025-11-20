from dataclasses import dataclass
from typing import List, Optional

@dataclass
class UserContestDTO:
    telegram_id: int
    username: str | None
    name: str | None
    phone: str | None
    extra: dict
    prize: str