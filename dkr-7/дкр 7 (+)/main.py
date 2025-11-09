import turtle
from sierpinski import sierpinski_carpet


def get_user_input():
    """Функция для получения параметров от пользователя."""
    print("Настройка параметров для ковра Серпинского")

    # Получаем размеры
    size = int(input("Введите размер ковра (например, 243): "))

    # Получаем глубину
    depth = int(input("Введите глубину рекурсии (например, 4): "))

    # Масштабирование
    scale_factor = float(input("Введите коэффициент масштабирования (например, 1.5): "))

    # Сдвиг по осям
    offset_x = int(input("Введите сдвиг по оси X (например, 50): "))
    offset_y = int(input("Введите сдвиг по оси Y (например, -50): "))

    return size, depth, scale_factor, offset_x, offset_y


def main():
    turtle.speed(0)
    turtle.bgcolor("white")
    turtle.color("black")

    # Получаем параметры от пользователя
    size, depth, scale_factor, offset_x, offset_y = get_user_input()

    # Масштабируем размер
    size *= scale_factor

    # Перемещаем фигуру
    sierpinski_carpet(offset_x - size // 2, offset_y + size // 2, size, depth)

    turtle.done()


main()
