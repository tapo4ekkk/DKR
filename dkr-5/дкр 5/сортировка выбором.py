def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        # Предполагаем, что первый элемент несортированной части является минимальным
        min_index = i
        for j in range(i + 1, n):
            # Находим индекс минимального элемента в несортированной части
            if arr[j] < arr[min_index]:
                min_index = j
        # Меняем местами найденный минимальный элемент с первым элементом несортированной части
        arr[i], arr[min_index] = arr[min_index], arr[i]

# Пример использования
data = [64, 25, 12, 22, 11]
selection_sort(data)
print("Отсортированный массив:")
print(data)