from typing import Tuple
import customtkinter as ctk


class App(ctk.CTk):
    def __init__(self, fg_color: str | Tuple[str, str] | None = None):
        super().__init__(fg_color)
        self.geometry("804x400")
        self.resizable(False, False)

        # Каркас
        self.prospectsPanel = ctk.CTkFrame(self, width=195, height=400, corner_radius=10, fg_color="#292929")
        self.prospectsPanel.place(x=0, y=0)

        self.tasksPanel = ctk.CTkFrame(self, width=604, height=400, corner_radius=10, fg_color="#1f1f1f")
        self.tasksPanel.place(x=200, y=0)

        # Категории 
        self.urgentTaskPanel = ctk.CTkScrollableFrame(
            self.tasksPanel, 
            width=174, 
            height=380, 
            corner_radius=10, 
            fg_color="#292929",
            label_text="Срочные"
        )
        self.urgentTaskPanel.place(x=0, y=0)

        self.unurgentTaskPanel = ctk.CTkScrollableFrame(
            self.tasksPanel, 
            width=174, 
            height=380, 
            corner_radius=10, 
            fg_color="#292929", 
            label_text="Несрочные"
        )
        self.unurgentTaskPanel.place(x=202, y=0)

        self.completedTaskPanel = ctk.CTkScrollableFrame(
            self.tasksPanel, 
            width=174, 
            height=380, 
            corner_radius=10, 
            fg_color="#292929", 
            label_text="Выполненные"
        )
        self.completedTaskPanel.place(x=404, y=0)


app = App("#1c1c1c")
app.mainloop()
