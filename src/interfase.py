from typing import Any, Callable, Tuple
import customtkinter as ctk
from src.assets import TaskDrawDTO

class DrawTask(ctk.CTkFrame):
    def __init__(
        self,
        master: Any,
        task_dto: TaskDrawDTO,
        on_click: Callable[[TaskDrawDTO], None] | None = None,
        width: int = 160,
        height: int = 50,
        corner_radius: int = 8,
        fg_color: str | Tuple[str, str] | None = "#3a3a3a",
    ):
        super().__init__(
            master,
            width=width,
            height=height,
            corner_radius=corner_radius,
            fg_color=fg_color,
        )
        self.task_dto = task_dto
        self.on_click = on_click

        self.label = ctk.CTkLabel(self, text=task_dto.name, wraplength=145, justify="left")
        self.label.pack(padx=8, pady=8, anchor="w")

        for widget in (self, self.label):
            widget.bind("<Button-1>", self._handle_click)
            widget.configure(cursor="hand2")

    def _handle_click(self, event):
        if self.on_click:
            self.on_click(self.task_dto)

class AddTaskMenu(ctk.CTkFrame):
    def __init__(
            self,
            master: Any, 
            fg_color: str | Tuple[str, str] | None = None, 
    ):
        super().__init__(
            master=master, 
            width=400,
            height=300,
            corner_radius=20, 
            fg_color=fg_color, 
        )

        self.option_menu = ctk.CTkOptionMenu(
            self,
            values=["срочная", "несрочная", "сделанная"],
            command=self.on_task_type_clicked
        )
        self.option_menu.place(x=0,y=30)

        self.menuName = ctk.CTkLabel(self,text="Создание новой задачи")
        self.menuName.place(x=0,y=0)

        self.createBtn = ctk.CTkButton(self,height=30,text="создать новую задачу")
        self.createBtn.place(x=200,y=250)

        self.btnUndo = ctk.CTkButton(self,height=30,text="отмена",command=self.hide)
        self.btnUndo.place(x=50,y=250)

        self.returned_task_dto = TaskDrawDTO("пример имени",0,"unurgent","uncomplited")

    def on_task_type_clicked(self,item: str):
        if item == "сделанная":
            self.returned_task_dto.status = "complited"
        else:
            if item == "срочная":
                newType = "urgent"
            else:
                newType = "unurgent"

            self.returned_task_dto.taskType = newType

    def hide(self):
        self.place_forget()

    def show(self):
        self.place(x=250,y=50)


class App(ctk.CTk):
    def __init__(self, fg_color: str | Tuple[str, str] | None = None):
        super().__init__(fg_color)
        self.geometry("804x450")
        self.resizable(False, False)

        self.taskList: list[TaskDrawDTO] = []

        # Каркас
        self.prospectsPanel = ctk.CTkFrame(
            self, width=195, height=400, corner_radius=10, fg_color="#292929"
        )
        self.prospectsPanel.place(x=0, y=0)

        self.tasksPanel = ctk.CTkFrame(
            self, width=604, height=400, corner_radius=10, fg_color="#1f1f1f"
        )
        self.tasksPanel.place(x=200, y=0)

        self.toolMenuPanel = ctk.CTkFrame(self,800,46,10)
        self.toolMenuPanel.place(x=0,y=402)

        # Категории
        self.urgentTaskPanel = ctk.CTkScrollableFrame(
            self.tasksPanel,
            width=174,
            height=380,
            corner_radius=10,
            fg_color="#292929",
            label_text="Срочные",
        )
        self.urgentTaskPanel.place(x=0, y=0)

        self.unurgentTaskPanel = ctk.CTkScrollableFrame(
            self.tasksPanel,
            width=174,
            height=380,
            corner_radius=10,
            fg_color="#292929",
            label_text="Несрочные",
        )
        self.unurgentTaskPanel.place(x=202, y=0)

        self.completedTaskPanel = ctk.CTkScrollableFrame(
            self.tasksPanel,
            width=174,
            height=380,
            corner_radius=10,
            fg_color="#292929",
            label_text="Выполненные",
        )
        self.completedTaskPanel.place(x=404, y=0)

        # Другое
        self.btnAddTask = ctk.CTkButton(self.toolMenuPanel,60,40,20,text="Новая задача",command=self.on_new_task_btn_clicked)
        self.btnAddTask.place(x=670,y=3)

        self.addTaskMenu = AddTaskMenu(self)

    def place_task(self, task_dto: TaskDrawDTO):
        if task_dto.status == "uncomplited":
            if task_dto.taskType == "urgent":
                target_panel = self.urgentTaskPanel
            else:
                target_panel = self.unurgentTaskPanel
        else:
            target_panel = self.completedTaskPanel

        task_widget = DrawTask(
            target_panel, 
            task_dto=task_dto, 
            on_click=self.on_task_clicked
        )
        task_widget.pack(pady=4, padx=2, fill="x")

    def reload_task_list(self):
        panels = (
            self.urgentTaskPanel,
            self.unurgentTaskPanel,
            self.completedTaskPanel,
        )
        for panel in panels:
            for widget in panel.winfo_children():
                widget.destroy()

        for tsk in self.taskList:
            self.place_task(tsk)

    def on_task_clicked(self, task_dto: TaskDrawDTO):
        pass

    def on_new_task_btn_clicked(self):
        self.addTaskMenu.show()