from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

@dataclass
class Task:
    name: str
    taskType: str
    status: str = "uncompleted"
    createdTime: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    endTime: datetime | None = None

    def __post_init__(self,endTime:datetime | None = None):
        if self.endTime is None:
            self.endTime = self.createdTime + timedelta(days=1)