p = int(input())
if p < 1000 or p > 9999:
    print("ERROR")
else:
    d1 = p // 1000
    d2 = (p // 100) % 10
    d3 = (p // 10) % 10
    d4 = p % 10
    if len({d1, d2, d3, d4}) != 4:
        print("ERROR")
    elif 1900 <= p <= 2050:
        print("ERROR")
    else:
        print("OK")