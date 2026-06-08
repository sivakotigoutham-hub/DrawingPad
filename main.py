import tkinter as tk
from tkinter import colorchooser

# Main window
root = tk.Tk()
root.title("Drawing Pad")
root.geometry("900x600")

# Variables
brush_color = "black"
brush_size = 3

# Functions
def choose_color():
    global brush_color
    color = colorchooser.askcolor()[1]
    if color:
        brush_color = color

def change_brush_size(value):
    global brush_size
    brush_size = int(value)

def clear_canvas():
    canvas.delete("all")

def start_draw(event):
    canvas.old_x = event.x
    canvas.old_y = event.y

def draw(event):
    if hasattr(canvas, "old_x") and hasattr(canvas, "old_y"):
        canvas.create_line(
            canvas.old_x,
            canvas.old_y,
            event.x,
            event.y,
            fill=brush_color,
            width=brush_size,
            capstyle=tk.ROUND,
            smooth=True
        )

        canvas.old_x = event.x
        canvas.old_y = event.y

# Top Frame
top_frame = tk.Frame(root)
top_frame.pack(fill="x")

# Color Button
color_btn = tk.Button(
    top_frame,
    text="Choose Color",
    command=choose_color
)
color_btn.pack(side="left", padx=5)

# Clear Button
clear_btn = tk.Button(
    top_frame,
    text="Clear",
    command=clear_canvas
)
clear_btn.pack(side="left", padx=5)

# Brush Size Slider
size_slider = tk.Scale(
    top_frame,
    from_=1,
    to=20,
    orient="horizontal",
    label="Brush Size",
    command=change_brush_size
)
size_slider.set(3)
size_slider.pack(side="left", padx=10)

# Canvas
canvas = tk.Canvas(root, bg="white")
canvas.pack(fill="both", expand=True)

# Mouse Events
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)

root.mainloop()