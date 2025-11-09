def chess_moves(r1, c1, r2, c2):
    # Ладья
    if r1 == r2 or c1 == c2:
        rook_moves = 1
    else:
        rook_moves = 2

    # Слон
    if (r1 + c1) % 2 != (r2 + c2) % 2:
        bishop_moves = 0
    elif abs(r2 - r1) == abs(c2 - c1):
        bishop_moves = 1
    else:
        bishop_moves = 2

    # Король
    king_moves = max(abs(r2 - r1), abs(c2 - c1))

    return rook_moves, bishop_moves, king_moves


# Пример использования:
r1, c1, r2, c2 = map(int, input().split())
result = chess_moves(r1, c1, r2, c2)
print(' '.join(map(str, result)))