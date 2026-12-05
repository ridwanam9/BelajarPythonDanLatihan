n, q = map(int, input().split())
mcrr = []
for _ in range(n):
    m, c = map(int, input().split())
    mcrr.append([m,c])

for _ in range(q):
    a, b, j = map(int, input().split())
    
    if a == 1:
        mcrr.append([b,j])
    else:
        max_sat = 0
        for x in mcrr:
            d = b*x[0] + j*x[1]
            if d > max_sat:
                max_sat = d

        print(max_sat)
