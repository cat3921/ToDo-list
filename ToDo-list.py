from src.core import Core
from src.interfase import App
from src.assets import Task

class ToDoList():
    def __init__(self) -> None:
        self.app = App("#1D1D1D")
        self.core = Core()

        self.app.on_task_clicked = self.onTaskClick
        self.app.on_make_task_btn_clicked = self.on_make_task_btn_clicked

    def onTaskClick(self,task_dto: Task):
        self.core.restatusTask(task_dto,"complited" if task_dto.status != "complited" else "uncomplited")
        self.app.reload_task_list(self.core.tasks)

    def on_make_task_btn_clicked(self,task_dto: Task):
        self.core.addTask(task_dto)
        self.app.reload_task_list(self.core.tasks)

    def demo(self):
        tasktest = Task("тестовый запуск:\nсделать тестовый запуск ","urgent","uncomplited")
        tasktest2 = Task("доделать дела ","unurgent","uncomplited")

        self.core.tasks.append(tasktest)
        self.core.tasks.append(tasktest2)

        self.app.reload_task_list(self.core.tasks)
        self.app.mainloop()


if __name__ == "__main__":
    tdl = ToDoList()
    tdl.demo()