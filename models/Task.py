from dataclasses import dataclass, field
from datetime import datetime
import uuid

# Using Dict is not best practice(Instead use classes)
# Task = Dict[str, any]


@dataclass
class Task:
    description: str
    title: str
    priority: int = 0
    status: bool = False
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        if not self.title or not self.title.strip():
            raise ValueError("Title is required.")

        if not self.description or not self.description.strip():
            raise ValueError("Description is required.")

    def to_dict(self) -> dict:
        """Convert the Task to a dictionary for JSON serialization."""
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority,
            "description": self.description,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }

    @staticmethod
    def from_dict(data: dict) -> "Task":
        """Create a Task instance from a dictionary."""
        created_at = datetime.fromisoformat(
            data["created_at"]) if "created_at" in data else datetime.utcnow()
        updated_at = datetime.fromisoformat(
            data["updated_at"]) if "updated_at" in data else datetime.utcnow()

        return Task(
            id=data["id"],
            title=data["title"],
            priority=data["priority"],
            description=data["description"],
            status=data.get("status", False),
            created_at=created_at,
            updated_at=updated_at,
        )
