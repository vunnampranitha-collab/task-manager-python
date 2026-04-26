import tkinter as tk
from tkinter import messagebox
import json
import os

FILE_NAME = "tasks.json"

# Load tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)

# Update list display
def update_listbox():
    listbox.delete(0, tk.END)
    for task in tasks:
        status = "✅" if task["done"] else "❌"
        listbox.insert(tk.END, f"{task['task']} {status}")

# Add task
def add_task():
    task_text = entry.get()
    if task_text:
        tasks.append({"task": task_text, "done": False})
        entry.delete(0, tk.END)
        save_tasks()
        update_listbox()
    else:
        messagebox.showwarning("Warning", "Enter a task")

# Mark as done
def mark_done():
    try:
        index = listbox.curselection()[0]
        tasks[index]["done"] = True
        save_tasks()
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Select a task")

# Delete task
def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        save_tasks()
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Select a task")

# Main window
root = tk.Tk()
root.title("Task Manager")
root.geometry("400x400")

tasks = load_tasks()

# Entry
entry = tk.Entry(root, width=30)
entry.pack(pady=10)

# Buttons
tk.Button(root, text="Add Task", command=add_task).pack(pady=5)
tk.Button(root, text="Mark as Done", command=mark_done).pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task).pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

update_listbox()

root.mainloop()