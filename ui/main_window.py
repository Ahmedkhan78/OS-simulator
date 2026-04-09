import tkinter as tk
from tkinter import ttk

from ui.cpu_ui import open_cpu_window
from ui.memory_ui import open_memory_window
from ui.disk_ui import open_disk_window


def run_app():
    root = tk.Tk()
    root.title("OS Simulator")
    root.geometry("900x650")
    root.minsize(700, 500)  # minimum size
    root.rowconfigure(0, weight=1)
    root.columnconfigure(0, weight=1)

    main_frame = tk.Frame(root)
    main_frame.grid(row=0, column=0, sticky="nsew")  # fill whole window

    # make frame resizable
    main_frame.rowconfigure(0, weight=1)
    main_frame.columnconfigure(0, weight=1)

    def clear_frame():
        for widget in main_frame.winfo_children():
            widget.destroy()

    def show_home():
        clear_frame()

        # Home container frame (centered)
        container = tk.Frame(main_frame)
        container.grid(row=0, column=0, sticky="nsew")
        container.rowconfigure(0, weight=1)
        container.columnconfigure(0, weight=1)

        tk.Label(container, text="OS Simulator", font=("Arial", 24, "bold")).pack(pady=30)

        # Buttons frame
        buttons_frame = tk.Frame(container)
        buttons_frame.pack(pady=20, expand=True)

        for text, command in [
            ("CPU Scheduling", lambda: open_cpu_window(main_frame, show_home)),
            ("Memory Management", lambda: open_memory_window(main_frame, show_home)),
            ("Disk Scheduling", lambda: open_disk_window(main_frame, show_home))
        ]:
            btn = ttk.Button(buttons_frame, text=text, command=command)
            btn.pack(fill="x", pady=10, ipadx=10, ipady=5)

    show_home()
    root.mainloop()