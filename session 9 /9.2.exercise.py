# =============================================================
# EXERCITII  while
# =============================================================
# Mini-scenarii care folosesc while pentru iteratii bazate pe
# CONDITII (nu pe colectii), combinate cu liste, dictionare,
# string-uri si if/elif/else.
# =============================================================



# 1. Simulare ATM cu retry
# ------------------------
# Avem  parola_corecta = "1234"  si o lista de incercari (simuleaza
# tastari): tentative = ["0000", "1111", "1234", "9999"]
# Permitem maxim 3 incercari. Foloseste while:
#   - daca pin-ul e corect -> "acces permis"  + break
#   - dupa 3 incercari gresite -> "card blocat"
# Afiseaza si numarul de incercari folosite.

# Solutie:

parola_corecta = "1234"
tentative = ["0000", "1111", "1234", "9999"]

max_incercari = 3
i = 0

while i < len(tentative) and i < max_incercari:
    if tentative[i] == parola_corecta:
        print("acces permis")
        print("incercari folosite:", i + 1)
        break
    i += 1
else:
    print("card blocat")
    print("incercari folosite:", min(max_incercari, len(tentative)))


# 2. Joc simplu - "ghiceste numarul"  (cu lista predefinita de incercari)
# -----------------------------------------------------------------------
# Avem  secret = 42  si o lista de incercari: tentative = [10, 80, 50, 40, 42, 99].
# Foloseste while pentru a parcurge tentativele in ordine:
#   - "prea mic"  daca tentativa < secret
#   - "prea mare" daca tentativa > secret
#   - "corect!"   daca tentativa == secret -> break
# La final afiseaza cate tentative au fost necesare.

# Solutie:

secret = 42
tentative = [10, 80, 50, 40, 42, 99]
i = 0
incercari = 0

while i < len(tentative):
    incercari += 1

    if tentative[i] < secret:
        print("prea mic")

    elif tentative[i] > secret:
        print("prea mare")

    else:
        print("corect!")
        break

    i += 1

print(f"incercari folosite: {incercari}")


# 3. Procesare buffer pana se goleste (simulare retele)
# -----------------------------------------------------
# Avem un buffer de pachete:
#   buffer = [120, 50, 80, 200, 30, 90, 60, 110]
# Dimensiunea maxima a unei "ferestre" de transmitere este 250.
# Pentru fiecare grupa, ia pachete pana cand ai > 250 (sau s-a golit
# buffer-ul) si afiseaza:
#   "fereastra X: 3 pachete, 250 bytes"
# (Foloseste 2 while imbricate sau un while care reseteaza acumulatorul
#  cand se umple fereastra.)

# Solutie:

buffer = [120, 50, 80, 200, 30, 90, 60, 110]

i = 0
fereastra = 1
suma = 0
count = 0

while i < len(buffer):
    if suma + buffer[i] > 250:
        print(f"fereastra {fereastra}: {count} pachete, {suma} bytes")
        fereastra += 1
        suma = 0
        count = 0
    else:
        suma += buffer[i]
        count += 1
        i += 1


# 4. Tăiere repetată a unui string pana ramane "miez"
# ----------------------------------------------------
# Avem  text = "###Salut Python!!!".
# Vrem sa indepartam toate caracterele "#" de la inceput
# si "!" de la sfarsit folosind while:
#   while text.startswith("#"):
#       text = text[1:]
#   while text.endswith("!"):
#       text = text[:-1]
# Afiseaza string-ul curat.

# Solutie:

text = "###Salut Python!!!"

while text.startswith("#"):
      text = text[1:]

while text.endswith("!"):
      text = text[:-1]
print(text)


# 5. Convertor Romana - din arabe in romane (numere mici)
# --------------------------------------------------------
# Avem  n = 49.
# Construieste un dict cu valorile romane (in ordine descrescatoare):
#   romane = [(50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
#             (5, "V"), (4, "IV"), (1, "I")]
# Foloseste while pentru a scadea cea mai mare valoare care incape,
# concatenand simbolul corespunzator. Afiseaza string-ul rezultat.

# Solutie:

n = 49

romane = [(50, "L"), (40, "XL"), (10, "X"), (9, "IX"),
          (5, "V"), (4, "IV"), (1, "I")]

rezultat = ""

i = 0

while n > 0:
    valoare, simbol = romane[i]

    if n >= valoare:
        rezultat += simbol
        n -= valoare
    else:
        i += 1
print(rezultat)


# 6. Cresterea unei investitii (capitalizare)
# --------------------------------------------
# Avem  capital = 1000  si  rata = 0.05  (5% pe an).
# Cati ani sunt necesari ca acel capital sa devina >= 2000?
# Foloseste while:  capital *= (1 + rata)  si numara anii.
# Afiseaza numarul de ani si capitalul final cu 2 zecimale.

# Solutie:

capital = 1000
rata = 0.05
ani = 0

while capital < 2000:
    capital *= (1 + rata)
    ani += 1

print(f"Ani: {ani}")
print(f"Capital: {capital:.2f}")


# 7. Procesare log pana la primul ERROR (combinare for/while)
# ------------------------------------------------------------
# Avem  loguri = [
#       "INFO: start",
#       "INFO: connect",
#       "WARN: slow",
#       "INFO: query",
#       "ERROR: timeout",
#       "INFO: ignored1",
#       "INFO: ignored2",
#   ]
# Foloseste while pentru a procesa loguri pana la primul "ERROR" inclusiv.
# Pentru fiecare log:
#   - daca incepe cu "INFO" -> "info: <restul>"
#   - daca incepe cu "WARN" -> "warn: <restul>"
#   - daca incepe cu "ERROR" -> "error: <restul>" + iesire (break)

# Solutie:

loguri = [
    "INFO: start",
    "INFO: connect",
    "WARN: slow",
    "INFO: query",
    "ERROR: timeout",
    "INFO: ignored1",
    "INFO: ignored2",
]

i = 0

while i < len(loguri):

    log = loguri[i]

    if log.startswith("INFO:"):
        print("info:", log[6:])

    elif log.startswith("WARN:"):
        print("warn:", log[6:])

    elif log.startswith("ERROR:"):
        print("error:", log[7:])
        break

    i += 1


# 8. Anagrame - verificare cu while
# ----------------------------------
# Avem  a = "listen"  si  b = "silent".
# Verifica daca cele doua string-uri sunt ANAGRAME (au aceleasi
# litere, in alta ordine), folosind while pentru a "consuma"
# litera cu litera dintr-o lista convertita.
# Pasi:
#   - converteste b in lista de caractere
#   - parcurge fiecare litera din a (cu while + index):
#       - daca exista in lista b -> .remove() acea litera
#       - altfel -> NU sunt anagrame
#   - la final, daca lista b e goala -> sunt anagrame

# Solutie:

a = "listen"
b = "silent"

conversie = list(b)

i = 0

while i < len(a):
    if a[i] in conversie:
        conversie.remove(a[i])

    else:
        print("Nu sunt anagrame")
    i += 1

    if conversie == []:
        print("Sunt anagrame")




