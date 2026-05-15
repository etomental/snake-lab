import tkinter as tk
import random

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
        return self.body.pop()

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
    def __init__(self, canvas, snake_body):
        self.canvas = canvas
        self.snake_body = snake_body
        self.position = (0, 0)
        self.spawn()

    def spawn(self):
        cols = WINDOW_WIDTH // CELL_SIZE
        rows = WINDOW_HEIGHT // CELL_SIZE
        while True:
            x = random.randint(0, cols - 1)
            y = random.randint(0, rows - 1)
            if (x, y) not in self.snake_body:
                self.position = (x, y)
                break

    def draw(self):
        self.canvas.delete("food")
        x, y = self.position
        x1 = x * CELL_SIZE
        y1 = y * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        self.canvas.create_oval(x1, y1, x2, y2, fill=FOOD_COLOR, tag="food")

# --- Главное окно ---
root = tk.Tk()
root.title("Змейка")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=BG_COLOR)
canvas.pack()

snake = Snake(canvas)
food = Food(canvas, snake.body)

score = 0
score_label = tk.Label(root, text="Score: 0", font=("Arial", 14))
score_label.pack()

cols = WINDOW_WIDTH // CELL_SIZE
rows = WINDOW_HEIGHT // CELL_SIZE

def game_loop():
    global score
    removed_tail = snake.move()
    head = snake.body[0]

    # Коллизии со стенами или собственным хвостом
    if head[0] < 0 or head[0] >= cols or head[1] < 0 or head[1] >= rows or head in snake.body[1:]:
        canvas.create_text(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2,
                           text="GAME OVER", fill="white", font=("Arial", 30))
        return

    # Поедание еды
    if head == food.position:
        score += 1
        score_label.config(text=f"Score: {score}")
        snake.body.append(removed_tail)
        food.spawn()

    snake.draw()
    food.draw()
    root.after(150, game_loop)

root.bind("<KeyPress>", snake.change_direction)
snake.draw()
food.draw()
game_loop()
root.mainloop()
