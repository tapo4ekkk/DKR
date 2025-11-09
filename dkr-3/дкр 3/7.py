def calculate_dissatisfaction(n, x, t):
    # Calculate the number of full overlaps each participant experiences
    full_overlaps = min(n - 1, t // x)
    # Sum of the first `full_overlaps` numbers
    full_dissatisfaction = full_overlaps * (n - full_overlaps) + full_overlaps * (full_overlaps - 1) // 2
    return full_dissatisfaction


def main():
    import sys
    input = sys.stdin.read
    data = input().strip().split()

    k = int(data[0])
    results = []

    index = 1
    for _ in range(k):
        n = int(data[index])
        x = int(data[index + 1])
        t = int(data[index + 2])
        index += 3

        dissatisfaction = calculate_dissatisfaction(n, x, t)
        results.append(dissatisfaction)

    for result in results:
        print(result)


main()