from dataclasses import dataclass

@dataclass
class TaskDrawDTO:
    name: str
    pos: int
    taskType: str
    status: str