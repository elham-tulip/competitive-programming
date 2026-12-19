n = int(input())
a = 0
b = 0

for _ in range(n):
    p, m = map(int, input().split())

    if p > m:
        a += 1
    elif p < m:
        b += 1

if a > b:
    print("Mishka")
elif a < b:
    print("Chris")
else:
    print("Friendship is magic!^^")