import tkinter as tk
from tkinter import ttk, messagebox
import data_manager # type: ignore
from datetime import datetime
from typing import Any, List, Dict

BG_COLOR = "#0f172a"
FG_COLOR = "#f8fafc"
CARD_BG = "#1e293b"
INPUT_BG = "#334155"
ACCENT = "#8b5cf6"
ACCENT_HOVER = "#7c3aed"
SUCCESS = "#10b981"
DANGER = "#ef4444"
FONT_FAM = "Segoe UI"

class StudyPlannerApp:
    main_container: tk.Frame
    progress_lbl: tk.Label
    progress_bar: ttk.Progressbar
    tree: ttk.Treeview

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("📚 Smart Study Planner")
        self.root.geometry("1000x750")
        self.root.configure(bg=BG_COLOR)
        
        self.subject_var = tk.StringVar()
        self.topic_var = tk.StringVar()
        self.deadline_var = tk.StringVar(value=datetime.today().strftime('%Y-%m-%d'))
        self.priority_var = tk.StringVar()
        
        self.setup_styles()
        self.create_widgets()
        self.refresh_ui()

    def setup_styles(self) -> None:
        style = ttk.Style(self.root)
        style.theme_use('clam')
        style.configure("Treeview", 
                        background=CARD_BG,
                        foreground=FG_COLOR,
                        fieldbackground=CARD_BG,
                        rowheight=35,
                        font=(FONT_FAM, 10),
                        borderwidth=0)
        style.map('Treeview', background=[('selected', ACCENT)])
        style.configure("Treeview.Heading", 
                        background=INPUT_BG, 
                        foreground=FG_COLOR, 
                        font=(FONT_FAM, 11, "bold"),
                        borderwidth=0,
                        padding=5)
        style.configure("Vertical.TScrollbar", 
                        background=INPUT_BG,
                        troughcolor=CARD_BG,
                        bordercolor=CARD_BG,
                        arrowcolor=FG_COLOR)
        style.configure("TProgressbar", thickness=20, background=SUCCESS, troughcolor=INPUT_BG)

    def create_widgets(self) -> None:
        self.main_container = tk.Frame(self.root, bg=BG_COLOR, padx=30, pady=20)   # type: ignore
        self.main_container.pack(fill="both", expand=True)

        header_frame = tk.Frame(self.main_container, bg=BG_COLOR)
        header_frame.pack(fill="x", pady=20)   # type: ignore
        
        tk.Label(header_frame, text="📚 Smart Study Planner", bg=BG_COLOR, fg=FG_COLOR, font=(FONT_FAM, 22, "bold")).pack(side="left")
        
        progress_frame = tk.Frame(header_frame, bg=BG_COLOR)
        progress_frame.pack(side="right", fill="x")
        self.progress_lbl = tk.Label(progress_frame, text="Progress: 0%", bg=BG_COLOR, fg=FG_COLOR, font=(FONT_FAM, 12, "bold"))
        self.progress_lbl.pack(side="top", anchor="e")
        self.progress_bar = ttk.Progressbar(progress_frame, style="TProgressbar", length=200, mode="determinate")
        self.progress_bar.pack(side="top", pady=5)   # type: ignore

        input_border = tk.Frame(self.main_container, bg=INPUT_BG, bd=1)
        input_border.pack(fill="x", pady=20)   # type: ignore
        input_inner = tk.Frame(input_border, bg=CARD_BG, padx=20, pady=20)   # type: ignore
        input_inner.pack(fill="both", expand=True)

        labels = ["Subject", "Topic", "Deadline (YYYY-MM-DD)", "Priority"]
        for col, text in enumerate(labels):
            tk.Label(input_inner, text=text, bg=CARD_BG, fg="#94a3b8", font=(FONT_FAM, 10, "bold")).grid(row=0, column=col, padx=10, pady=5, sticky="w")   # type: ignore

        tk.Entry(input_inner, textvariable=self.subject_var, font=(FONT_FAM, 12), bg=INPUT_BG, fg="white", insertbackground="white", relief="flat").grid(row=1, column=0, padx=10, pady=15, sticky="ew", ipady=8)   # type: ignore
        tk.Entry(input_inner, textvariable=self.topic_var, font=(FONT_FAM, 12), bg=INPUT_BG, fg="white", insertbackground="white", relief="flat").grid(row=1, column=1, padx=10, pady=15, sticky="ew", ipady=8)   # type: ignore
        tk.Entry(input_inner, textvariable=self.deadline_var, font=(FONT_FAM, 12), bg=INPUT_BG, fg="white", insertbackground="white", relief="flat").grid(row=1, column=2, padx=10, pady=15, sticky="ew", ipady=8)   # type: ignore
        
        priority_combo = ttk.Combobox(input_inner, textvariable=self.priority_var, values=["High", "Medium", "Low"], state="readonly", font=(FONT_FAM, 12))
        priority_combo.grid(row=1, column=3, padx=10, pady=15, sticky="ew", ipady=8)   # type: ignore
        priority_combo.current(1) 

        for i in range(4):
            input_inner.grid_columnconfigure(i, weight=1)

        tk.Button(input_inner, text="➕ Add Study Task", bg=ACCENT, fg="white", font=(FONT_FAM, 12, "bold"), relief="flat", activebackground=ACCENT_HOVER, activeforeground="white", cursor="hand2", command=self.add_task).grid(row=2, column=0, columnspan=4, pady=10, sticky="ew", ipady=8)   # type: ignore

        table_border = tk.Frame(self.main_container, bg=INPUT_BG, bd=1)
        table_border.pack(fill="both", expand=True)

        table_card = tk.Frame(table_border, bg=CARD_BG)
        table_card.pack(fill="both", expand=True)

        table_header = tk.Frame(table_card, bg=CARD_BG, padx=20, pady=15)   # type: ignore
        table_header.pack(fill="x")
        
        tk.Label(table_header, text="Your Study Plan", bg=CARD_BG, fg=FG_COLOR, font=(FONT_FAM, 16, "bold")).pack(side="left")
        
        actions_frame = tk.Frame(table_header, bg=CARD_BG)
        actions_frame.pack(side="right")
        
        tk.Button(actions_frame, text="💡 Suggest Next", bg="#f59e0b", fg="white", font=(FONT_FAM, 10, "bold"), relief="flat", activebackground="#d97706", activeforeground="white", cursor="hand2", padx=10, pady=5, command=self.suggest_next).pack(side="left", padx=10)   # type: ignore
        tk.Button(actions_frame, text="✅ Mark Completed", bg=SUCCESS, fg="white", font=(FONT_FAM, 10, "bold"), relief="flat", activebackground="#059669", activeforeground="white", cursor="hand2", padx=10, pady=5, command=self.mark_completed).pack(side="left", padx=10)   # type: ignore
        tk.Button(actions_frame, text="🗑️ Delete", bg=DANGER, fg="white", font=(FONT_FAM, 10, "bold"), relief="flat", activebackground="#dc2626", activeforeground="white", cursor="hand2", padx=10, pady=5, command=self.delete_task).pack(side="left")   # type: ignore

        list_frame = tk.Frame(table_card, bg=CARD_BG, padx=20, pady=20)   # type: ignore
        list_frame.pack(fill="both", expand=True)

        cols = ("id", "subject", "topic", "deadline", "priority", "status")
        self.tree = ttk.Treeview(list_frame, columns=cols, show="headings", height=10)
        
        for col, text, width in zip(cols, ["ID", "Subject", "Topic", "Deadline", "Priority", "Status"], [50, 150, 250, 120, 100, 100]):
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor="center" if col != "topic" else "w")

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.config(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.tag_configure('completed', foreground="#94a3b8", font=(FONT_FAM, 10, "overstrike"))
        self.tree.tag_configure('high_priority', foreground="#ef4444")
        self.tree.tag_configure('medium_priority', foreground="#f59e0b")
        self.tree.tag_configure('low_priority', foreground="#10b981")

    def refresh_ui(self) -> None:
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        tasks: List[Dict[str, Any]] = data_manager.get_all_tasks()
        tasks.sort(key=lambda x: (bool(x.get('completed', False)), str(x.get('deadline', ''))))
        
        for t in tasks:
            is_done = bool(t.get('completed', False))
            status = "Completed" if is_done else "Pending"
            priority = str(t.get('priority', 'Medium'))
            
            tags = ()
            if is_done:
                tags = ('completed',)
            elif priority == 'High':
                tags = ('high_priority',)
            elif priority == 'Medium':
                tags = ('medium_priority',)
            else:
                tags = ('low_priority',)
                
            task_id = str(t.get('id', ''))
            subject = str(t.get('subject', ''))
            topic = str(t.get('topic', ''))
            deadline = str(t.get('deadline', ''))
            
            self.tree.insert("", "end", values=(task_id, subject, topic, deadline, priority, status), tags=tags)
            
        progress = data_manager.calculate_progress()
        self.progress_lbl.config(text=f"Progress: {progress:.1f}%")
        self.progress_bar['value'] = progress

    def add_task(self) -> None:
        subject = self.subject_var.get().strip()
        topic = self.topic_var.get().strip()
        deadline = self.deadline_var.get().strip()
        priority = self.priority_var.get().strip()

        if not subject or not topic or not deadline:
            messagebox.showerror("Validation", "Subject, Topic, and Deadline are required!")
            return
            
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Format Error", "Deadline must be in YYYY-MM-DD format!")
            return

        data_manager.add_task(subject, topic, deadline, priority)
        self.subject_var.set("")
        self.topic_var.set("")
        self.refresh_ui()

    def mark_completed(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select", "Please select a task to mark as completed.")
            return
            
        for item in selected:
            values = self.tree.item(item).get('values')
            if isinstance(values, (list, tuple)) and len(values) > 0:
                task_id = int(str(values[0]))
                data_manager.mark_completed(task_id)
            
        self.refresh_ui()

    def delete_task(self) -> None:
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Select", "Please select a task to delete.")
            return

        if messagebox.askyesno("Confirm", "Are you sure you want to delete selected task(s)?"):
            for item in selected:
                values = self.tree.item(item).get('values')
                if isinstance(values, (list, tuple)) and len(values) > 0:
                    task_id = int(str(values[0]))
                    data_manager.delete_task(task_id)
            self.refresh_ui()

    def suggest_next(self) -> None:
        task = data_manager.suggest_next_study()
        if not task:
            messagebox.showinfo("All Done!", "You have no pending tasks! Great job!")
            return
            
        msg = f"💡 We suggest focusing on:\n\n"
        msg += f"Subject: {task.get('subject', '')}\n"
        msg += f"Topic: {task.get('topic', '')}\n"
        msg += f"Deadline: {task.get('deadline', '')}\n"
        msg += f"Priority: {task.get('priority', '')}\n\n"
        msg += "This suggestion is based on your deadlines and priority levels."
        
        messagebox.showinfo("Next Study Suggestion", msg)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudyPlannerApp(root)
    root.mainloop()
