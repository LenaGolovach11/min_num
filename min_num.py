print("Эта программа выводит наименьшую цифру введенного 4х-значного числа")
print()
print("Введите 4х-значное число")
print()

num = int(input())
print()

a = num % 10
b = (num // 10) % 10
c = (num // 100) % 10
d = num // 1000

ab = b
cd = d

if a < b:
    ab = a

if c < d:
    cd = c

if ab < cd:
    print("Наименьшая цифра -", ab)
else:
    print("Наименьшая цифра -", cd)
