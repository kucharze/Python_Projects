import random
import tkinter as tk
from datetime import datetime


class SnowClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Winter Clock Background")

        # Fullscreen borderless window
        self.root.attributes("-fullscreen", True)
        # Keep it behind other windows on Windows/Linux
        self.root.lower()

        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()

        # Canvas for drawing the background, snow, tree, and clock
        self.canvas = tk.Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg="#0b132b",  # Deep winter night blue
            highlightthickness=0,
        )
        self.canvas.pack(fill="both", expand=True)

        # Draw subtle winter hills and a minimalist Christmas tree
        self.draw_scene()

        # Create snowflakes
        self.snow_chars = ["❅", "❆", "❄", "*"]
        self.snowflakes = []
        for _ in range(90):
            x = random.randint(0, self.width)
            y = random.randint(0, self.height)
            size = random.randint(10, 24)
            speed_y = random.uniform(1.0, 3.0)
            drift_x = random.uniform(-0.5, 0.5)
            char = random.choice(self.snow_chars)
            color = random.choice(["#ffffff", "#e0fbfc", "#cbd5e1"])
            item = self.canvas.create_text(
                x, y, text=char, fill=color, font=("Arial", size)
            )
            self.snowflakes.append([item, speed_y, drift_x])

        # Create clock and date text
        self.time_text = self.canvas.create_text(
            self.width // 2,
            self.height // 2 - 40,
            text="",
            fill="#ffffff",
            font=("Helvetica", 72, "bold"),
        )
        self.date_text = self.canvas.create_text(
            self.width // 2,
            self.height // 2 + 30,
            text="",
            fill="#94a3b8",
            font=("Helvetica", 22),
        )
        self.hint_text = self.canvas.create_text(
            self.width // 2,
            self.height - 25,
            text="Press ESC to exit",
            fill="#475569",
            font=("Helvetica", 10),
        )

        # Key binding to exit
        self.root.bind("<Escape>", lambda e: self.root.destroy())

        # Start animation loops
        self.update_clock()
        self.animate_snow()

    def draw_scene(self):
        # Snowy ground curve
        self.canvas.create_oval(
            -self.width * 0.2,
            self.height * 0.78,
            self.width * 1.2,
            self.height * 1.2,
            fill="#1c2541",
            outline="",
        )

        # Minimalist Christmas tree on the right side
        cx = int(self.width * 0.82)
        base_y = int(self.height * 0.85)
        self.canvas.create_rectangle(
            cx - 12, base_y, cx + 12, base_y + 35, fill="#5c4033", outline=""
        )
        tiers = [
            (95, 70, 0),
            (75, 65, 55),
            (55, 60, 105),
            (35, 55, 150),
        ]
        for half_w, h, offset_y in tiers:
            y = base_y - offset_y
            self.canvas.create_polygon(
                cx, y - h,
                cx - half_w, y,
                cx + half_w, y,
                fill="#1b4332",
                outline="",
            )
        # Star on top
        self.canvas.create_text(
            cx, base_y - 210, text="★", fill="#facc15", font=("Arial", 28)
        )

    def update_clock(self):
        now = datetime.now()
        self.canvas.itemconfig(self.time_text, text=now.strftime("%H:%M:%S"))
        self.canvas.itemconfig(self.date_text, text=now.strftime("%A, %B %d, %Y"))
        self.root.after(1000, self.update_clock)

    def animate_snow(self):
        for flake in self.snowflakes:
            item, speed_y, drift_x = flake
            self.canvas.move(item, drift_x, speed_y)
            x, y = self.canvas.coords(item)
            if y > self.height + 20:
                self.canvas.coords(item, random.randint(0, self.width), -20)
            elif x < -20:
                self.canvas.coords(item, self.width + 20, y)
            elif x > self.width + 20:
                self.canvas.coords(item, -20, y)

        self.root.after(30, self.animate_snow)


if __name__ == "__main__":
    root = tk.Tk()
    app = SnowClockApp(root)
    root.mainloop()