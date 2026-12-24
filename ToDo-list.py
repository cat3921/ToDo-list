from src.core import Core
from src.interfase import App
from src.assets import Task

class ToDoList():
    def __init__(self) -> None:
        self.app = App("#1D1D1D")
        self.core = Core()

        self.app.on_task_clicked = self._onTaskClick
        self.app.on_make_task_btn_clicked = self.on_make_task_btn_clicked
        self.app.update_after_categ_clk = self._on_category_clicked

        self.app.prospectsPanel.reload_task_list(list(self.core.tasks))


    def _onTaskClick(self,task_dto: Task):
        self.core.restatusTask(task_dto,self.get_now_category(),"complited" if task_dto.status != "complited" else "uncomplited")
        self.app.reload_task_list(self.core.tasks[self.get_now_category()])

    def _on_category_clicked(self,category: str):
        print(category, 1000)
        self.app.reload_task_list(self.core.tasks[category])
        self.app.prospectsPanel.reload_task_list(list(self.core.tasks))

    def on_make_task_btn_clicked(self,task_dto: Task):
        self.core.addTask(task_dto,self.get_now_category())
        self.app.reload_task_list(self.core.tasks[self.get_now_category()])
        
    def get_now_category(self) -> str:
        return self.app.now_category

    def demo(self):
        tasktest = Task("тестовый запуск:\nсделать тестовый запуск ","urgent","uncomplited")
        tasktest2 = Task("доделать дела ","unurgent","uncomplited")

        self.core.tasks[self.get_now_category()].append(tasktest)
        self.core.tasks[self.get_now_category()].append(tasktest2)

        self.app.reload_task_list(self.core.tasks[self.get_now_category()])
        self.app.mainloop()


if __name__ == "__main__":
    tdl = ToDoList()
    tdl.demo()