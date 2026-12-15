# 7-mavzu: Rekursiya — Faktorial, Fibonachchi va Xanoy minorasi

**Ma'lumotlar tuzilmasi va algoritmlar** fani bo'yicha interaktiv vizual va Python loyihasi.

**Jonli havola (Vercel):** [https://loyiha-7-rekursiya.vercel.app](https://loyiha-7-rekursiya.vercel.app)

## Loyiha tuzilishi

- `algorithms/factorial.py` — Faktorial (rekursiv, iterativ va stek qadamlari izi)
- `algorithms/fibonacci.py` — Fibonachchi (rekursiv, iterativ va chaqiruvlar daraxti)
- `algorithms/hanoi.py` — Xanoy minorasi (rekursiv va iterativ yechimlar)
- `algorithms/benchmark.py` — Real vaqt va qadamlar sonini o'lchash moduli
- `public/index.html` — Brauzerda ishlaydigan qadam-ba-qadam vizual loyiha sahifasi
- `app.py` — Standart Python HTTP server (`http://127.0.0.1:8000`)
- `cli.py` — Konsol (terminal) menyuli versiya
- `api/index.py` & `vercel.json` — Vercel serverless deploy uchun moslama

## Ishga tushirish

Hech qanday qo'shimcha kutubxona o'rnatish shart emas (100% standart Python 3):

1. **Veb-loyihani ochish:**
   ```bash
   python3 app.py
   ```
   So'ng brauzerda `http://127.0.0.1:8000` manzilini oching.

2. **Konsolda ishlatish:**
   ```bash
   python3 cli.py
   ```

3. **Testlarni tekshirish:**
   ```bash
   python3 -m unittest discover -s tests
   ```

## Rekursiv Fibonachchi nima uchun sekin ishlaydi?

Oddiy rekursiv formula:
```python
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)
```
Bu usulda funksiyalar oldin hisoblangan qiymatlarni saqlab qolmaydi va bir xil kichik masalalarni **qayta-qayta hisoblayveradi** (masalan, `fib(5)` uchun `fib(2)` 3 marta hisoblanadi). Natijada chaqiruvlar soni eksponensial tarzda `O(2^n)` oshib ketadi. Iterativ usul esa har bir qiymatni faqat 1 marta hisoblab `O(n)` vaqtda va `O(1)` xotirada ishlaydi.
