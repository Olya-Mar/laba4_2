import tkinter as tk
from tkinter import messagebox
from cyclic_queue import QueueAPI
from cyc_queue import PythonQueue

# Цвета
BG = "#0D1117"
CARD = "#161B22"
ACCENT = "#00EDFF"
DANGER = "#FF4444"
WARNING = "#FFB347"
TEXT = "#FFFFFF"
TEXT_DIM = "#8B949E"

class QueueApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Циклическая очередь")
        self.root.geometry("950x650")
        self.root.configure(bg=BG)
        self.root.resizable(True, True)
        try:
            self.root.iconbitmap("icon.ico")
        except:
            pass
        
        self.center_window()
        
        # Тип очереди: "dynamic", "stl", "python"
        self.queue_type = tk.StringVar(value="dynamic")  
        self.queue = None
        self._init_queue()
        
        self.create_widgets()
        self.update_view()
    
    def _init_queue(self):
        """Создать очередь в зависимости от выбранного типа"""
        qtype = self.queue_type.get()
        if qtype == "dynamic":
            self.queue = QueueAPI(use_stl=False)
        elif qtype == "stl":
            self.queue = QueueAPI(use_stl=True)
        else:
            self.queue = PythonQueue()
    
    def _get_type_name(self):
        """Получить название типа очереди"""
        qtype = self.queue_type.get()
        if qtype == "dynamic":
            return "Динамическая (C++)"
        elif qtype == "stl":
            return "STL (C++)"
        else:
            return "Python"
    
    def center_window(self):
        self.root.update_idletasks()
        w, h = 950, 650
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")
    
    def create_widgets(self):
        # Верхняя панель
        top = tk.Frame(self.root, bg=BG)
        top.pack(fill=tk.X, padx=15, pady=10)
        
        tk.Label(top, text="⟳ ЦИКЛИЧЕСКАЯ ОЧЕРЕДЬ", font=("Segoe UI", 16, "bold"),
                bg=BG, fg=ACCENT).pack(side=tk.LEFT)
        
        # Переключатели
        toggle_frame = tk.Frame(top, bg=BG)
        toggle_frame.pack(side=tk.LEFT, padx=30)
        
        # Привязываем self.queue_type к кнопкам
        self.dyn_rb = tk.Radiobutton(toggle_frame, text="Динамическая (C++)", 
                                     variable=self.queue_type, value="dynamic",
                                     command=self.switch_queue,
                                     bg=BG, fg=TEXT, selectcolor=BG, activebackground=BG,
                                     font=("Segoe UI", 10))
        self.dyn_rb.pack(side=tk.LEFT, padx=5)
        
        self.stl_rb = tk.Radiobutton(toggle_frame, text="STL (C++)", 
                                     variable=self.queue_type, value="stl",
                                     command=self.switch_queue,
                                     bg=BG, fg=TEXT, selectcolor=BG, activebackground=BG,
                                     font=("Segoe UI", 10))
        self.stl_rb.pack(side=tk.LEFT, padx=5)
        
        self.py_rb = tk.Radiobutton(toggle_frame, text="Python", 
                                    variable=self.queue_type, value="python",
                                    command=self.switch_queue,
                                    bg=BG, fg=TEXT, selectcolor=BG, activebackground=BG,
                                    font=("Segoe UI", 10))
        self.py_rb.pack(side=tk.LEFT, padx=5)
        
        # Статус
        self.status = tk.Label(top, text="● ГОТОВ", font=("Segoe UI", 9),
                              bg=BG, fg=ACCENT)
        self.status.pack(side=tk.RIGHT)
        
        # Область для очереди
        self.canvas_frame = tk.Frame(self.root, bg=CARD)
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)
        
        # Canvas с прокруткой
        self.canvas = tk.Canvas(self.canvas_frame, bg=CARD, highlightthickness=0)
        self.scrollbar = tk.Scrollbar(self.canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg=CARD)
        
        self.scrollable_frame.bind("<Configure>", self.on_frame_configure)
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw", width=self.canvas_frame.winfo_width())
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Скролл колесом мыши
        self.canvas.bind("<MouseWheel>", self.on_mousewheel)
        self.scrollable_frame.bind("<MouseWheel>", self.on_mousewheel)
        
        self.canvas_frame.bind("<Configure>", self.on_canvas_configure)
        
        # Кнопки
        btn_frame = tk.Frame(self.root, bg=BG)
        btn_frame.pack(fill=tk.X, padx=15, pady=10)
        
        buttons = [
            ("➕ ДОБАВИТЬ", self.add_element, ACCENT),
            ("➖ УДАЛИТЬ", self.remove_element, DANGER),
            ("🔄 РАЗВЕРНУТЬ", self.reverse_queue, WARNING),
            ("🗑 ОЧИСТИТЬ", self.clear_queue, TEXT_DIM),
        ]
        
        for text, cmd, color in buttons:
            btn = tk.Button(btn_frame, text=text, command=cmd,
                          bg=color, fg=BG if color == ACCENT else TEXT,
                          font=("Segoe UI", 10, "bold"),
                          relief=tk.FLAT, padx=20, pady=8, cursor="hand2")
            btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=5)
        
        # Панель ввода
        input_frame = tk.Frame(self.root, bg=BG)
        input_frame.pack(fill=tk.X, padx=25, pady=15)
        
        input_card = tk.Frame(input_frame, bg=CARD, relief=tk.FLAT)
        input_card.pack(expand=True, fill=tk.X)
        
        tk.Label(input_card, text="⌨️", font=("Segoe UI", 14),
                bg=CARD, fg=ACCENT).pack(side=tk.LEFT, padx=(15, 5))
        
        tk.Label(input_card, text="Введите число и нажмите Enter:", font=("Segoe UI", 11),
                bg=CARD, fg=TEXT).pack(side=tk.LEFT)
        
        self.entry = tk.Entry(input_card, font=("Segoe UI", 13, "bold"),
                             bg=BG, fg=ACCENT, insertbackground=ACCENT,
                             relief=tk.FLAT, bd=0, width=10)
        self.entry.pack(side=tk.LEFT, padx=10, ipady=8)
        self.entry.bind("<Return>", lambda e: self.add_element())
        
        self.info_label = tk.Label(input_card, text="", font=("Segoe UI", 9),
                                   bg=CARD, fg=TEXT_DIM)
        self.info_label.pack(side=tk.RIGHT, padx=15)
        
        # Начальное отображение типа
        self.info_label.config(text=f"{self._get_type_name()} | Размер: 0")
    
    def on_frame_configure(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def on_canvas_configure(self, event):
        self.canvas.itemconfig(1, width=event.width)
    
    def on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def switch_queue(self):
        """Переключение типа очереди"""
        old_size = self.queue.size() if self.queue else 0
        
        # Создаём новую очередь
        self._init_queue()
        self.update_view()
        
        # Показываем уведомление о переключении
        self.set_status(f"Переключено на {self._get_type_name()}")
    
    def update_view(self):
        # Очищаем
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        elements = self.queue.get_all() if self.queue else []
        n = len(elements)
        
        # Обновляем информацию
        self.info_label.config(text=f"{self._get_type_name()} | Размер: {n}")
        
        if n == 0:
            empty_label = tk.Label(self.scrollable_frame, text="⚡ ОЧЕРЕДЬ ПУСТА ⚡\n\nДобавьте элементы через поле ввода",
                                   font=("Segoe UI", 14), bg=CARD, fg=ACCENT)
            empty_label.pack(expand=True, pady=50)
            return
        
        # Квадраты
        cols = 10
        square_size = 65
        
        row_frame = None
        for i, val in enumerate(elements):
            if i % cols == 0:
                row_frame = tk.Frame(self.scrollable_frame, bg=CARD)
                row_frame.pack(pady=5)
            
            square_frame = tk.Frame(row_frame, bg=CARD)
            square_frame.pack(side=tk.LEFT, padx=4, pady=4)
            
            square = tk.Canvas(square_frame, width=square_size, height=square_size,
                              bg=ACCENT, highlightthickness=1, highlightbackground=TEXT_DIM)
            square.pack()
            square.create_text(square_size//2, square_size//2, text=str(val),
                              font=("Segoe UI", 14, "bold"), fill=BG)
            
            if i == 0:
                tk.Label(square_frame, text="FIRST", font=("Segoe UI", 7, "bold"),
                        bg=CARD, fg=ACCENT).pack(pady=(2, 0))
            elif i == n-1:
                tk.Label(square_frame, text="LAST", font=("Segoe UI", 7, "bold"),
                        bg=CARD, fg=ACCENT).pack(pady=(2, 0))
            else:
                tk.Label(square_frame, text="", height=1, bg=CARD).pack()
            
            if i < n-1 and (i+1) % cols != 0:
                tk.Label(row_frame, text="→", font=("Segoe UI", 18),
                        bg=CARD, fg=ACCENT).pack(side=tk.LEFT, padx=2)
        
        self.scrollable_frame.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def set_status(self, msg, error=False):
        color = DANGER if error else ACCENT
        self.status.config(text=f"● {msg}", fg=color)
        self.root.after(2000, lambda: self.status.config(text="● ГОТОВ", fg=ACCENT))
    
    def add_element(self):
        try:
            val = int(self.entry.get())
            self.queue.push(val)
            self.update_view()
            self.set_status(f"Добавлено: {val}")
        except ValueError:
            messagebox.showerror("Ошибка", "Введите целое число!")
    
    def remove_element(self):
        val = self.queue.pop()
        if val is not None:
            self.update_view()
            self.set_status(f"Удалено: {val}")
        else:
            messagebox.showwarning("Предупреждение", "Очередь пуста!")
    
    def reverse_queue(self):
        if self.queue.size() <= 1:
            messagebox.showinfo("Информация", "Нужно минимум 2 элемента для разворота!")
            return
        self.queue.reverse()
        self.update_view()
        self.set_status("Очередь развёрнута")
    
    def clear_queue(self):
        if self.queue.size() > 0:
            if messagebox.askyesno("Подтверждение", "Очистить очередь?"):
                self.queue.clear()
                self.update_view()
                self.set_status("Очередь очищена")


if __name__ == "__main__":
    root = tk.Tk()
    app = QueueApp(root)
    root.mainloop()