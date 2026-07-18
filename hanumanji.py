import os
import time
import turtle as tu
from svgpathtools import svg2paths2
from svg.path import parse_path
from tqdm import tqdm

# ============================================================
# Hanumanji Step-by-Step Sketch Making Project
# Fixed + Attractive DcodeVerse Version
#
# Run:
#   pip install -r requirements.txt
#   python hanumanji.py
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SVG_FILE = os.path.join(BASE_DIR, "hanumanji.svg")

# Speed controls
POINT_DELAY = 0.0012
PATH_DELAY = 0.010
UPDATE_EVERY_POINTS = 2

# Size controls
SCALE = 700
X_OFFSET = 350
Y_OFFSET = 350

BG_COLOR = "white"
GUIDE_COLOR = "#d9d9d9"
FINAL_COLOR = "black"
BRAND_PURPLE = "#7b2cff"


class HanumanjiSketch:
    def __init__(self, path, scale=SCALE, x_offset=X_OFFSET, y_offset=Y_OFFSET):
        self.path = path
        self.scale = scale
        self.x_offset = x_offset
        self.y_offset = y_offset

    def parse_size(self, value):
        value = str(value).lower().replace("px", "").strip()
        try:
            return int(float(value))
        except Exception:
            return 1000

    def load_svg(self):
        print("Loading SVG data...")

        if not os.path.exists(self.path):
            raise FileNotFoundError(f"SVG file not found: {self.path}")

        paths, attributes, svg_att = svg2paths2(self.path)

        self.height = self.parse_size(svg_att.get("height", "1000"))
        self.width = self.parse_size(svg_att.get("width", "1000"))

        if self.width <= 0:
            self.width = 1000
        if self.height <= 0:
            self.height = 1000

        coordinates = []

        for item in tqdm(attributes, desc="Reading paths"):
            if "d" not in item:
                continue

            path = parse_path(item["d"])
            segment_count = max(20, len(list(path)) * 10)
            points = []

            for i in range(segment_count + 1):
                try:
                    point = path.point(i / segment_count)
                    x = int((point.real / self.width) * self.scale) - self.x_offset
                    y = int((point.imag / self.height) * self.scale) - self.y_offset
                    points.append((x, -y))
                except Exception:
                    pass

            if len(points) > 1:
                coordinates.append(points)

        print("SVG loaded successfully.")
        return coordinates

    def setup_screen(self):
        screen = tu.Screen()
        screen.title("Hanumanji Python Sketch - DcodeVerse")
        screen.bgcolor(BG_COLOR)
        screen.setup(width=1.0, height=1.0)
        screen.tracer(0, 0)
        return screen

    def draw_branding(self, screen):
        brand = tu.Turtle()
        brand.hideturtle()
        brand.speed(0)
        brand.penup()

        brand.goto(0, 360)
        brand.color(FINAL_COLOR)
        brand.write("Hanumanji Python Sketch", align="center", font=("Arial", 26, "bold"))

        brand.goto(0, -365)
        brand.color(BRAND_PURPLE)
        brand.write("DcodeVerse", align="center", font=("Arial", 24, "bold"))

        brand.goto(0, -395)
        brand.color("#111111")
        brand.write("CODE • CREATE • CONQUER", align="center", font=("Arial", 12, "bold"))

        screen.update()

    def draw_loading(self, screen):
        loader = tu.Turtle()
        loader.hideturtle()
        loader.speed(0)
        loader.penup()

        for n in range(0, 101, 20):
            loader.clear()
            loader.goto(0, 0)
            loader.color(BRAND_PURPLE)
            loader.write(f"Loading Sketch... {n}%", align="center", font=("Arial", 18, "bold"))
            screen.update()
            time.sleep(0.12)

        loader.clear()
        screen.update()

    def draw_path_line_by_line(self, pen, screen, points):
        if len(points) < 2:
            return

        # soft pencil guide stroke
        pen.penup()
        pen.goto(points[0])
        pen.pendown()
        pen.color(GUIDE_COLOR)
        pen.pensize(3)

        for i, p in enumerate(points[1:], start=1):
            pen.goto(p)
            if i % UPDATE_EVERY_POINTS == 0:
                screen.update()
                time.sleep(POINT_DELAY)

        # clean final black stroke
        pen.penup()
        pen.goto(points[0])
        pen.pendown()
        pen.color(FINAL_COLOR)
        pen.pensize(1.4)

        for i, p in enumerate(points[1:], start=1):
            pen.goto(p)
            if i % UPDATE_EVERY_POINTS == 0:
                screen.update()
                time.sleep(POINT_DELAY / 2)

        pen.penup()
        screen.update()
        time.sleep(PATH_DELAY)

    def draw(self):
        paths = self.load_svg()
        screen = self.setup_screen()
        self.draw_branding(screen)
        self.draw_loading(screen)

        pen = tu.Turtle()
        pen.hideturtle()
        pen.speed(0)

        print("Starting step-by-step sketch making...")

        for path_points in paths:
            self.draw_path_line_by_line(pen, screen, path_points)

        done = tu.Turtle()
        done.hideturtle()
        done.penup()
        done.goto(0, -430)
        done.color("#111111")
        done.write('Comment "code" For Source Code', align="center", font=("Arial", 14, "bold"))

        screen.update()
        print("Hanumanji step-by-step sketch completed.")
        tu.done()


if __name__ == "__main__":
    sketch = HanumanjiSketch(SVG_FILE)
    sketch.draw()
