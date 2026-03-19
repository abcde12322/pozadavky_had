import tkinter as tk

CELL_COUNT = 15
CELL_SIZE = 30
CANVAS_SIZE = CELL_COUNT * CELL_SIZE


def create_playfield():
    root = tk.Tk()
    root.title('herni_pole')

    canvas = tk.Canvas(root, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="#051275")
    canvas.pack(padx=10, pady=10)

    line_color = "#154B04"
    for i in range(CELL_COUNT + 1):
        x = i * CELL_SIZE
        canvas.create_line(x, 0, x, CANVAS_SIZE, fill=line_color)
        y = i * CELL_SIZE
        canvas.create_line(0, y, CANVAS_SIZE, y, fill=line_color)

    for x in range(CELL_COUNT):
        for y in range(CELL_COUNT):
            x1 = x * CELL_SIZE + 1
            y1 = y * CELL_SIZE + 1
            x2 = x1 + CELL_SIZE - 2
            y2 = y1 + CELL_SIZE - 2
            canvas.create_rectangle(x1, y1, x2, y2, outline='', fill='')

    return root


if __name__ == '__main__':
    app = create_playfield()
    app.mainloop()
