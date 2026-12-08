t = int(input())
for _ in range(t):
    n = int(input())

    left = 1
    right = n - 1
    max_value = 0
    while left <= n//2 and right >= n//2:
        d = left*right
        if d > max_value:
            max_value = d
        left += 1
        right -= 1

    print(max_value)

