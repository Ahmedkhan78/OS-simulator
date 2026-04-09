import tkinter as tk

def draw_gantt(canvas, timeline):
    canvas.delete("all")

    x = 20
    y = 50
    height = 40
    scale = 20

    for pid, start, end in timeline:
        width = (end - start) * scale

        canvas.create_rectangle(x, y, x + width, y + height, fill="skyblue")
        canvas.create_text(x + width/2, y + height/2, text=f"P{pid}")

        canvas.create_text(x, y + height + 10, text=str(start))

        x += width

    canvas.create_text(x, y + height + 10, text=str(timeline[-1][2]))