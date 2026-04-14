def draw_gantt(canvas, timeline):
    canvas.delete("all")

    x = 20
    y = 50
    height = 40
    scale = 20

    if not timeline:
        return

    for pid, start, end in timeline:
        width = max((end - start) * scale, 2)

        # ================= LABEL =================
        if pid == "IDLE":
            label = "IDLE"
            color = "gray"
        elif pid == "CS":
            label = "CS"
            color = "orange"
        else:
            label = f"P{pid}"
            color = "skyblue"

        # ================= RECT =================
        canvas.create_rectangle(
            x, y,
            x + width, y + height,
            fill=color,
            outline="black"
        )

        canvas.create_text(
            x + width / 2,
            y + height / 2,
            text=label,
            font=("Arial", 10, "bold")
        )

        # ================= START TIME =================
        canvas.create_text(
            x,
            y + height + 10,
            text=str(start),
            font=("Arial", 9)
        )

        x += width

    # ================= END TIME =================
    canvas.create_text(
        x,
        y + height + 10,
        text=str(timeline[-1][2]),
        font=("Arial", 9)
    )
    canvas.config(scrollregion=canvas.bbox("all"))