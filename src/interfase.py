from typing import Any, Callable, Tuple
import customtkinter as ctk
from src.assets import Task
from src.calendarUI import DateTimeDialog
import datetime as dt

class DrawTask(ctk.CTkFrame):
    def __init__(
        self,
        master: Any,
        task_dto: Task,
        on_click: Callable[[Task], None] | None = None,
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

class AddTaskMenu(ctk.CTkToplevel):
    def __init__(
            self,
            master: Any, 
            commandOnCreate: Any,
            fg_color: str | Tuple[str, str] | None = None, 
    ):
        super().__init__(master=master, fg_color=fg_color)

        self.title("Создание новой задачи")
        self.geometry("400x300")
        self.transient(master)
        self.after(10, self._make_modal)

        self.on_create = commandOnCreate
        self.returned_task_dto = Task("пример имени","urgent","uncomplited")

        self.createBtn = ctk.CTkButton(self,height=30,text="создать новую задачу",command=self._handle_create)
        self.btnUndo = ctk.CTkButton(self,height=30,text="отмена",command=self.destroy)
        self.nameLable = ctk.CTkLabel(self,text="в чем заключается задача:")
        self.nameEntery = ctk.CTkTextbox(self,200,60,10)
        self.timeLable = ctk.CTkLabel(self,text="время на выполнение задачи:")
        self.timeText = ctk.CTkLabel(self,text="крайний срок:")
        self.timeManager = ctk.CTkButton(self,height=30,text="выбрать время",command=self._on_btn_timeManager_clicked)

        
        self.createBtn.place(x=200,y=250)
        self.btnUndo.place(x=50,y=250)

        self.nameLable.place(x=0,y=0)
        self.nameEntery.place(x=170,y=0)
        
        self.timeLable.place(x=0,y=70)
        self.timeManager.place(x=190,y=70)
        
    def on_task_type_clicked(self,item: str):
        if item == "сделанная":
            self.returned_task_dto.status = "complited"
            self.returned_task_dto.taskType = "unurgent"
        else:
            if item == "срочная":
                newType = "urgent"
            else:
                newType = "unurgent"

            self.returned_task_dto.taskType = newType

    def on_btn_create_click(self):
        self.on_create(self.returned_task_dto) # type: ignore
        self.destroy()

    def _make_modal(self):
        self.focus_force()
        self.grab_set()

    def _handle_create(self):
        self.returned_task_dto.name = self.nameEntery.get("1.0", "end")
        self.on_create(self.returned_task_dto)
        self.destroy()

    def _on_btn_timeManager_clicked(self):
        DateTimeDialog(self,dt.datetime.now(dt.timezone.utc),self.on_new_time_get)

    def on_new_time_get(self,date:dt.datetime):
        if (date.day == dt.datetime.now(dt.timezone.utc).day):
            self.returned_task_dto.taskType = "urgent"
        elif (date.day > dt.datetime.now(dt.timezone.utc).day):
            self.returned_task_dto.taskType = "unurgent"
        else:
            self.returned_task_dto.taskType = "urgent"
            self.returned_task_dto.status = "complited"

class CategorialPanel(ctk.CTkFrame):
    def __init__(self,master):
        super().__init__(master,width=198, height=400, fg_color="#292929")
        self.scrollPanel = ctk.CTkScrollableFrame(self,176,390,fg_color="#292929")

        self.scrollPanel.place(x=2,y=5)

    def place_task_categ(self, text:str):
        categ_widget = ctk.CTkButton(
            master = self.scrollPanel,
            text = text,
            fg_color="#303030",
            command= lambda: self.if_category_clicked(text)
        )
        categ_widget.pack(pady=4, padx=2, fill="x")

    def reload_task_list(self, newTaskList: list[str]):
        for widget in self.scrollPanel.winfo_children():
            widget.destroy()

        for ctg in newTaskList:
            self.place_task_categ(ctg)

    def if_category_clicked(self,category: str):
        pass

class CollapsibleFrame(ctk.CTkFrame):
    def __init__(self, master, title="Раздел", **kwargs):
        super().__init__(master, **kwargs)
        self.is_open = False

        # Кнопка-заголовок
        self.header_btn = ctk.CTkButton(
            self, text=f"▶ {title}", anchor="w", command=self.toggle
        )
        self.header_btn.pack(fill="x")

        # Контейнер для содержимого (изначально скрыт)
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")

    def toggle(self):
        title_text = self.header_btn.cget("text")[2:]
        if self.is_open:
            self.content_frame.pack_forget()
            self.header_btn.configure(text=f"▶ {title_text}")
            self.is_open = False
        else:
            self.content_frame.pack(fill="x", padx=10, pady=5)
            self.header_btn.configure(text=f"▼ {title_text}")
            self.is_open = True

class EndTimePanel(CollapsibleFrame):
    def __init__(self, master: Any, day: int):
        if day == dt.datetime.now().day:
            title = "now"
        else:
            title = f"after {day - dt.datetime.now().day}"

        super().__init__(master, width=604, title=title)
        self.day = day

        # Родитель — self.content_frame, а размещение — через pack(side="left")
        self.urgentTaskPanel = ctk.CTkScrollableFrame(
            self.content_frame,
            width=170,
            height=350,
            corner_radius=10,
            fg_color="#292929",
            label_text="Срочные",
        )
        self.urgentTaskPanel.pack(side="left", padx=(0, 8), expand=True, fill="both")

        self.unurgentTaskPanel = ctk.CTkScrollableFrame(
            self.content_frame,
            width=170,
            height=350,
            corner_radius=10,
            fg_color="#292929",
            label_text="Несрочные",
        )
        self.unurgentTaskPanel.pack(side="left", padx=4, expand=True, fill="both")

        self.completedTaskPanel = ctk.CTkScrollableFrame(
            self.content_frame,
            width=170,
            height=350,
            corner_radius=10,
            fg_color="#292929",
            label_text="Выполненные",
        )
        self.completedTaskPanel.pack(side="left", padx=(8, 0), expand=True, fill="both")

    def place_task(self, task_dto: Task):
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

    def reload_task_list(self, newTaskList: list[Task]):
        for ctg in self.categories:
            ctg.destroy()
            
        self.categories = []

        for tsk in newTaskList:
            self.place_task(tsk)

    def on_task_clicked(self, task_dto: Task):
        pass

class App(ctk.CTk):
    def __init__(self, fg_color: str | Tuple[str, str] | None = None):
        super().__init__(fg_color)
        self.geometry("804x450")
        self.resizable(False, False)

        # Каркас
        self.prospectsPanel = CategorialPanel(self)
        self.prospectsPanel.place(x=0, y=0)
        self.prospectsPanel.if_category_clicked = self.on_category_clicked

        self.tasksPanel = ctk.CTkFrame(
            self, width=604, height=400, corner_radius=10, fg_color="#1f1f1f"
        )
        self.tasksPanel.place(x=200, y=0)

        self.toolMenuPanel = ctk.CTkFrame(self,800,46,10)
        self.toolMenuPanel.place(x=0,y=402)

        self.categories: list[EndTimePanel] = []

        # Другое
        self.btnAddTask = ctk.CTkButton(self.toolMenuPanel,60,40,20,text="Новая задача",command=self.on_new_task_btn_clicked)
        self.btnAddTask.place(x=670,y=3)

        self.addTaskMenu = ctk.CTkBaseClass(self)

        self.now_category: str = "test"

    def _get_pos_categ_for_task(self, task: Task):
        print(task)
        for x,ctg in enumerate(self.categories):
            print(ctg)
            if ctg.day == task.endTime.day:
                return x
        return -1

    def place_task(self, task: Task):
        if (self._get_pos_categ_for_task(task) == -1):
            new_categ = EndTimePanel(self.tasksPanel,task.endTime.day)
            new_categ.on_task_clicked = self.on_task_clicked
            new_categ.pack(fill="x", pady=5, padx=5)
            self.categories.append(new_categ)

        self.categories[self._get_pos_categ_for_task(task)-1].place_task(task)

    def reload_task_list(self, newTaskList: list[Task]):
        self.categories = []

        for ctg in self.categories:
            panels = (
                ctg.urgentTaskPanel,
                ctg.unurgentTaskPanel,
                ctg.completedTaskPanel
            )
            for panel in panels:
                for widget in panel.winfo_children():
                    widget.destroy()

        for tsk in newTaskList:
            self.place_task(tsk)

    def on_task_clicked(self, task_dto: Task):
        pass

    def on_make_task_btn_clicked(self, task_dto: Task):
        pass

    def update_after_categ_clk(self,category: str):
        pass

    def on_open_calendar_clocked(self):
        pass

    def on_category_clicked(self,category: str):
        self.now_category = category
        self.update_after_categ_clk(category)

    def on_new_task_btn_clicked(self):
        self.addTaskMenu = AddTaskMenu(self,self.on_make_task_btn_clicked) # type: ignore
