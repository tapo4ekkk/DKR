def counting_sort_for_radix(arr, exp):
    n = len(arr)
    output = [0] * n  # Выходной массив
    count = [0] * 10  # Массив подсчета для цифр от 0 до 9

    # Подсчитываем количество вхождений каждой цифры
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1

    # Преобразуем count[i], чтобы он содержал фактическую позицию цифры в output[]
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Строим выходной массив
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1

    # Копируем отсортированные по текущему разряду числа в исходный массив
    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    # Находим максимальное число, чтобы знать количество разрядов
    max_num = max(arr)

    # Итерируем по каждому разряду
    exp = 1
    while max_num // exp > 0:
        counting_sort_for_radix(arr, exp)
        exp *= 10

# Пример использования
data = [170, 45, 75, 90, 802, 24, 2, 66]
radix_sort(data)
print("Отсортированный массив:")
print(data)