def min_jumps(n, d, s):
    position = 0
    jumps = 0

    while position < n - 1:
        next_position = position
        for i in range(1, d + 1):
            if position + i < n and s[position + i] == '1':
                next_position = position + i

        if next_position == position:
            return -1

        position = next_position
        jumps += 1

    return jumps


# Чтение данных
n, d = map(int, input().split())
s = input().strip()

# Вывод результата
print(min_jumps(n, d, s))