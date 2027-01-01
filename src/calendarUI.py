import calendar, math
from dataclasses import dataclass, field
from datetime import datetime, timedelta
import customtkinter as ctk


@dataclass
class Task:
    name: str
    taskType: str
    status: str = "uncompleted"
    createdTime: datetime = field(default_factory=datetime.now)
    endTime: datetime | None = None

    def __post_init__(self):
        if self.endTime is None:
            self.endTime = self.createdTime + timedelta(days=1)


class DateTimePicker(ctk.CTkFrame):
    MONTHS = ["", "Янв", "Фев", "Мар", "Апр", "Май", "Июн", "Июл", "Авг", "Сен", "Окт", "Ноя", "Дек"]
    DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

    def __init__(self, master, default_dt: datetime | None = None, **kwargs):
        super().__init__(master, **kwargs)
        now = default_dt or datetime.now()
        self.year, self.month, self.sel_date = now.year, now.month, now.date()
        self.hour, self.minute, self.mode = now.hour, now.minute, "hour"

        # Календарь
        left = ctk.CTkFrame(self, fg_color="transparent")
        left.pack(side="left", padx=10, pady=10)

        hdr = ctk.CTkFrame(left, fg_color="transparent")
        hdr.pack(fill="x", pady=(0, 5))
        ctk.CTkButton(hdr, text="<", width=28, command=lambda: self._shift(-1)).pack(side="left")
        self.m_lbl = ctk.CTkLabel(hdr, text="", font=("Arial", 14, "bold"))
        self.m_lbl.pack(side="left", expand=True)
        ctk.CTkButton(hdr, text=">", width=28, command=lambda: self._shift(1)).pack(side="right")

        grid = ctk.CTkFrame(left, fg_color="transparent")
        grid.pack()
        for c, d in enumerate(self.DAYS):
            ctk.CTkLabel(grid, text=d, width=32, text_color="#e06c75" if c >= 5 else "gray").grid(row=0, column=c)

        self.btns = [
            [ctk.CTkButton(grid, text="", width=32, height=30, fg_color="transparent") for _ in range(7)]
            for _ in range(6)
        ]
        for r, row in enumerate(self.btns, 1):
            for c, b in enumerate(row):
                b.grid(row=r, column=c, padx=1, pady=1)

        # Циферблат
        right = ctk.CTkFrame(self, fg_color="transparent")
        right.pack(side="left", padx=10, pady=10)

        top = ctk.CTkFrame(right, fg_color="transparent")
        top.pack(pady=(0, 6))
        self.h_btn = ctk.CTkButton(top, text="", width=52, height=36, font=("Arial", 20, "bold"), command=lambda: self._set_mode("hour"))
        self.h_btn.pack(side="left")
        ctk.CTkLabel(top, text=":", font=("Arial", 20, "bold")).pack(side="left", padx=4)
        self.m_btn = ctk.CTkButton(top, text="", width=52, height=36, font=("Arial", 20, "bold"), command=lambda: self._set_mode("minute"))
        self.m_btn.pack(side="left")

        bg = "#2b2b2b" if ctk.get_appearance_mode() == "Dark" else "#ebebeb"
        self.cv = ctk.CTkCanvas(right, width=200, height=200, bg=bg, highlightthickness=0)
        self.cv.pack()
        for ev in ("<Button-1>", "<B1-Motion>"):
            self.cv.bind(ev, self._on_drag)
        self.cv.bind("<ButtonRelease-1>", lambda _: self._set_mode("minute") if self.mode == "hour" else None)

        self._render_cal()
        self._render_clock()

    def _shift(self, delta: int):
        m = self.month + delta
        self.year += (m - 1) // 12
        self.month = (m - 1) % 12 + 1
        self._render_cal()

    def _render_cal(self):
        self.m_lbl.configure(text=f"{self.MONTHS[self.month]} {self.year}")
        mat = calendar.monthcalendar(self.year, self.month) + [[0] * 7] * 2
        for r in range(6):
            for c in range(7):
                d, b = mat[r][c], self.btns[r][c]
                sel = d and (self.sel_date.year, self.sel_date.month, self.sel_date.day) == (self.year, self.month, d)
                b.configure(
                    text=str(d) if d else "", state="normal" if d else "disabled",
                    fg_color="#1f6aa5" if sel else "transparent",
                    command=(lambda day=d: (setattr(self, "sel_date", datetime(self.year, self.month, day).date()), self._render_cal())) if d else None
                )

    def _set_mode(self, mode: str):
        self.mode = mode
        self._render_clock()

    def _render_clock(self):
        self.h_btn.configure(text=f"{self.hour:02d}", fg_color="#1f6aa5" if self.mode == "hour" else "#3a3a3a")
        self.m_btn.configure(text=f"{self.minute:02d}", fg_color="#1f6aa5" if self.mode == "minute" else "#3a3a3a")
        self.cv.delete("all")
        c, ro, ri = 100, 76, 48
        self.cv.create_oval(6, 6, 194, 194, fill="#383838", outline="")

        ang = math.radians(((self.hour % 12) * 30 if self.mode == "hour" else self.minute * 6) - 90)
        rad = (ro if self.hour < 12 else ri) if self.mode == "hour" else ro
        sx, sy = c + rad * math.cos(ang), c + rad * math.sin(ang)

        self.cv.create_line(c, c, sx, sy, fill="#1f6aa5", width=2)
        self.cv.create_oval(sx - 14, sy - 14, sx + 14, sy + 14, fill="#1f6aa5", outline="")

        nums = [(h, ro if h < 12 else ri) for h in range(24)] if self.mode == "hour" else [(m, ro) for m in range(0, 60, 5)]
        for val, r in nums:
            a = math.radians(((val % 12) * 30 if self.mode == "hour" else val * 6) - 90)
            self.cv.create_text(c + r * math.cos(a), c + r * math.sin(a), text=f"{val:02d}", fill="white", font=("Arial", 9, "bold"))

    def _on_drag(self, e):
        dx, dy = e.x - 100, e.y - 100
        deg = (math.degrees(math.atan2(dy, dx)) + 90) % 360
        if self.mode == "hour":
            sec = round(deg / 30) % 12
            self.hour = sec + 12 if math.hypot(dx, dy) < 62 else sec
        else:
            self.minute = round(deg / 6) % 60
        self._render_clock()

    def get_datetime(self) -> datetime:
        return datetime(self.sel_date.year, self.sel_date.month, self.sel_date.day, self.hour, self.minute)


class DateTimeDialog(ctk.CTkToplevel):
    def __init__(self, master, initial_dt: datetime | None = None, on_confirm=None):
        super().__init__(master)
        self.title("Выбор дедлайна")
        self.resizable(False, False)
        self.on_confirm = on_confirm

        self.picker = DateTimePicker(self, default_dt=initial_dt)
        self.picker.pack(padx=15, pady=(15, 10))

        btns = ctk.CTkFrame(self, fg_color="transparent")
        btns.pack(pady=(0, 15))
        ctk.CTkButton(btns, text="Отмена", width=110, fg_color="gray", command=self.destroy).pack(side="left", padx=6)
        ctk.CTkButton(btns, text="Применить", width=110, command=self._confirm).pack(side="left", padx=6)

        self.transient(master)
        self.grab_set()

    def _confirm(self):
        if self.on_confirm:
            self.on_confirm(self.picker.get_datetime())
        self.destroy()