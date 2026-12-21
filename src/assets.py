from dataclasses import dataclass

@dataclass
class Task:
    name: str 
    taskType : str
    status: str = "uncomplited"