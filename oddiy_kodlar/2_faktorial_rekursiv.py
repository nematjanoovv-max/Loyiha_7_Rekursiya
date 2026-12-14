# Faktorial - rekursiya (o'zini chaqirish uchun def shart)
def faktorial(n):
    if n <= 1:
        return 1
    return n * faktorial(n - 1)


n = int(input("n = "))
print("Natija:", faktorial(n))
