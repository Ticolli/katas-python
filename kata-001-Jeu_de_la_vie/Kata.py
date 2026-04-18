#Sunburst Yellow 255 235 85 et Obidian Purple 60 25 80
import tkinter as tk
import random

# Jeu de la vie logic — testable sans tkinter
def count_live_neighbors(grid, row, col):
    count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if (i == 0 and j == 0):
                continue
            r, c = row + i, col + j
            if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
                count += grid[r][c]
    return count

def next_generation(grid):
    rows = len(grid)
    cols = len(grid[0])
    new_grid = [[0 for _ in range(cols)] for _ in range(rows)]
    for row in range(rows):
        for col in range(cols):
            live_neighbors = count_live_neighbors(grid, row, col)
            if grid[row][col] == 1:
                if live_neighbors < 2 or live_neighbors > 3:
                    new_grid[row][col] = 0
                else:
                    new_grid[row][col] = 1
            else:
                if live_neighbors == 3:
                    new_grid[row][col] = 1
    return new_grid

if __name__ == "__main__":

    # Initialize window
    root = tk.Tk()
    root.title("Jeu de la Vie")
    root.geometry("800x660")
    root.resizable(False, False)

    # Initialize canvas
    canvas = tk.Canvas(root, width=800, height=600, bg="#FFEB55")
    canvas.pack(side=tk.TOP)

    # Initialize bottom bar
    bottom_bar = tk.Frame(root, bg="#3C1950", height=60)
    bottom_bar.pack(side=tk.BOTTOM, fill=tk.X)

    # Initialize grid
    grid_size = 20
    grid = [[0 for _ in range(40)] for _ in range(30)]
    for i in range(0, 800, 20):
        canvas.create_line(i, 0, i, 600, fill="#000000")
    for i in range(0, 600, 20):
        canvas.create_line(0, i, 800, i, fill="#000000")

    # Predefined patterns
    patterns = {
        "Glider": [(0,1),(1,2),(2,0),(2,1),(2,2)],
        "Blinker": [(0,0),(0,1),(0,2)],
        "Block": [(0,0),(0,1),(1,0),(1,1)],
        "Toad": [(0,1),(0,2),(0,3),(1,0),(1,1),(1,2)],
        "Beacon": [(0,0),(0,1),(1,0),(1,1),(2,2),(2,3),(3,2),(3,3)],
        "Pulsar": [(0,2),(0,3),(0,4),(0,8),(0,9),(0,10),(2,0),(2,5),(2,7),(2,12),(3,0),(3,5),(3,7),(3,12),(4,0),(4,5),(4,7),(4,12),(5,2),(5,3),(5,4),(5,8),(5,9),(5,10),(7,2),(7,3),(7,4),(7,8),(7,9),(7,10),(8,0),(8,5),(8,7),(8,12),(9,0),(9,5),(9,7),(9,12),(10,0),(10,5),(10,7),(10,12),(12,2),(12,3),(12,4),(12,8),(12,9),(12,10)],
        "Pentadecathlon": [(0,0),(1,0),(2,-1),(2,1),(3,0),(4,0),(5,0),(6,0),(7,-1),(7,1),(8,0),(9,0)]
    }

    # Grid functions
    def draw_grid(event=None):
        global grid_size, grid
        grid_size = size_var.get()
        cols = 800 // grid_size
        rows = 600 // grid_size
        if len(grid) != rows or len(grid[0]) != cols:
            grid = [[0 for _ in range(cols)] for _ in range(rows)]
        canvas.delete("all")
        for i in range(0, 800, grid_size):
            canvas.create_line(i, 0, i, 600, fill="#000000")
        for i in range(0, 600, grid_size):
            canvas.create_line(0, i, 800, i, fill="#000000")
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    canvas.create_rectangle(
                        col * grid_size, row * grid_size,
                        (col + 1) * grid_size, (row + 1) * grid_size,
                        fill="#3C1950", outline="#000000"
                    )

    def apply_pattern():
        global grid
        pattern_name = pattern_var.get()
        if pattern_name not in patterns:
            return
        cols = 800 // grid_size
        rows = 600 // grid_size
        grid = [[0 for _ in range(cols)] for _ in range(rows)]
        center_row = rows // 2
        center_col = cols // 2
        for (r, c) in patterns[pattern_name]:
            nr, nc = center_row + r, center_col + c
            if 0 <= nr < rows and 0 <= nc < cols:
                grid[nr][nc] = 1
        draw_grid()

    # Simulation control
    after_id = None

    def get_speed():
        speeds = {"x0.5": 1000, "x1": 500, "x2": 250, "x4": 125, "x8": 62}
        return speeds[speed_var.get()]

    def run_simulation():
        global grid, after_id
        grid = next_generation(grid)
        draw_grid()
        after_id = root.after(get_speed(), run_simulation)

    def stop_simulation():
        global after_id
        if after_id is not None:
            root.after_cancel(after_id)
            after_id = None

    def reset_grid():
        global grid
        cols = 800 // grid_size
        rows = 600 // grid_size
        grid = [[0 for _ in range(cols)] for _ in range(rows)]
        draw_grid()

    def random_grid():
        global grid
        cols = 800 // grid_size
        rows = 600 // grid_size
        grid = [[random.choice([0, 1]) for _ in range(cols)] for _ in range(rows)]
        draw_grid()

    # Cell interaction
    def on_click(event):
        col = event.x // grid_size
        row = event.y // grid_size
        if grid[row][col] == 0:
            grid[row][col] = 1
            canvas.create_rectangle(
                col * grid_size, row * grid_size,
                (col + 1) * grid_size, (row + 1) * grid_size,
                fill="#3C1950", outline="#000000", tags=f"cell_{row}_{col}"
            )
        else:
            grid[row][col] = 0
            canvas.delete(f"cell_{row}_{col}")

    def on_hover(event):
        col = event.x // grid_size
        row = event.y // grid_size
        canvas.delete("hover")
        if grid[row][col] == 0:
            canvas.create_rectangle(
                col * grid_size, row * grid_size,
                (col + 1) * grid_size, (row + 1) * grid_size,
                fill="#E6D24A", outline="#000000", tags="hover"
            )
        else:
            canvas.create_rectangle(
                col * grid_size, row * grid_size,
                (col + 1) * grid_size, (row + 1) * grid_size,
                fill="#5A2070", outline="#000000", tags="hover"
            )

    canvas.bind("<Motion>", on_hover)
    canvas.bind("<Button-1>", on_click)

    # Buttons
    btn_reset = tk.Button(bottom_bar, text="Reset", bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    btn_reset.pack(side=tk.LEFT, padx=5, pady=10)

    btn_start = tk.Button(bottom_bar, text="Start", bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    btn_start.pack(side=tk.LEFT, padx=5, pady=10)

    btn_pause = tk.Button(bottom_bar, text="Pause", bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    btn_pause.pack(side=tk.LEFT, padx=5, pady=10)

    btn_random = tk.Button(bottom_bar, text="Random", bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    btn_random.pack(side=tk.LEFT, padx=5, pady=10)

    # Speed menu
    speed_var = tk.StringVar(root)
    speed_var.set("x1")
    speed_menu = tk.OptionMenu(bottom_bar, speed_var, "x0.5", "x1", "x2", "x4", "x8")
    speed_menu.config(bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    speed_menu["menu"].config(bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    speed_menu.pack(side=tk.LEFT, padx=5, pady=10)

    # Pattern menu
    pattern_var = tk.StringVar(root)
    pattern_var.set("Pattern")
    pattern_menu = tk.OptionMenu(bottom_bar, pattern_var, "Glider", "Blinker", "Block", "Toad", "Beacon", "Pulsar", "Pentadecathlon")
    pattern_menu.config(bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    pattern_menu["menu"].config(bg="#FFEB55", fg="#3C1950", font=("Comic Sans MS", 14, "bold"))
    pattern_menu.pack(side=tk.LEFT, padx=5, pady=10)

    # Size slider
    size_var = tk.IntVar(root)
    size_var.set(20)
    size_slider = tk.Scale(bottom_bar, from_=10, to=40, orient=tk.HORIZONTAL, variable=size_var, bg="#3C1950", fg="#FFEB55", font=("Comic Sans MS", 10, "bold"), highlightbackground="#3C1950", troughcolor="#FFEB55", command=draw_grid)
    size_slider.pack(side=tk.LEFT, padx=5, pady=5)

    # Assign commands
    btn_start.config(command=run_simulation)
    btn_pause.config(command=stop_simulation)
    btn_reset.config(command=reset_grid)
    btn_random.config(command=random_grid)
    pattern_var.trace("w", lambda *args: apply_pattern())

    root.mainloop()