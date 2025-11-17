n = int(input("Введите число (1-100): "))
t = n % 10
p = n % 100
if t == 1 and p != 11:
    print(n, "попугай")
elif (t == 2 or t == 3 or t == 4) and not (12 <= p <= 14):
    print(n, "попугая")
else:
    print(n, "попугаев")