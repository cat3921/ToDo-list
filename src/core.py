from dataclasses import dataclass

@dataclass
class Task:
    taskType : str
    content: str

    def __str__(self) -> str:
        return f"taskType: {self.taskType}, content: {self.content}"

tasks = {
    "uncomplited": {
        "fastTime" : [],
        "slowTime" : []
    },

    "completed" : {
        "fastTime" : [],
        "slowTime" : []
    }
}

def addTask(task: Task):
    tasks["uncomplited"][task.taskType].append(task)


if __name__ == "__main__":
    print(tasks)
    addTask(Task("fastTime","сделать первый запуск"))
    print(tasks)