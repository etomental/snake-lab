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
        self.body = [(5, 5), (4, 5), (3, 5)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)

    def move(self):
        self.direction = self.next_direction
        head_x, head_y = self.body[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        self.body.insert(0, new_head)
        self.body.pop()

    def draw(self):
        self.canvas.delete("snake")
        for x, y in self.body:
            x1 = x * CELL_SIZE
            y1 = y * CELL_SIZE
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=SNAKE_COLOR, tag="snake")

    def change_direction(self, event):
        if event.keysym == "Up" and self.direction != (0, 1):
            self.next_direction = (0, -1)
        elif event.keysym == "Down" and self.direction != (0, -1):
            self.next_direction = (0, 1)
        elif event.keysym == "Left" and self.direction != (1, 0):
            self.next_direction = (-1, 0)
        elif event.keysym == "Right" and self.direction != (-1, 0):
            self.next_direction = (1, 0)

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

def game_loop():
    snake.move()
    snake.draw()
    root.after(150, game_loop)

root.bind("<KeyPress>", snake.change_direction)
snake.draw()
game_loop()
root.mainloop()
