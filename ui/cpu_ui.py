import tkinter as tk
from tkinter import ttk, messagebox, font

from algorithms.cpu import fcfs, sjf, priority_scheduling, round_robin
from utils.gantt import draw_gantt
from utils.cpu_scheduling_data import fcfs_data, sjf_data, priority_data, rr_data


def open_cpu_window(parent, go_back):
    for widget in parent.winfo_children():
        widget.destroy()

    win = parent
    rows = []

    default_font = ("Helvetica", 11)
    header_font = ("Helvetica", 12, "bold")

    # ------------------ Header ------------------
    tk.Button(win, text="⬅ Back", font=default_font, bg="#888", fg="white",
              width=8, command=go_back).pack(anchor="w", padx=10, pady=5)
    tk.Label(win, text="CPU Scheduling", font=("Helvetica", 18, "bold")).pack(pady=10)

    # ------------------ Scrollable Frame ------------------
    canvas = tk.Canvas(win, height=500)
    canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)

    scrollbar = ttk.Scrollbar(win, orient="vertical", command=canvas.yview)
    scrollbar.pack(side="right", fill="y")

    scrollable_frame = tk.Frame(canvas)
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    # Windows & Mac
    canvas.bind_all("<MouseWheel>", _on_mousewheel)

    # Linux (optional but good)
    canvas.bind_all("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))
    canvas.bind_all("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))
    
    # ------------------ Algorithm ------------------
    tk.Label(scrollable_frame, text="Select Algorithm:", font=header_font).pack(pady=5)
    algo = ttk.Combobox(
        scrollable_frame,
        values=["FCFS", "SJF", "Priority", "Round Robin"],
        state="readonly",
        font=default_font,
        width=15
    )
    algo.pack(pady=5)
    algo.current(0)

    # ------------------ Table ------------------
    tk.Label(scrollable_frame, text="Processes Table:", font=header_font).pack(pady=5)
    table_frame = tk.Frame(scrollable_frame)
    table_frame.pack(pady=5)

    headers = ["PID", "AT", "BT", "Priority", "Action"]
    for col, h in enumerate(headers):
        tk.Label(table_frame, text=h, width=12, font=header_font,
                 borderwidth=2, relief="ridge", bg="#d9d9d9").grid(row=0, column=col, padx=1, pady=1)

    def refresh_table():
        for i, row in enumerate(rows, start=1):
            for col, key in enumerate(['id', 'at', 'bt', 'priority']):
                row[key].grid(row=i, column=col, padx=1, pady=1)
            row['btn'].grid(row=i, column=4, padx=1, pady=1)

    def delete_row(row):
        for widget in row.values():
            widget.destroy()
        rows.remove(row)
        refresh_table()

    def add_row(data=None):
        row_index = len(rows) + 1
        row = {}
        row['id'] = tk.Entry(table_frame, width=12, font=default_font, justify="center", bg="#ffffff")
        row['id'].grid(row=row_index, column=0, padx=1, pady=1)
        row['at'] = tk.Entry(table_frame, width=12, font=default_font, justify="center", bg="#ffffff")
        row['at'].grid(row=row_index, column=1, padx=1, pady=1)
        row['bt'] = tk.Entry(table_frame, width=12, font=default_font, justify="center", bg="#ffffff")
        row['bt'].grid(row=row_index, column=2, padx=1, pady=1)
        row['priority'] = tk.Entry(table_frame, width=12, font=default_font, justify="center", bg="#ffffff")
        row['priority'].grid(row=row_index, column=3, padx=1, pady=1)

        btn = tk.Button(table_frame, text="✖", font=default_font, bg="#ff6666", fg="white",
                        width=4, command=lambda r=row: delete_row(r))
        btn.grid(row=row_index, column=4, padx=1, pady=1)
        row['btn'] = btn

        rows.append(row)

        if data:
            row['id'].insert(0, data['id'])
            row['at'].insert(0, data['at'])
            row['bt'].insert(0, data['bt'])
            row['priority'].insert(0, data['priority'])

    def clear_table():
        for row in rows:
            for widget in row.values():
                widget.destroy()
        rows.clear()

    def fill_table(data):
        clear_table()
        for proc in data:
            add_row(proc)

    def on_algo_change(event):
        selected = algo.get()
        if selected == "FCFS":
            fill_table(fcfs_data)
        elif selected == "SJF":
            fill_table(sjf_data)
        elif selected == "Priority":
            fill_table(priority_data)
        elif selected == "Round Robin":
            fill_table(rr_data)
            quantum_entry.delete(0, tk.END)
            quantum_entry.insert(0, "2")

    algo.bind("<<ComboboxSelected>>", on_algo_change)

    tk.Button(scrollable_frame, text="+ Add Process", font=default_font, bg="#4CAF50", fg="white",
              width=15, command=add_row).pack(pady=5)

    tk.Label(scrollable_frame, text="Time Quantum (RR only):", font=header_font).pack(pady=5)
    quantum_entry = tk.Entry(scrollable_frame, font=default_font, justify="center")
    quantum_entry.pack(pady=5)

    output = tk.Text(scrollable_frame, height=10, font=default_font)
    output.pack(pady=5, padx=10, fill="x")

    gantt_canvas = tk.Canvas(scrollable_frame, width=750, height=150, bg="#e6e6e6")
    gantt_canvas.pack(pady=10)

    fill_table(fcfs_data)  # default FCFS

    def parse_inputs():
        processes = []
        for i, row in enumerate(rows):
            try:
                processes.append({
                    'id': int(row['id'].get()),
                    'at': int(row['at'].get()),
                    'bt': int(row['bt'].get()),
                    'priority': int(row['priority'].get() or 0)
                })
            except:
                raise ValueError(f"Invalid input in row {i+1}")
        return processes

    def run():
        try:
            if not rows:
                raise ValueError("Add at least one process")
            processes = parse_inputs()
            selected = algo.get()

            if selected == "FCFS":
                result, timeline = fcfs(processes)
            elif selected == "SJF":
                result, timeline = sjf(processes)
            elif selected == "Priority":
                result, timeline = priority_scheduling(processes)
            elif selected == "Round Robin":
                if not quantum_entry.get().isdigit():
                    raise ValueError("Invalid Quantum")
                q = int(quantum_entry.get())
                result, timeline = round_robin(processes, q)
            else:
                raise ValueError("Select an algorithm")

            output.delete("1.0", tk.END)
            total_wt = total_tat = 0
            for p in result:
                output.insert(tk.END, f"P{p['id']} CT={p['ct']} WT={p['wt']} TAT={p['tat']}\n")
                total_wt += p['wt']
                total_tat += p['tat']
            n = len(result)
            output.insert(tk.END, f"\nAvg WT = {total_wt/n:.2f}")
            output.insert(tk.END, f"\nAvg TAT = {total_tat/n:.2f}")

            draw_gantt(gantt_canvas, timeline)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(scrollable_frame, text="Run", font=default_font, bg="#2196F3", fg="white",
              width=20, command=run).pack(pady=10)