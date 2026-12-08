t = int(input())
for _ in range(t):
    n = int(input())
    if n <= 3:
        print(-1)
    else:
        arr = [x for x in range(1, n+1)]
        arr.pop(0)
        arr.insert(0, 4)
        arr.pop(3)
        arr.insert(3, 1)

        print(*arr)

    

