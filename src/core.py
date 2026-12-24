from dataclasses import dataclass
from src.assets import Task

class Core:
    tasks: dict[str, list[Task]] = {"test" : [],"test2" : [Task("testtesttest","unurgent","uncomplited")]}

    def addTask(self,task: Task,category: str):
        self.tasks[category].append(task)

    def delTask(self,task: Task,category: str):
        if task in self.tasks:
            self.tasks[category].remove(task)

    def add_category(self,newCaneg: str):
        self.tasks[newCaneg] = []

    def del_category(self,categ: str):
        self.tasks.pop(categ)

    def restatusTask(self,task: Task,category: str, newStatus: str):
        for x,tsk in enumerate(self.tasks[category]):
            if (tsk == task):
                self.tasks[category][x].status = newStatus
                return

        raise IndexError