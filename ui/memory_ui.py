import tkinter as tk
from tkinter import ttk, messagebox

from utils.memory_data import fifo_data, lru_data, optimal_data
from algorithms.memory import fifo, lru, optimal


def open_memory_window(parent, go_back):
    for widget in parent.winfo_children():
        widget.destroy()

    win = parent

    default_font = ("Helvetica", 11)

    tk.Button(win, text="⬅ Back", font=default_font,
              bg="#888", fg="white", command=go_back).pack(anchor="w", padx=10, pady=5)
    tk.Label(win, text="Memory Management", font=("Arial", 18, "bold")).pack(pady=10)

    # ------------------ Algorithm ------------------
    algo = ttk.Combobox(win, values=["FIFO", "LRU", "Optimal"], state="readonly")
    algo.pack(pady=5)
    algo.current(0)

    # ------------------ Inputs ------------------
    tk.Label(win, text="Frame Size:").pack()
    frame_entry = tk.Entry(win)
    frame_entry.pack()

    tk.Label(win, text="Page Reference (space separated):").pack()
    page_entry = tk.Entry(win, width=50)
    page_entry.pack()

    output = tk.Text(win, height=6)
    output.pack(pady=10)

    table = tk.Text(win, height=12)
    table.pack()

    # ================== AUTO FILL ==================
    def fill_data(data):
        frame_entry.delete(0, tk.END)
        frame_entry.insert(0, data["frames"])

        page_entry.delete(0, tk.END)
        page_entry.insert(0, " ".join(map(str, data["pages"])))

    def on_algo_change(event):
        selected = algo.get()

        if selected == "FIFO":
            fill_data(fifo_data)
        elif selected == "LRU":
            fill_data(lru_data)
        elif selected == "Optimal":
            fill_data(optimal_data)

    algo.bind("<<ComboboxSelected>>", on_algo_change)

    # default load
    fill_data(fifo_data)

    # ------------------ RUN ------------------
    def run():
        try:
            frames = int(frame_entry.get())
            pages = list(map(int, page_entry.get().split()))

            if frames <= 0 or not pages:
                raise ValueError("Invalid input")

            selected = algo.get()

            if selected == "FIFO":
                faults, timeline, status = fifo(pages, frames)
            elif selected == "LRU":
                faults, timeline, status = lru(pages, frames)
            else:
                faults, timeline, status = optimal(pages, frames)

            hits = len(pages) - faults

            # ---------------- OUTPUT ----------------
            output.delete("1.0", tk.END)
            output.insert(tk.END, f"Page Faults: {faults}\n")
            output.insert(tk.END, f"Hits: {hits}\n")
            output.insert(tk.END, f"Hit Ratio: {hits/len(pages):.2f}\n")

            # ---------------- TABLE ----------------
            table.delete("1.0", tk.END)

            for i in range(len(pages)):
                table.insert(
                    tk.END,
                    f"{pages[i]} -> {timeline[i]} ({status[i]})\n"
                )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    tk.Button(win, text="Run",
              bg="#4CAF50", fg="white", width=20, command=run).pack(pady=10)