# Xanoy minorasi - rekursiya (o'zini chaqirish uchun def shart)
def xanoy(n, A, C, B):
    if n == 1:
        print(A, "->", C)
        return
    xanoy(n - 1, A, B, C)
    print(A, "->", C)
    xanoy(n - 1, B, C, A)


n = int(input("Disklar soni: "))
xanoy(n, "A", "C", "B")
