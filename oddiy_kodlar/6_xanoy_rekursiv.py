# Xanoy minorasi (rekursiya)
def xanoy(n, A, C, B):
    if n == 1:
        print("Disk 1 ni", A, "dan", C, "ga ko'chir")
        return
    xanoy(n - 1, A, B, C)
    print("Disk", n, "ni", A, "dan", C, "ga ko'chir")
    xanoy(n - 1, B, C, A)


n = int(input("Disklar soni: "))
xanoy(n, "A", "C", "B")
