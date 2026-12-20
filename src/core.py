from dataclasses import dataclass

@dataclass
class Task:
    taskType : str
    name: str
    status: str = "uncomplited"

class Core:
    tasks: list[Task] = []

    def addTask(self,task: Task):
        self.tasks.append(task)

    def delTask(self,task: Task):
        if task in self.tasks:
            self.tasks.remove(task)

    def restatusTask(self,task: Task, newStatus: str):
        for x,tsk in enumerate(self.tasks):
            if (tsk == task):
                self.tasks[x].status = newStatus
                return

        raise IndexError

    def moveTask(self,task: Task):
        if (task.status != "complited"):
            task.status = "complited"
        else:
            task.status = "uncomplited"