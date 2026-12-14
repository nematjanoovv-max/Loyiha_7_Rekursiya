"""Xanoy minorasi: eng oddiy va tushunarli ko'rinish."""


def hanoi_recursive(n, source="A", target="C", auxiliary="B"):
    """Disklarni rekursiya bilan source dan target ga ko'chiradi."""
    if n < 1:
        raise ValueError("Disklar soni kamida 1 bo'lishi kerak.")

    harakatlar = []

    def kochir(disklar, dan, ga, yordamchi):
        if disklar == 1:                    # 1 ta diskni darhol ko'chiramiz
            harakatlar.append({"disk": 1, "from": dan, "to": ga})
            return
        kochir(disklar - 1, dan, yordamchi, ga)   # tepasini yordamchiga olamiz
        harakatlar.append({"disk": disklar, "from": dan, "to": ga})
        kochir(disklar - 1, yordamchi, ga, dan)   # yordamchidagini maqsadga olamiz

    kochir(n, source, target, auxiliary)
    return harakatlar


def hanoi_iterative(n, source="A", target="C", auxiliary="B"):
    """Disklarni sikl (iteratsiya) bilan ko'chiradi."""
    if n < 1:
        raise ValueError("Disklar soni kamida 1 bo'lishi kerak.")

    ustunlar = {
        source: list(range(n, 0, -1)),
        auxiliary: [],
        target: [],
    }

    # Juft disklar uchun B ustuni, toq disklar uchun C ustuni birinchi keladi
    if n % 2 == 0:
        juftlar = [(source, auxiliary), (source, target), (auxiliary, target)]
    else:
        juftlar = [(source, target), (source, auxiliary), (auxiliary, target)]

    harakatlar = []
    jami_qadam = (2 ** n) - 1

    for qadam in range(jami_qadam):
        u1, u2 = juftlar[qadam % 3]
        disk1 = ustunlar[u1][-1] if ustunlar[u1] else None
        disk2 = ustunlar[u2][-1] if ustunlar[u2] else None

        # Kichik diskni bo'sh yoki kattaroq disk ustiga qo'yamiz
        if disk1 is not None and (disk2 is None or disk1 < disk2):
            olingan = ustunlar[u1].pop()
            ustunlar[u2].append(olingan)
            harakatlar.append({"disk": olingan, "from": u1, "to": u2})
        else:
            olingan = ustunlar[u2].pop()
            ustunlar[u1].append(olingan)
            harakatlar.append({"disk": olingan, "from": u2, "to": u1})

    return harakatlar


# --- Quyidagi funksiya simulyatorda har bir qadamni chizish uchun ---

def _ustun_nusxasi(ustunlar):
    return {
        "A": list(ustunlar["A"]),
        "B": list(ustunlar["B"]),
        "C": list(ustunlar["C"]),
    }


def trace_hanoi(n, mode="recursive"):
    """Simulyator uchun har bir qadamdagi ustunlar holatini yig'adi."""
    if n < 1 or n > 7:
        raise ValueError("Vizualizatsiya uchun disklar soni 1 dan 7 gacha bo'lishi kerak.")

    if mode == "recursive":
        harakatlar = hanoi_recursive(n)
    elif mode == "iterative":
        harakatlar = hanoi_iterative(n)
    else:
        raise ValueError("Noto'g'ri rejim: 'recursive' yoki 'iterative' tanlang.")

    ustunlar = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": [],
    }
    kadrlar = [{
        "step": 0,
        "move": None,
        "line": 1,
        "message": f"Boshlang'ich holat: {n} ta disk A ustunida.",
        "pegs": _ustun_nusxasi(ustunlar),
    }]

    for indeks, mv in enumerate(harakatlar, start=1):
        disk = ustunlar[mv["from"]].pop()
        if ustunlar[mv["to"]] and ustunlar[mv["to"]][-1] < disk:
            raise RuntimeError("Katta diskni kichik disk ustiga qo'yib bo'lmaydi.")
        ustunlar[mv["to"]].append(disk)

        if mode == "recursive":
            qator = 3 if mv["disk"] == 1 else 6
        else:
            qator = 8

        kadrlar.append({
            "step": indeks,
            "move": mv,
            "line": qator,
            "message": f"{indeks}-qadam: {mv['disk']}-disk {mv['from']} ustundan {mv['to']} ustunga ko'chirildi.",
            "pegs": _ustun_nusxasi(ustunlar),
        })

    return {
        "n": n,
        "mode": mode,
        "total_moves": len(harakatlar),
        "expected_moves": (2 ** n) - 1,
        "frames": kadrlar,
    }
