k = int(input())
for _ in range(k):
  n = int(input())
  res = n*4 + n*(n - 1) - n + 2
  print(f"{res}\n")