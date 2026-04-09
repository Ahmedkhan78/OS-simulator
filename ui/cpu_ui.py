import tkinter as tk
from algorithms.cpu import fcfs

def open_cpu_window():
    win = tk.Toplevel()
    win.title("CPU Scheduling")

    tk.Label(win, text="Enter Burst Times (comma separated)").pack()

    entry = tk.Entry(win)
    entry.pack()

    output = tk.Label(win, text="")
    output.pack()

    def run():
        data = list(map(int, entry.get().split(",")))
        processes = [(i+1, bt) for i, bt in enumerate(data)]
        wt, tat = fcfs(processes)

        result = ""
        for i in range(len(processes)):
            result += f"P{i+1} WT={wt[i]} TAT={tat[i]}\n"

        output.config(text=result)

    tk.Button(win, text="Run FCFS", command=run).pack()