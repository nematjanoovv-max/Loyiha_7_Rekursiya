# Xanoy minorasi (oddiy sikl)
n = int(input("Disklar soni: "))
u = {"A": list(range(n, 0, -1)), "B": [], "C": []}

if n % 2 == 0:
    tartib = [("A", "B"), ("A", "C"), ("B", "C")]
else:
    tartib = [("A", "C"), ("A", "B"), ("B", "C")]

for q in range(2**n - 1):
    a, b = tartib[q % 3]
    if len(u[b]) == 0 or (len(u[a]) > 0 and u[a][-1] < u[b][-1]):
        u[b].append(u[a].pop())
        print(a, "dan", b, "ga")
    else:
        u[a].append(u[b].pop())
        print(b, "dan", a, "ga")
