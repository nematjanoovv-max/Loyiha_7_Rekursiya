# Fibonachchi - oddiy sikl (def siz)
n = int(input("n = "))
a = 0
b = 1
for i in range(n):
    yangi = a + b
    a = b
    b = yangi
print("Natija:", a)
