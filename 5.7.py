n, k, m = map(int, input().split())
if k < m:
    a = m - k - 1
else:
    a = n - k + m - 1
if k > m:
    b = k - m - 1
else:
    b = n - m + k - 1
if a < b:
    print(a)
else:
    print(b)