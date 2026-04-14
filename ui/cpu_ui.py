import tkinter as tk
from tkinter import ttk, messagebox

from algorithms.cpu import fcfs, sjf, priority_scheduling, round_robin, srtf, priority_preemptive, mlq, mlfq
from utils.gantt import draw_gantt
from utils.random_data import generate_random_processes
from utils.context_switch import apply_context_switch, recompute_metrics, cpu_utilization



def open_cpu_window(parent, go_back):
    for widget in parent.winfo_children():
        widget.destroy()

    win = parent
    rows = []

    default_font = ("Helvetica", 11)
    header_font = ("Helvetica", 12, "bold")

    # ------------------ Header ------------------
    tk.Button(win, text="⬅ Back", font=default_font,
              bg="#888", fg="white", command=go_back).pack(anchor="w", padx=10, pady=5)

    tk.Label(win, text="CPU Scheduling",
             font=("Helvetica", 18, "bold")).pack(pady=10)

    # ================== MAIN CONTAINER ==================
    container = tk.Frame(win)
    container.pack(fill="both", expand=True)

    canvas = tk.Canvas(container)
    canvas.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
    scrollbar.pack(side="right", fill="y")

    canvas.configure(yscrollcommand=scrollbar.set)

    # ================== SCROLLABLE FRAME ==================
    scrollable_frame = tk.Frame(canvas)

    window_id = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

    # 👉 IMPORTANT: make frame full width
    def resize_frame(event):
        canvas.itemconfig(window_id, width=event.width)

    canvas.bind("<Configure>", resize_frame)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    # ================== CENTER WRAPPER ==================
    center_wrapper = tk.Frame(scrollable_frame)
    center_wrapper.pack(expand=True)

    # ================== MOUSE SCROLL ==================
    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", _on_mousewheel))
    canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

    # Linux
    canvas.bind_all("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))
    canvas.bind_all("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))

    # ================== CONTENT START ==================

    tk.Label(center_wrapper, text="Select Algorithm:", font=header_font).pack(pady=5)

    algo = ttk.Combobox(
        center_wrapper,
        values=["FCFS", "SJF", "Priority", "Round Robin", "SRTF", "Priority (Preemptive)", "MLQ", "MLFQ"],
        state="readonly",
        font=default_font,
        width=20
    )
    algo.pack(pady=5)
    algo.current(0)
    

    tk.Label(center_wrapper, text="Processes Table:", font=header_font).pack(pady=5)

    table_frame = tk.Frame(center_wrapper)
    table_frame.pack(pady=5)

    headers = ["PID", "AT", "BT", "Priority", "Action"]
    for col, h in enumerate(headers):
        tk.Label(table_frame, text=h, width=12, font=header_font,
                 borderwidth=2, relief="ridge", bg="#d9d9d9").grid(row=0, column=col)

    def refresh_table():
        for i, row in enumerate(rows, start=1):
            for col, key in enumerate(['id', 'at', 'bt', 'priority']):
                row[key].grid(row=i, column=col, padx=2, pady=2)
            row['btn'].grid(row=i, column=4, padx=2, pady=2)

    def delete_row(row):
        for widget in row.values():
            widget.destroy()
        rows.remove(row)
        refresh_table()

    def add_row(data=None):
        row = {}

        row['id'] = tk.Entry(table_frame, width=12, justify="center")
        row['at'] = tk.Entry(table_frame, width=12, justify="center")
        row['bt'] = tk.Entry(table_frame, width=12, justify="center")
        row['priority'] = tk.Entry(table_frame, width=12, justify="center")

        row['btn'] = tk.Button(table_frame, text="✖", bg="red", fg="white",
                               command=lambda r=row: delete_row(r))

        rows.append(row)

        if data:
            row['id'].insert(0, data['id'])
            row['at'].insert(0, data['at'])
            row['bt'].insert(0, data['bt'])
            row['priority'].insert(0, data['priority'])

        refresh_table()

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
        
        
        fill_table(generate_random_processes(4, selected))

        if selected == "Round Robin":
            quantum_entry.delete(0, tk.END)
            quantum_entry.insert(0, "2")
    fill_table(generate_random_processes(4, "FCFS"))

    algo.bind("<<ComboboxSelected>>", on_algo_change)

    tk.Button(center_wrapper, text="+ Add Process",
              bg="green", fg="white", command=add_row).pack(pady=5)

    tk.Label(center_wrapper, text="Time Quantum (RR only):",
             font=header_font).pack(pady=5)
    quantum_entry = tk.Entry(center_wrapper, justify="left", width=10)
    quantum_entry.pack(pady=5)
    tk.Label(center_wrapper, text="Context Switch (CS):",
         font=header_font).pack(pady=5)

    cs_entry = tk.Entry(center_wrapper, justify="left", width=10)
    cs_entry.pack(pady=5)
    cs_entry.insert(0, "0")


    output = tk.Text(center_wrapper, height=10, width=80)
    output.pack(pady=10)

    gantt_frame = tk.Frame(center_wrapper)
    gantt_frame.pack(fill="x", pady=10)

    gantt_canvas = tk.Canvas(gantt_frame, height=150, bg="#e6e6e6")
    gantt_canvas.pack(side="top", fill="x", expand=True)


    gantt_scroll = tk.Scrollbar(gantt_frame, orient="horizontal", command=gantt_canvas.xview)
    gantt_scroll.pack(side="bottom", fill="x")

    gantt_canvas.configure(xscrollcommand=gantt_scroll.set)

    def _on_shift_mousewheel(event):
        gantt_canvas.xview_scroll(int(-1 * (event.delta / 120)), "units")

    gantt_canvas.bind("<Shift-MouseWheel>", _on_shift_mousewheel)

    # Linux support
    gantt_canvas.bind("<Shift-Button-4>", lambda e: gantt_canvas.xview_scroll(-1, "units"))
    gantt_canvas.bind("<Shift-Button-5>", lambda e: gantt_canvas.xview_scroll(1, "units"))

    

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
            processes = parse_inputs()
            selected = algo.get()

            try:
                cs = int(cs_entry.get())
            except:
                    cs = 0

            cs = max(0, cs)

            # ================= ALGO =================
            if selected == "FCFS":
                result, timeline = fcfs(processes)

            elif selected == "SJF":
                result, timeline = sjf(processes)

            elif selected == "Priority":
                result, timeline = priority_scheduling(processes)

            elif selected == "Round Robin":
                q = int(quantum_entry.get())
                result, timeline = round_robin(processes, q)

            elif selected == "SRTF":
                result, timeline = srtf(processes)

            elif selected == "Priority (Preemptive)":
                result, timeline = priority_preemptive(processes)

            elif selected == "MLQ":
                result, timeline = mlq(processes)

            elif selected == "MLFQ":
                result, timeline = mlfq(processes)

            else:
                raise ValueError("Invalid Algorithm Selected")

            # ================= CONTEXT SWITCH =================
            if cs > 0:
                timeline = apply_context_switch(timeline, cs)
                result = recompute_metrics(result, timeline)

            # ================= METRICS =================
            cpu_util, throughput = cpu_utilization(result, timeline)

            # ================= OUTPUT =================
            output.delete("1.0", tk.END)

            total_wt = 0
            total_tat = 0

            for p in result:
                output.insert(
                    tk.END,
                    f"P{p['id']}  CT={p['ct']}  WT={p['wt']}  TAT={p['tat']}\n"
                )
                total_wt += p['wt']
                total_tat += p['tat']

            n = len(result)

            if n > 0:
                output.insert(tk.END, f"\nAvg WT = {total_wt/n:.2f}")
                output.insert(tk.END, f"\nAvg TAT = {total_tat/n:.2f}")

            output.insert(tk.END, f"\nCPU Utilization = {cpu_util:.2f}%")
            output.insert(tk.END, f"\nThroughput = {throughput:.3f}")

            draw_gantt(gantt_canvas, timeline)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(center_wrapper, text="Run",
              bg="#4CAF50", fg="white", width=20, command=run).pack(pady=15)