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

def addComplTask(task: Task):
    tasks["completed"][task.taskType].append(task)

def delTask(task: Task, isCompleted: bool):
    status = "completed" if isCompleted else "uncomplited"
    target_list = tasks[status][task.taskType]
    
    if task in target_list:
        target_list.remove(task)

def moveTask(isUncompl,fromCompl,task: Task):
    if (isUncompl == fromCompl):
        if (isUncompl):
            addComplTask(task)
            delTask(task,False)

        else:
            addTask(task)
            delTask(task,True)

if __name__ == "__main__":
    task = Task("fastTime","сделать первый запуск")
    print(tasks)

    addTask(task)
    print(tasks)

    moveTask(True,True,task)
    print(tasks)
