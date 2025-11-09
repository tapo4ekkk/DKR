t = int(input())
for _ in range(t):
    a_str, b_str = input().split()
    a = int(a_str)
    b = int(b_str)
    total_people = a + b
    total_teams = total_people // 4
    max_teams = min(total_teams, a, b)
    print(max_teams)