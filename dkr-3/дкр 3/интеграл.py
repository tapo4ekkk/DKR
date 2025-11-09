fff=0
a = int(input()) #нижняя граница
b = int(input()) #верхняя граница
n = int(input()) #шаг
h = (b-a) / n #длина 1 стороны
x = a + h / 2 #длина 2 стороны
def qte():
    return 2*x**3+(1)*x**2+(-5)*x+(6)
for i in range(n):
    fff+=h*qte()
    x+=h
print(fff)