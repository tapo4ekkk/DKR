import turtle


def draw_square(x, y, size):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    for _ in range(4):
        turtle.forward(size)
        turtle.right(90)


def sierpinski_carpet(x, y, size, depth):
    if depth == 0:
        draw_square(x, y, size)
        return

    new_size = size / 3
    for i in range(3):
        for j in range(3):
            if i == 1 and j == 1:
                continue  # Пропускаем центральный квадрат
            sierpinski_carpet(x + i * new_size, y - j * new_size, new_size, depth - 1)


def main():
    turtle.speed(0)
    turtle.bgcolor("white")
    turtle.color("black")

    size = 243  # Размер ковра (должен быть кратен 3)
    depth = 4  # Глубина рекурсии
    sierpinski_carpet(-size // 2, size // 2, size, depth)

    turtle.done()

main()