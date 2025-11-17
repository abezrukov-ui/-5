height = float(input("Введите рост (м): "))
weight = float(input("Введите массу тела (кг): "))

imt = weight / (height ** 2)
print("Ваш ИМТ:",imt)

if imt < 16:
    print("Выраженный дефицит массы тела")
elif imt < 18.5:
    print("Недостаточная масса тела")
elif imt < 25:
    print("Норма")
elif imt < 30:
    print("Избыточная масса тела")
elif imt < 35:
    print("Ожирение первой степени")
elif imt < 40:
    print("Ожирение второй степени")
else:
    print("Ожирение третьей степени")