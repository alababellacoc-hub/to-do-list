import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

TASK_FILE = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Task Manager")
        self.root.geometry("450x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f4f8")

        self.tasks = load_tasks()

        self.create_widgets()
        self.update_task_list()

    def create_widgets(self):
        # Title
        self.title = ttk.Label(self.root, text="📝 Task Manager", font=("Segoe UI", 20, "bold"), background="#f0f4f8")
        self.title.pack(pady=20)

        # Entry
        self.task_var = tk.StringVar()
        self.task_entry = ttk.Entry(self.root, textvariable=self.task_var, font=("Segoe UI", 12), width=35)
        self.task_entry.pack(pady=10, ipady=6)

        # Buttons
        self.button_frame = tk.Frame(self.root, bg="#f0f4f8")
        self.button_frame.pack(pady=10)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("Accent.TButton",
                        foreground="white",
                        background="#007acc",
                        font=("Segoe UI", 10, "bold"),
                        padding=6)
        style.map("Accent.TButton",
                  background=[("active", "#005f99")])

        self.add_btn = ttk.Button(self.button_frame, text="Add", style="Accent.TButton", command=self.add_task)
        self.add_btn.grid(row=0, column=0, padx=5)

        self.complete_btn = ttk.Button(self.button_frame, text="Complete", style="Accent.TButton", command=self.mark_complete)
        self.complete_btn.grid(row=0, column=1, padx=5)

        self.delete_btn = ttk.Button(self.button_frame, text="Delete", style="Accent.TButton", command=self.delete_task)
        self.delete_btn.grid(row=0, column=2, padx=5)

        # Listbox (with scrollbar)
        self.list_frame = tk.Frame(self.root)
        self.list_frame.pack(pady=20)

        self.scrollbar = ttk.Scrollbar(self.list_frame, orient=tk.VERTICAL)
        self.task_listbox = tk.Listbox(self.list_frame,
                                       font=("Segoe UI", 12),
                                       width=40,
                                       height=15,
                                       yscrollcommand=self.scrollbar.set,
                                       selectbackground="#cce6ff",
                                       activestyle="none",
                                       borderwidth=0,
                                       highlightthickness=0)
        self.scrollbar.config(command=self.task_listbox.yview)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.pack(side=tk.LEFT, fill=tk.BOTH)

    def update_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            prefix = "✔" if task["done"] else "•"
            self.task_listbox.insert(tk.END, f"{prefix} {task['task']}")

    def add_task(self):
        task_text = self.task_var.get().strip()
        if not task_text:
            messagebox.showwarning("Warning", "Task cannot be empty.")
            return
        self.tasks.append({"task": task_text, "done": False})
        self.task_var.set("")
        self.update_task_list()
        save_tasks(self.tasks)

    def mark_complete(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to mark complete.")
            return
        index = selected[0]
        self.tasks[index]["done"] = True
        self.update_task_list()
        save_tasks(self.tasks)

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to delete.")
            return
        index = selected[0]
        del self.tasks[index]
        self.update_task_list()
        save_tasks(self.tasks)

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()
