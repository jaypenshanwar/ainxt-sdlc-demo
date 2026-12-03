"""Domain model for the demo task tracker."""

from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from enum import Enum
from typing import Optional


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Task:
    id: int
    title: str
    priority: Priority = Priority.MEDIUM
    done: bool = False
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    due_date: Optional[date] = None
