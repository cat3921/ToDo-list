from src.core import Core
from src.interfase import App
from src.assets import TaskDrawDTO

class ToDoList():
    def __init__(self) -> None:
        self.app = App("#1D1D1D")
        self.core = Core()

        self.app.on_task_clicked = self.onTaskClick

    def onTaskClick(self,task_dto: TaskDrawDTO):
        self.app.taskList.remove(task_dto)
        newTaskDrawDTO = TaskDrawDTO(
            task_dto.name,
            task_dto.pos,
            task_dto.taskType,
            "complited" if task_dto.status != "complited" else "uncomplited"
        )
        self.app.taskList.append(newTaskDrawDTO)

        self.app.reload_task_list()

    def demo(self):
        tasktest = TaskDrawDTO("тестовый запуск:\nсделать тестовый запуск ",0,"urgent","uncomplited")
        tasktest2 = TaskDrawDTO("доделать дела ",0,"urgent","uncomplited")

        self.app.taskList.append(tasktest)
        self.app.taskList.append(tasktest2)

        self.app.reload_task_list()
        self.app.mainloop()


if __name__ == "__main__":
    tdl = ToDoList()
    tdl.demo()