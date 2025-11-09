import turtle

def draw_square(x, y, size):
    """Рисует квадрат с левым верхним углом в (x, y) и стороной size."""
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    for _ in range(4):
        turtle.forward(size)
        turtle.right(90)

def sierpinski_carpet(x, y, size, depth):
    """Рекурсивно рисует ковер Серпинского."""
    if depth == 0:
        draw_square(x, y, size)
        return

    new_size = size / 3
    for i in range(3):
        for j in range(3):
            if i == 1 and j == 1:
                continue  # Пропускаем центральный квадрат
            sierpinski_carpet(x + i * new_size, y - j * new_size, new_size, depth - 1)
