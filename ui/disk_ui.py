import tkinter as tk
from tkinter import ttk, messagebox

from algorithms.disk import fcfs, sstf, scan, cscan
from utils.disk_data import fcfs_data, sstf_data, scan_data, cscan_data


def open_disk_window(parent, go_back):
    for widget in parent.winfo_children():
        widget.destroy()

    win = parent

    tk.Button(win, text="⬅ Back", bg="#888", fg="white",
              command=go_back).pack(anchor="w", padx=10, pady=5)

    tk.Label(win, text="Disk Scheduling", font=("Arial", 18, "bold")).pack(pady=10)

    # -------- Algorithm --------
    algo = ttk.Combobox(win, values=["FCFS", "SSTF", "SCAN", "C-SCAN"], state="readonly")
    algo.pack()
    algo.current(0)

    # -------- Inputs --------
    tk.Label(win, text="Initial Head Position").pack()
    head_entry = tk.Entry(win)
    head_entry.pack()

    tk.Label(win, text="Requests (space separated)").pack()
    req_entry = tk.Entry(win, width=50)
    req_entry.pack()

    tk.Label(win, text="Direction (SCAN only)").pack()
    direction_box = ttk.Combobox(win, values=["left", "right"], state="readonly")
    direction_box.pack()
    direction_box.set("right")

    output = tk.Text(win, height=10)
    output.pack(pady=10)

    # -------- Auto Fill --------
    def fill(data):
        head_entry.delete(0, tk.END)
        head_entry.insert(0, data["head"])

        req_entry.delete(0, tk.END)
        req_entry.insert(0, " ".join(map(str, data["requests"])))

    def on_algo_change(event):
        a = algo.get()

        if a == "FCFS":
            fill(fcfs_data)
        elif a == "SSTF":
            fill(sstf_data)
        elif a == "SCAN":
            fill(scan_data)
            direction_box.set(scan_data["direction"])
        else:
            fill(cscan_data)

    algo.bind("<<ComboboxSelected>>", on_algo_change)

    fill(fcfs_data)

    # -------- Run --------
    def run():
        try:
            head = int(head_entry.get())
            requests = list(map(int, req_entry.get().split()))
            a = algo.get()

            if a == "FCFS":
                seq, seek = fcfs(requests, head)
            elif a == "SSTF":
                seq, seek = sstf(requests, head)
            elif a == "SCAN":
                seq, seek = scan(requests, head, direction=direction_box.get())
            else:
                seq, seek = cscan(requests, head)

            output.delete("1.0", tk.END)

            output.insert(tk.END, f"Sequence:\n{seq}\n\n")
            output.insert(tk.END, f"Total Seek Time: {seek}")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(win, text="Run", bg="#4CAF50", fg="white",
              width=20, command=run).pack(pady=10)