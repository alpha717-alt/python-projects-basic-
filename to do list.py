
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Main window
root = tk.Tk()
root.title("My To-Do List")
root.geometry("500x550")
root.configure(bg="#1e1e2e")

tasks = []

# Heading
heading = tk.Label(
    root,
    text="MY TO-DO LIST",
    font=("Arial", 22, "bold"),
    bg="#1e1e2e",
    fg="white"
)
heading.pack(pady=20)

# Date
date = tk.Label(
    root,
    text=datetime.now().strftime("%d %B %Y"),
    font=("Arial", 11),
    bg="#1e1e2e",
    fg="gray"
)
date.pack()

# Input field
entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=25
)
entry.pack(pady=20)

# Task list
task_list = tk.Listbox(
    root,
    font=("Arial", 12),
    width=40,
    height=12,
    bg="#313244",
    fg="white",
    selectbackground="#585b70"
)
task_list.pack(pady=10)


# Add task
def add_task():
    task = entry.get()

    if task.strip() == "":
        messagebox.showwarning("Warning", "Enter a task first!")
    else:
        tasks.append(task)
        task_list.insert(tk.END, "☐ " + task)
        entry.delete(0, tk.END)


# Delete task
def delete_task():
    selected = task_list.curselection()

    if selected:
        index = selected[0]
        task_list.delete(index)
        tasks.pop(index)
    else:
        messagebox.showwarning("Warning", "Select a task!")


# Mark completed
def complete_task():
    selected = task_list.curselection()

    if selected:
        index = selected[0]
        task = tasks[index]
        task_list.delete(index)
        task_list.insert(index, "✔ " + task)
    else:
        messagebox.showwarning("Warning", "Select a task!")


# Buttons
add_button = tk.Button(
    root,
    text="Add Task",
    command=add_task,
    bg="#a6e3a1",
    width=15
)
add_button.pack(pady=5)

complete_button = tk.Button(
    root,
    text="Complete Task",
    command=complete_task,
    bg="#89b4fa",
    width=15
)
complete_button.pack(pady=5)

delete_button = tk.Button(
    root,
    text="Delete Task",
    command=delete_task,
    bg="#f38ba8",
    width=15
)
delete_button.pack(pady=5)

root.mainloop()
