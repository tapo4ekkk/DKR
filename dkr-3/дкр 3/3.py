t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    total_splits = 0
    max_piece = 0
    for piece in a:
        if piece >= 2:
            total_splits += piece - 1  # Potential splits for pieces >= 2
        if piece > max_piece:
            max_piece = piece  # Find the largest piece to grow
    if max_piece >= 2:
        # Exclude splits from the largest piece
        total_splits -= (max_piece - 1)
    operations = (n - max_piece) + total_splits
    print(operations)