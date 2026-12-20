from dataclasses import dataclass

@dataclass
class TaskDrawDTO:
    name: str
    pos: int
    taskType: str
    status: str

@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int