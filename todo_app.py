import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

tasks = []

def add_task():
    task_text = entry.get()
    priority = priority_var.get()
    if task_text:
        tasks.append({"task": task_text, "done": False, "priority": priority})
        entry.delete(0, tk.END)
        sort_tasks()
        update_listbox()
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def toggle_done(index):
    tasks[index]["done"] = not tasks[index]["done"]
    update_listbox()

def update_task(index):
    new_text = simpledialog.askstring("Update Task", "Enter new task:", initialvalue=tasks[index]["task"])
    if new_text:
        tasks[index]["task"] = new_text
        sort_tasks()
        update_listbox()

def change_priority(index, new_priority):
    tasks[index]["priority"] = new_priority
    sort_tasks()
    update_listbox()

def delete_task(index):
    del tasks[index]
    update_listbox()

def clear_completed():
    global tasks
    tasks = [task for task in tasks if not task["done"]]
    update_listbox()

def sort_tasks():
    tasks.sort(key=lambda x: (x["priority"], x["done"]))  # priority first, then incomplete first

def update_listbox():
    for widget in task_frame.winfo_children():
        widget.destroy()

    for index, task in enumerate(tasks):
        frame = tk.Frame(task_frame, bg="#2c3e50", pady=5)
        frame.pack(fill="x", padx=10, pady=2)

        # Checkbox
        var = tk.BooleanVar(value=task["done"])
        check = tk.Checkbutton(frame, variable=var, command=lambda i=index: toggle_done(i), bg="#2c3e50", fg="white", selectcolor="#34495e")
        check.pack(side="left")

        # Task label
        lbl = tk.Label(frame, text=task["task"], fg="white" if not task["done"] else "gray", bg="#2c3e50", font=("Arial", 12, "bold"))
        lbl.pack(side="left", padx=5)

        # Priority Dropdown
        priority_box = ttk.Combobox(frame, values=[1, 2, 3, 4], width=3, state="readonly")
        priority_box.set(task["priority"])
        priority_box.pack(side="left", padx=5)
        priority_box.bind("<<ComboboxSelected>>", lambda e, i=index, box=priority_box: change_priority(i, int(box.get())))

        # Update button
        update_btn = tk.Button(frame, text="Update", command=lambda i=index: update_task(i), bg="#2980b9", fg="white")
        update_btn.pack(side="left", padx=5)

        # Delete button
        delete_btn = tk.Button(frame, text="Delete", command=lambda i=index: delete_task(i), bg="#e74c3c", fg="white")
        delete_btn.pack(side="left", padx=5)

# ----------------- UI Setup -----------------

root = tk.Tk()
root.title("To-Do List with Priorities")
root.geometry("600x500")
root.configure(bg="#34495e")

title = tk.Label(root, text="To-Do List Manager", font=("Arial", 18, "bold"), fg="white", bg="#34495e")
title.pack(pady=10)

frame = tk.Frame(root, bg="#34495e")
frame.pack(pady=10)

entry = tk.Entry(frame, width=30, font=("Arial", 12))
entry.pack(side="left", padx=5)

priority_var = tk.IntVar(value=2)  # default priority
priority_menu = ttk.Combobox(frame, textvariable=priority_var, values=[1, 2, 3, 4], width=3, state="readonly")
priority_menu.pack(side="left", padx=5)

add_button = tk.Button(frame, text="Add Task", command=add_task, bg="#27ae60", fg="white")
add_button.pack(side="left", padx=5)

clear_button = tk.Button(frame, text="Clear Completed", command=clear_completed, bg="#e74c3c", fg="white")
clear_button.pack(side="left", padx=5)

task_frame = tk.Frame(root, bg="#34495e")
task_frame.pack(fill="both", expand=True, pady=10)

update_listbox()

root.mainloop()
