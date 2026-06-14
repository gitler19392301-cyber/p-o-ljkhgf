import tkinter as tk

WIDTH, HEIGHT = 800, 450
COLORS = ["#FF0000", "#FF7F00", "#FFFF00", "#00FF00", "#0000FF", "#4B0082", "#8B00FF"]

def draw_rainbow(canvas):
    center_x = WIDTH // 2
    bottom = HEIGHT - 20
    step = 30
    max_r = step * len(COLORS) + 20
    for i, color in enumerate(COLORS):
        r = max_r - i * step
        canvas.create_oval(center_x - r, bottom - 2 * r, center_x + r, bottom, fill=color, outline=color)
    # inner mask to create the semicircle effect
    inner_r = 20
    canvas.create_oval(center_x - inner_r, bottom - 2 * inner_r, center_x + inner_r, bottom, fill="white", outline="white")

def main():
    root = tk.Tk()
    root.title("Веселка")
    canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
    canvas.pack()
    draw_rainbow(canvas)
    canvas.create_text(WIDTH//2, 30, text="Веселка", font=("Arial", 20, "bold"))
    root.mainloop()

if __name__ == "__main__":
    main()
