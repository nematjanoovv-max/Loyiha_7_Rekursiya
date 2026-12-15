"""Fibonachchi sonlari: eng oddiy va tushunarli ko'rinish."""


def fib_recursive(n):
    """n-chi Fibonachchi sonini oddiy rekursiya bilan topadi."""
    if n < 0:
        raise ValueError("Manfiy son uchun Fibonachchi hisoblanmaydi.")
    if n <= 1:                          # tayanch holat: F(0)=0, F(1)=1
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_iterative(n):
    """n-chi Fibonachchi sonini oddiy sikl bilan (takrorlamasdan) topadi."""
    if n < 0:
        raise ValueError("Manfiy son uchun Fibonachchi hisoblanmaydi.")
    a = 0                               # F(0)
    b = 1                               # F(1)
    for i in range(n):
        yangi = a + b                   # keyingi sonni topamiz
        a = b
        b = yangi
    return a


# --- Quyidagi funksiyalar taqqoslash va simulyator uchun ---

def fib_recursive_with_count(n):
    """n-chi Fibonachchi soni va necha marta chaqirilganini sanaydi."""
    if n < 0:
        raise ValueError("Manfiy son uchun Fibonachchi hisoblanmaydi.")

    sanoq = [0]

    def hisobla(k):
        sanoq[0] += 1
        if k <= 1:
            return k
        return hisobla(k - 1) + hisobla(k - 2)

    return hisobla(n), sanoq[0]


def trace_fib_tree(n):
    """Simulyator uchun rekursiya daraxti va takrorlanishlar sonini tuzadi."""
    if n < 0 or n > 10:
        raise ValueError("Daraxt uchun n 0 dan 10 gacha bo'lishi kerak.")

    tugunlar = []
    sanoq = {}

    def qur(k, ota_id, chuqurlik):
        tugun_id = len(tugunlar)
        sanoq[k] = sanoq.get(k, 0) + 1

        tugun = {
            "id": tugun_id,
            "k": k,
            "parent_id": ota_id,
            "depth": chuqurlik,
            "children": [],
            "value": None,
            "line": 3 if k <= 1 else 4,
        }
        tugunlar.append(tugun)

        if k <= 1:
            tugun["value"] = k
            return tugun_id

        chap_id = qur(k - 1, tugun_id, chuqurlik + 1)
        ong_id = qur(k - 2, tugun_id, chuqurlik + 1)
        tugun["children"] = [chap_id, ong_id]
        tugun["value"] = tugunlar[chap_id]["value"] + tugunlar[ong_id]["value"]
        return tugun_id

    bosh_id = qur(n, None, 0)
    for tugun in tugunlar:
        tugun["repeat_total"] = sanoq[tugun["k"]]

    takrorlar = []
    counts_dict = {}
    for k in sorted(sanoq.keys(), reverse=True):
        counts_dict[str(k)] = sanoq[k]
        if sanoq[k] > 1:
            takrorlar.append({"k": k, "count": sanoq[k]})

    return {
        "n": n,
        "result": tugunlar[bosh_id]["value"],
        "total_calls": len(tugunlar),
        "nodes": tugunlar,
        "counts": counts_dict,
        "repeated_summary": takrorlar,
    }


def trace_fib_iterative(n):
    """Simulyator uchun iterativ Fibonachchi qadamlarini (a, b, yangi) yig'adi."""
    if n < 0 or n > 30:
        raise ValueError("Vizualizatsiya uchun n 0 dan 30 gacha bo'lishi kerak.")

    a = 0
    b = 1
    ketma_ketlik = [0]
    qadamlar = [{
        "step": 0,
        "i": None,
        "a": a,
        "b": b,
        "yangi": None,
        "next_a": a,
        "next_b": b,
        "current": 0,
        "message": "Boshlanishi: a = 0, b = 1",
    }]

    for i in range(n):
        yangi = a + b
        keyingi_a = b
        keyingi_b = yangi
        qadamlar.append({
            "step": i + 1,
            "i": i,
            "a": a,
            "b": b,
            "yangi": yangi,
            "next_a": keyingi_a,
            "next_b": keyingi_b,
            "current": keyingi_a,
            "message": f"{i + 1}-qadam: {a} + {b} = {yangi}  →  a={keyingi_a}, b={keyingi_b}",
        })
        ketma_ketlik.append(keyingi_a)
        a = keyingi_a
        b = keyingi_b

    return {
        "n": n,
        "result": a,
        "total_steps": n,
        "sequence": ketma_ketlik,
        "steps": qadamlar,
    }
