a = int(input())
b = int(input())
c = int(input())
r = 1
if a == b:
    r += 1
if a == c:
    r += 1
if b == c:
    r += 1
print(r)