import tkinter as tk
from tkinter import filedialog, messagebox
import math
import os
from PIL import Image, ImageDraw, ImageTk

class RasterizationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Лабораторная работа №3 - Вариант 5 (Пацифик)")
        self.root.geometry("1000x850")
        
        # Словарь для хранения готовых изображений в формате PIL
        self.images = {}

        # --- Создание виджетов ---
        self.create_widgets()

    def create_widgets(self):
        # --- Фрейм для ввода данных ---
        input_frame = tk.Frame(self.root, pady=10)
        input_frame.pack(fill=tk.X)

        tk.Label(input_frame, text="Центр X:").pack(side=tk.LEFT, padx=5)
        self.center_x_var = tk.StringVar(value="200")
        tk.Entry(input_frame, textvariable=self.center_x_var, width=10).pack(side=tk.LEFT)

        tk.Label(input_frame, text="Центр Y:").pack(side=tk.LEFT, padx=5)
        self.center_y_var = tk.StringVar(value="200")
        tk.Entry(input_frame, textvariable=self.center_y_var, width=10).pack(side=tk.LEFT)

        tk.Label(input_frame, text="Радиус:").pack(side=tk.LEFT, padx=5)
        self.radius_var = tk.StringVar(value="150")
        tk.Entry(input_frame, textvariable=self.radius_var, width=10).pack(side=tk.LEFT)

        build_btn = tk.Button(input_frame, text="Построить", command=self.draw_pacifik)
        build_btn.pack(side=tk.LEFT, padx=20)
        
        save_btn = tk.Button(input_frame, text="Сохранить результаты", command=self.save_images)
        save_btn.pack(side=tk.LEFT, padx=5)

        # --- Фрейм для холстов ---
        canvas_frame = tk.Frame(self.root)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.canvases = {}
        algorithm_names = {
            "dda": "Алгоритм ЦДА",
            "bresenham": "Алгоритм Брезенхема",
            "int_bresenham": "Целочисленный Брезенхем",
            "builtin": "Встроенные средства"
        }

        for i, (algo_key, algo_name) in enumerate(algorithm_names.items()):
            frame = tk.LabelFrame(canvas_frame, text=algo_name, padx=5, pady=5)
            frame.grid(row=i // 2, column=i % 2, padx=5, pady=5, sticky="nsew")
            canvas_frame.grid_rowconfigure(i // 2, weight=1)
            canvas_frame.grid_columnconfigure(i % 2, weight=1)
            
            canvas = tk.Canvas(frame, bg='white')
            canvas.pack(fill=tk.BOTH, expand=True)
            self.canvases[algo_key] = canvas

    # --- Алгоритмы растеризации (теперь рисуют на объекте ImageDraw) ---

    def dda_algorithm(self, draw, x1, y1, x2, y2, color="black"):
        dx = x2 - x1
        dy = y2 - y1
        steps = max(abs(dx), abs(dy))
        if steps == 0:
            draw.point((x1, y1), fill=color)
            return

        x_increment = dx / steps
        y_increment = dy / steps
        x, y = x1, y1

        for _ in range(int(steps) + 1):
            draw.point((round(x), round(y)), fill=color)
            x += x_increment
            y += y_increment

    def integer_bresenham_algorithm(self, draw, x1, y1, x2, y2, color="black"):
        x1, y1, x2, y2 = int(round(x1)), int(round(y1)), int(round(x2)), int(round(y2))
        dx = abs(x2 - x1)
        dy = abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx - dy
        
        while True:
            draw.point((x1, y1), fill=color)
            if x1 == x2 and y1 == y2:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x1 += sx
            if e2 < dx:
                err += dx