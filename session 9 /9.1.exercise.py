# =============================================================
# EXERCITII  while
# =============================================================
# Foloseste DOAR ce am invatat pana acum: variabile, tipuri,
# print(), operatori, string-uri, liste, dictionare, tupluri,
# set-uri, if/elif/else, for, si tot ce e in 9.while.py.
# =============================================================
from heapq import nlargest

# 1. Numara de la 1 la 10 cu while
# --------------------------------
# Foloseste while pentru a afisa numerele de la 1 la 10 inclusiv.

# Solutie:

i = 1
while i <= 10:
    print(i)
    i += 1


# 2. Countdown de la 10 la 1
# --------------------------
# Foloseste while pentru a afisa numerele de la 10 la 1, descrescator.
# Dupa bucla afiseaza "Lansare!".

# Solutie:

i = 10
while i > 0:
    print(i)
    i -= 1


# 3. Suma numerelor de la 1 la 100
# --------------------------------
# Calculeaza suma numerelor de la 1 la 100 cu while si afiseaza-o.

# Solutie:https://altex.ro/monitor-gaming-curbat-led-va-dell-alienware-aw3425dwm-34-wqhd-180hz-amd-freesync-premium-negru/cpd/MONAW3425DWM/

i = 1
suma = 0
while i <= 100:
    suma += i
    i += 1
print(suma)


# 4. Numere pare sub 20
# ---------------------
# Afiseaza toate numerele pare de la 0 la 20 inclusiv, folosind while.

# Solutie:

i = 0

while i <= 20:
    if i % 2 == 0:
        print(i)
    i += 1

# 5. Suma cifrelor unui numar
# ---------------------------
# Avem  n = 8473.
# Foloseste while pentru a calcula suma cifrelor lui n.
# (Sugestie:  cifra = n % 10; n //= 10;  pana cand n == 0)

# Solutie:

n = 8473
suma = 0

while n != 0:
    cifra = n % 10
    suma += cifra
    n = n // 10

print(f"Suma este: {suma}")


# 6. Numara cifrele unui numar
# ----------------------------
# Avem  n = 1234567.
# Calculeaza cate cifre are folosind while (NU folosi len(str(n))).

# Solutie:

n = 1234567
cifre = 0

while n != 0:
    cifre += 1
    n //= 10

print(f"Cifre: {cifre}")


# 7. Inversare cifrelor unui numar
# --------------------------------
# Avem  n = 12345.
# Construieste numarul cu cifrele inversate (54321) folosind while.

# Solutie:

n = 12345
inversata = 0

while n != 0:
    cifra = n % 10
    inversata = inversata * 10 + cifra
    n //= 10
print(inversata)


# 8. while True + break
# ---------------------
# Avem  numere = [3, 7, 9, 12, 15, 18].
# Foloseste while True pentru a gasi PRIMUL numar divizibil cu 4
# si sparge (break) imediat ce l-ai gasit. Afiseaza valoarea si indexul.

# Solutie:

numere = [3, 7, 9, 12, 15, 18]
i = 0

while True:
    if numere[i] % 4 == 0:
        print(f"Indexul este {i}, nuamrul este: {numere[i]}")
        break
    else:
        i += 1


# 9. Continue in while
# --------------------
# Afiseaza numerele de la 1 la 10, dar SARI peste multiplii de 3.
# (Atentie: incrementeaza i ÎNAINTE de continue!)

# Solutie:

i = 0

while i < 10:
    i += 1

    if i % 3 == 0:
        continue

    print(i)


# 10. Procesare coada (lista pana se goleste)
# -------------------------------------------
# Avem  job_queue = ["build", "test", "deploy", "notify"].
# Foloseste while pentru a "extrage" job-urile cu .pop(0) pana se goleste,
# afisand mesajul:
#   "rulez build, ramase 3"

# Solutie:

job_queue = ["build", "test", "deploy", "notify"]

while job_queue:
   extragere = job_queue.pop(0)
   print(f"rulez {extragere}, ramase: {len(job_queue)}")


# 11. Cea mai mare putere a lui 2 sub un prag
# -------------------------------------------
# Avem  prag = 500.
# Calculeaza cea mai mare putere a lui 2 (1, 2, 4, 8, ...) care
# este STRICT mai mica decat pragul. Afiseaza valoarea.

# Solutie:

prag = 500
valoare = 1

while valoare < prag:
    puterea = valoare * 2
    if puterea < prag:
        valoare = puterea
    else:
        break
print(valoare)


# 12. Fibonacci sub 100
# ---------------------
# Afiseaza termenii sirului Fibonacci care sunt < 100.
# (Pleci de la a=0, b=1; in fiecare pas afisezi a si recalculezi
#  a, b = b, a + b)

# Solutie:

a = 0
b = 1

while a < 100:
    print(a)
    a, b = b, a + b


#Numar de incercari pana la succes
# -------------------------------------
# Avem o lista cu raspunsuri pre-incarcate, simuland incercari:
#   raspunsuri = [False, False, False, True, False]
# Foloseste while pentru a numara cate incercari ai facut PANA AI
# AVUT succes (True). Daca nu se ajunge la True, afiseaza "esuat".

# Solutie:
















# 14. Indexare manuala cu while in loc de for
# -------------------------------------------
# Avem  cuvinte = ["python", "go", "java", "rust"].
# Foloseste while (NU for) pentru a afisa fiecare cuvant cu indexul:
#   "0: python"
#   "1: go"
#   ...

# Solutie:




# 15. Suma pana la depasirea unui prag
# ------------------------------------
# Avem  numere = [10, 25, 8, 17, 30, 12, 5, 9].
# Aduna numerele in ordine; OPRESTE-TE de indata ce suma DEPASESTE 50.
# Afiseaza:
#   - cate numere ai adunat
#   - suma finala

# Solutie:



# 16. while/else - cautare cu fallback
# ------------------------------------
# Avem  emailuri = ["a@x.com", "b@x.com", "c@x.com", "d@x.com"].
# Cauta primul email care contine "spam":
#   - daca il gasesti -> afiseaza-l si break
#   - daca nu (else pe while) -> afiseaza "lista curata"

# Solutie:






n = 9876
produsul = 1

while n!= 0:
    cifra = n % 10
    produsul *= cifra
    n //= 10
print(produsul)



arr = [2, 5, 8, 3, 10, 7]

i = 0

while i < len(arr):
    if arr[i] % 2 == 0:
        print(f"indexul: {i}, numarul: {arr[i]}")
        break
    i += 1



n = 12345
original = n
invers = 0

while n != 0:
    ultime = n % 10
    invers = invers * 10 + ultime
    n //= 10
print(invers)

if invers == original:
    print("palindrom")
else:
    print("non palindrom")


arr = [3, 7, 12, 5, 18, 9]

i = 0
suma = 0

while i < len(arr):
    if arr[i] % 2 == 0:
        suma += arr[i]
    i += 1
    
print(suma)




n = 100
i = 1

while i <= n:
    if i % 3 == 0 and i % 5 != 0:
        print(i)
    i += 1


n = 123456
pare = 0

while n != 0:
    cifra = n % 10

    if cifra % 2 == 0:
        pare += cifra

    n //= 10
    
print(pare)


n = 987654
impare = 0

while n != 0:
    cifra = n % 10
    
    if cifra % 2 == 1:
        impare += cifra
    n //= 10

print(impare)












    