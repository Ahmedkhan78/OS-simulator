import tkinter as tk
from tkinter import ttk
from ui.cpu_ui import open_cpu_window
from ui.memory_ui import open_memory_window
from ui.disk_ui import open_disk_window

def run_app():
    root = tk.Tk()
    root.title("OS Simulator")
    root.geometry("600x400")

    tk.Label(root, text="OS Simulator", font=("Arial", 18)).pack(pady=20)

    ttk.Button(root, text="CPU Scheduling", command=open_cpu_window).pack(pady=10)
    ttk.Button(root, text="Memory Management", command=open_memory_window).pack(pady=10)
    ttk.Button(root, text="Disk Scheduling", command=open_disk_window).pack(pady=10)

    root.mainloop()