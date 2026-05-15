import tkinter as tk

# --- Настройки игры ---
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
CELL_SIZE = 20
BG_COLOR = "black"
SNAKE_COLOR = "green"
FOOD_COLOR = "red"

# --- Классы ---
class Snake:
    def __init__(self, canvas):
        self.canvas = canvas
        # TODO: инициализация змейки
        pass

    def move(self):
        # TODO: движение змейки
        pass

    def draw(self):
        # TODO: отрисовка змейки
        pass

    def change_direction(self, event):
        # TODO: смена направления
        pass

class Food:
    def __init__(self, canvas):
        self.canvas = canvas
        # TODO: инициализация еды
        pass

    def spawn(self):
        # TODO: генерация еды в случайном месте
        pass

    def draw(self):
        # TODO: отрисовка еды
        pass

# --- Главное окно ---
root = tk.Tk()
root.title("Змейка")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=BG_COLOR)
canvas.pack()

snake = Snake(canvas)
food = Food(canvas)

# TODO: привязка клавиш и игровой цикл

root.mainloop()
