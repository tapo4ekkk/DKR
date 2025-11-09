def min_moves_to_valid_sequence(n, s):
    balance = 0
    min_balance = 0

    for char in s:
        if char == '(':
            balance += 1
        else:
            balance -= 1

        # Update the minimum balance found
        min_balance = min(min_balance, balance)

    # To correct the imbalance, we need this many moves
    return -min_balance


# Read input
t = int(input())
results = []
for _ in range(t):
    n = int(input())
    s = input().strip()
    result = min_moves_to_valid_sequence(n, s)
    results.append(result)

# Output results
for res in results:
    print(res)