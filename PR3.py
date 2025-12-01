import tkinter as tk
from tkinter import ttk, messagebox
import time

class MachineControlPanel:
    def __init__(self, root):
        self.root = root
        self.root.title("Панель управления машиностроительной установкой")
        self.root.geometry("800x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

        # Состояние станка
        self.is_online = False
        self.current_state = "Offline"

        # Основной фрейм
        main_frame = tk.Frame(root, bg="#f0f0f0")
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        # Информационное табло (в правом верхнем углу)
        self.create_info_panel(main_frame)

        # Центральная панель: заголовок, изображение, статус
        self.create_center_panel(main_frame)

        # Панель кнопок внизу
        self.create_button_panel(main_frame)

        # Таймер для обновления статуса (если нужно)
        self.update_status()

    def create_info_panel(self, parent):
        info_frame = tk.Frame(parent, bg="#e0e0e0", relief="raised", bd=2)
        info_frame.place(relx=0.9, rely=0.05, anchor='ne', width=200, height=150)

        title_label = tk.Label(info_frame, text="Информация", font=("Arial", 10, "bold"), bg="#e0e0e0")
        title_label.pack(pady=(5, 0))

        info_text = (
            "Это панель управления машиностроительной установкой.\n\n"
            "• Start — включить станок\n"
            "• Run — запустить процесс\n"
            "• Pause — приостановить\n"
            "• Stop — остановить аварийно\n\n"
            "Статус отображается в центре."
        )

        info_label = tk.Label(info_frame, text=info_text, font=("Arial", 8), bg="#e0e0e0", justify="left", wraplength=180)
        info_label.pack(padx=5, pady=5)

        # Кнопка вопроса (как на картинке)
        help_btn = tk.Button(info_frame, text="?", font=("Arial", 12, "bold"), bg="#d0d0d0", relief="flat", width=2)
        help_btn.pack(side="bottom", pady=5)
        help_btn.bind("<Button-1>", lambda e: messagebox.showinfo("Помощь", info_text))

    def create_center_panel(self, parent):
        center_frame = tk.Frame(parent, bg="#ffffff", relief="groove", bd=2)
        center_frame.pack(pady=20)

        # Заголовок
        title_label = tk.Label(center_frame, text="Instrument Status", font=("Arial", 14, "bold"), bg="#ffffff")
        title_label.pack(pady=(10, 5))

        # Изображение станка (простой рисунок, можно заменить на реальное изображение)
        machine_canvas = tk.Canvas(center_frame, width=300, height=200, bg="#ffffff", highlightthickness=0)
        machine_canvas.pack(pady=5)

        # Рисуем станок (как на скрине)
        # Основание
        machine_canvas.create_rectangle(100, 50, 250, 150, fill="#f5f5f5", outline="black", width=2)
        # Дверца
        machine_canvas.create_rectangle(120, 70, 230, 130, fill="#e0e0e0", outline="black")
        # Экран
        machine_canvas.create_rectangle(160, 80, 200, 120, fill="lightblue", outline="black")
        # Кнопка/индикатор
        machine_canvas.create_oval(200, 110, 220, 130, fill="orange", outline="black")

        # Статус Offline/Online
        status_container = tk.Frame(center_frame, bg="#ffffff")
        status_container.pack(pady=10)

        # Красный кружок
        self.status_dot = tk.Canvas(status_container, width=30, height=30, bg="#ffffff", highlightthickness=0)
        self.status_dot.grid(row=0, column=0, padx=5)

        # Текст статуса
        self.status_label = tk.Label(status_container, text=self.current_state, font=("Arial", 16, "bold"),
                                     fg="red" if not self.is_online else "green", bg="#ffffff")
        self.status_label.grid(row=0, column=1, padx=5)

        self.update_status_dot()

    def update_status_dot(self):
        self.status_dot.delete("all")
        color = "red" if not self.is_online else "green"
        self.status_dot.create_oval(5, 5, 25, 25, fill=color, outline=color)

    def update_status(self):
        # Можно добавить логику обновления статуса по таймеру
        self.root.after(5000, self.update_status)  # каждые 5 сек

    def create_button_panel(self, parent):
        button_frame = tk.Frame(parent, bg="#f0f0f0")
        button_frame.pack(pady=20)

        # Кнопки: Start, Run, Pause, Stop
        buttons_data = [
            ("Start", "⏻", self.start_machine),
            ("Run", "▶", self.run_machine),
            ("Pause", "⏸", self.pause_machine),
            ("Stop", "■", self.stop_machine)
        ]

        for i, (text, icon, command) in enumerate(buttons_data):
            btn = self.create_rounded_button(button_frame, text, icon, command)
            btn.grid(row=0, column=i, padx=10, pady=10)

    def create_rounded_button(self, parent, text, icon, command):
        # Создаем кнопку с закругленными краями (визуально)
        btn_frame = tk.Frame(parent, bg="#f0f0f0", width=100, height=80)
        btn_frame.grid_propagate(False)

        # Кнопка
        btn = tk.Button(btn_frame, text=f"{icon}\n{text}", font=("Arial", 10, "bold"),
                        bg="#dddddd", activebackground="#bbbbbb",
                        relief="raised", bd=3,
                        command=lambda: self.on_button_click(btn, command),
                        justify="center", wraplength=80)
        btn.place(relx=0.5, rely=0.5, anchor='center')

        # Эффекты при наведении
        btn.bind("<Enter>", lambda e: btn.config(bg="#cccccc"))
        btn.bind("<Leave>", lambda e: btn.config(bg="#dddddd"))

        return btn_frame

    def on_button_click(self, button, command):
        # Эффект нажатия: кнопка "вдавливается"
        original_bg = button.cget("bg")
        original_relief = button.cget("relief")
        button.config(bg="#aaaaaa", relief="sunken")
        self.root.after(150, lambda: button.config(bg=original_bg, relief=original_relief))
        command()

    def start_machine(self):
        if self.is_online:
            messagebox.showinfo("Станок", "Установка уже включена.")
            return
        self.is_online = True
        self.current_state = "Online"
        self.status_label.config(text=self.current_state, fg="green")
        self.update_status_dot()
        messagebox.showinfo("Станок", "Установка включена. Готов к работе.")

    def run_machine(self):
        if not self.is_online:
            messagebox.showwarning("Ошибка", "Сначала включите станок (Start).")
            return
        self.current_state = "Running"
        self.status_label.config(text=self.current_state, fg="blue")
        self.update_status_dot()
        messagebox.showinfo("Станок", "Процесс запущен.")

    def pause_machine(self):
        if self.current_state == "Offline":
            messagebox.showwarning("Ошибка", "Станок не включен.")
            return
        self.current_state = "Paused"
        self.status_label.config(text=self.current_state, fg="orange")
        self.update_status_dot()
        messagebox.showinfo("Станок", "Процесс приостановлен.")

    def stop_machine(self):
        if self.current_state == "Offline":
            messagebox.showinfo("Станок", "Установка уже остановлена.")
            return
        self.is_online = False
        self.current_state = "Offline"
        self.status_label.config(text=self.current_state, fg="red")
        self.update_status_dot()
        messagebox.showinfo("Станок", "Установка остановлена аварийно.")


if __name__ == "__main__":
    root = tk.Tk()
    app = MachineControlPanel(root)
    root.mainloop()