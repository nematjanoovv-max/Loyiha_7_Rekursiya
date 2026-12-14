"""Faktorial hisoblash: eng oddiy va tushunarli ko'rinish."""


def factorial_recursive(n):
    """n! ni rekursiya yordamida hisoblaydi."""
    if n < 0:
        raise ValueError("Manfiy son uchun faktorial hisoblanmaydi.")
    if n <= 1:                          # 1 yoki 0 bo'lsa to'xtaydi
        return 1
    return n * factorial_recursive(n - 1)  # o'zini kichik son bilan chaqiradi


def factorial_iterative(n):
    """n! ni oddiy for sikli bilan hisoblaydi."""
    if n < 0:
        raise ValueError("Manfiy son uchun faktorial hisoblanmaydi.")
    natija = 1                          # boshlang'ich qiymat
    for i in range(2, n + 1):           # 2 dan n gacha ko'paytiramiz
        natija = natija * i
    return natija


# --- Quyidagi funksiyalar faqat simulyatorda qadamlarni ko'rsatish uchun ---

def _stek_nusxasi(stek):
    nusxa = []
    for element in stek:
        nusxa.append(dict(element))
    return nusxa


def trace_factorial_recursive(n):
    """Simulyator uchun stek (Call Stack) qadamlarini yig'adi."""
    if n < 0 or n > 12:
        raise ValueError("Vizualizatsiya uchun n 0 dan 12 gacha bo'lishi kerak.")

    qadamlar = []
    stek = []

    def yech(k):
        stek.append({"n": k, "status": "kutmoqda", "result": None})
        qadamlar.append({
            "action": "call",
            "k": k,
            "line": 1 if k == n else 4,
            "message": f"factorial({k}) chaqirildi va stekka qo'shildi.",
            "stack": _stek_nusxasi(stek),
        })

        if k <= 1:
            stek[-1]["status"] = "tayanch"
            stek[-1]["result"] = 1
            qadamlar.append({
                "action": "base",
                "k": k,
                "value": 1,
                "line": 3,
                "message": f"Tayanch holat: {k}! = 1. Endi orqaga qaytamiz.",
                "stack": _stek_nusxasi(stek),
            })
            stek.pop()
            return 1

        oldin = yech(k - 1)
        qiymat = k * oldin
        stek[-1]["status"] = "hisoblandi"
        stek[-1]["result"] = qiymat
        qadamlar.append({
            "action": "return",
            "k": k,
            "value": qiymat,
            "line": 4,
            "message": f"factorial({k}) = {k} * {oldin} = {qiymat} qaytarildi.",
            "stack": _stek_nusxasi(stek),
        })
        stek.pop()
        return qiymat

    natija = yech(n)
    qadamlar.append({
        "action": "done",
        "k": n,
        "value": natija,
        "line": 4,
        "message": f"Tayyor! {n}! = {natija}. Stek bo'shadi.",
        "stack": [],
    })

    return {
        "n": n,
        "result": natija,
        "total_calls": n + 1 if n > 0 else 1,
        "steps": qadamlar,
    }


def trace_factorial_iterative(n):
    """Simulyator uchun iterativ sikl qadamlarini yig'adi."""
    if n < 0 or n > 12:
        raise ValueError("Vizualizatsiya uchun n 0 dan 12 gacha bo'lishi kerak.")

    natija = 1
    qadamlar = [{
        "step": 0,
        "i": None,
        "result": 1,
        "line": 2,
        "message": "Boshlang'ich qiymat: natija = 1",
    }]

    for i in range(2, n + 1):
        eski = natija
        natija = natija * i
        qadamlar.append({
            "step": i - 1,
            "i": i,
            "prev": eski,
            "result": natija,
            "line": 4,
            "message": f"i = {i}: natija = {eski} * {i} = {natija}",
        })

    return {
        "n": n,
        "result": natija,
        "iterations": max(0, n - 1),
        "steps": qadamlar,
    }
