from datetime import datetime
from dataclasses import dataclass, field, asdict


@dataclass
# Python automatically generates for you:
#
# __init__() → constructor with all attributes
#
# __repr__() → human-readable string representation
#
# __eq__() → equality comparison by field values
#
# __hash__() → if all fields are immutable
#
# __iter__() and others if configured
#
# You don’t have to define them manually.
class Task:
    id: int | None
    title: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    done: bool = False

    def to_dict(self):
        """Convert to JSON-serializable dict"""
        data = asdict(self)
        # ensure datetime -> string
        if isinstance(self.created_at, datetime):
            data["created_at"] = self.created_at.isoformat()
        else:
            data["created_at"] = str(self.created_at)  # fallback
        return data