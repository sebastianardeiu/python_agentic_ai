# =============================================================
# EXERCITII  for
# =============================================================
# Foloseste DOAR ce am invatat pana acum: variabile, tipuri,
# print(), operatori, string-uri, liste, dictionare, tupluri,
# set-uri, if/elif/else, si tot ce e in 8.for.py.
# (NU folosim while - urmeaza in sesiunea urmatoare.)
# =============================================================


# 1. Afiseaza fiecare element dintr-o lista
# -----------------------------------------
# Avem  fructe = ["mar", "para", "banana", "capsuna"].
# Afiseaza fiecare fruct pe cate o linie.

# Solutie:

fructe = ["mar", "para", "banana", "capsuna"]
for fruct in fructe:
    print(fruct)


# 2. Suma unei liste cu for
# -------------------------
# Avem  numere = [3, 7, 1, 8, 2, 5].
# Foloseste un acumulator pentru a calcula suma.
# (Stim ca exista sum(), aici exersam pattern-ul.)

# Solutie:

numere = [3, 7, 1, 8, 2, 5]
suma = 0
for numar in numere:
    suma = suma + numar

print(f"Suma este: {suma}")


# 3. range() de la 1 la 10
# ------------------------
# Afiseaza numerele de la 1 la 10 (inclusiv 10).

# Solutie:

for numar in range(1, 11):
    print(numar)


# 4. Numere pare cu range si pas
# ------------------------------
# Afiseaza toate numerele pare de la 0 la 20 inclusiv,
# folosind range cu pas 2.

# Solutie:

for numere_pare in range(0, 21, 2):
    print(numere_pare)


# 5. Numara descrescator
# ----------------------
# Afiseaza numerele de la 10 la 1 (in ordine descrescatoare).

# Solutie:

for numere_descrescatoare in range(10, 0, -1):
    print(numere_descrescatoare)


# 6. Itereaza pe un string
# ------------------------
# Avem  text = "Python".
# Afiseaza fiecare litera pe cate o linie.

# Solutie:

text = 'Python'
for litera in text:
    print(litera)


# 7. Itereaza pe un dict
# ----------------------
# Avem  config = {"host": "localhost", "port": 8080, "debug": True}.
# Afiseaza fiecare pereche cheie:valoare folosind .items() in formatul:
#   "host = localhost"

# Solutie:

config = {"host": "localhost", "port": 8080, "debug": True}
for cheie, valoare in config.items():
    print(f"{cheie} = {valoare}")

# 8. enumerate - lista numerotata
# -------------------------------
# Avem  cumparaturi = ["paine", "lapte", "branza", "iaurt"].
# Afiseaza ca o lista numerotata, incepand de la 1:
#   "1. paine"
#   "2. lapte"
#   ...

# Solutie:

cumparaturi = ["paine", "lapte", "branza", "iaurt"]

for index, produs in enumerate(cumparaturi, start=1):
    print(f"{index}. {produs}")


# 9. zip - parcurgere paralela
# ----------------------------
# Avem:
#   produse = ["laptop", "mouse", "tastatura"]
#   preturi = [4500, 79, 199]
# Afiseaza:  "laptop: 4500 lei",  "mouse: 79 lei",  ...

# Solutie:

produse = ["laptop", "mouse", "tastatura"]
preturi = [4500, 79, 199]

for produs, preturi in zip(produse, preturi):
    print(f"{produs}: {preturi} lei")


# 10. Numarare conditionata
# -------------------------
# Avem  note = [9, 4, 8, 10, 5, 6, 3, 9, 7].
# Numara cati studenti au promovat (nota >= 5) si afiseaza:
#   "Promovati: X"
#   "Picati:    Y"

# Solutie:

note = [9, 4, 8, 10, 5, 6, 3, 9, 7]
promovati = 0
picati = 0

for x in note:
    if x >= 5:
        promovati += 1
    else:
        picati += 1
print(f"Promovati: {promovati}")
print(f"Picati: {picati}")


# 11. Maxim manual cu for
# -----------------------
# Avem  preturi = [120, 35, 899, 49, 1200, 17].
# Calculeaza pretul maxim FARA sa folosesti max().
# Pleaca de la prima valoare ca "ipoteza" si compara restul.

# Solutie:

preturi = [120, 35, 899, 49, 1200, 17]
maxima = preturi[0]

for y in preturi:
    if y > maxima:
        maxima = y
print(f"Valoarea maxima: {maxima}")


# 12. break la prima aparitie
# ---------------------------
# Avem  emailuri = ["a@x.com", "b@x.com", "spam@x.com", "c@x.com", "d@x.com"].
# Iesi din bucla la primul email care contine "spam" si afiseaza-l.

# Solutie:

emailuri = ["a@x.com", "b@x.com", "spam@x.com", "c@x.com", "d@x.com"]

for email in emailuri:
    if "spam" in email:
        print(email)
        break


# 13. continue - sari peste valori invalide
# -----------------------------------------
# Avem  valori = [10, -3, 7, 0, -5, 8, 2].
# Calculeaza suma DOAR a valorilor pozitive (> 0). Foloseste continue
# pentru valorile <= 0.

# Solutie:

valori = [10, -3, 7, 0, -5, 8, 2]
suma = 0

for v in valori:
    if v <= 0:
        continue
    else:
        suma += v

print(f"Suma numerelor pozitive: {suma}")

# 14. Construire lista cu .append()
# ---------------------------------
# Avem  numere = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].
# Construieste o lista NOUA `patrate` cu patratul fiecarui numar.

# Solutie:

numere = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
patrate = []

for numar in numere:
    patrate.append(numar ** 2)
print(patrate)


# 15. List comprehension simpla
# -----------------------------
# Rezolva exercitiul 14 pe O SINGURA LINIE folosind list comprehension.

# Solutie:

patrate = [i ** 2 for i in numere]
print(patrate)


# 16. List comprehension cu filtru
# --------------------------------
# Avem  numere = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].
# Folosind list comprehension construieste lista patratelor
# DOAR pentru numerele pare.

# Solutie:

numere = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

lista = [i ** 2 for i in numere if i % 2 == 0]
print(lista)


# 17. Iterare pe set
# ------------------
# Avem  servicii = {"nginx", "postgres", "redis", "rabbitmq"}.
# Afiseaza fiecare serviciu cu prefixul "[OK] ":
#   "[OK] nginx"
#   "[OK] postgres"
#   ...

# Solutie:

servicii = {"nginx", "postgres", "redis", "rabbitmq"}

for serviciu in servicii:
    print("[OK]", serviciu)


# 18. Inversare lista cu for
# --------------------------
# Avem  lista = [1, 2, 3, 4, 5].
# Construieste o lista NOUA cu elementele in ordine inversa,
# FARA sa folosesti .reverse() sau slicing [::-1].
# Sugestie: foloseste range(len(lista)-1, -1, -1).

# Solutie:

lista = [1, 2, 3, 4, 5]
inversata = []

for x in range(len(lista)-1, -1, -1):
    inversata.append(lista[x])
print(inversata)


# 19. Iterare pe matrice (nested for)
# -----------------------------------
# Avem  matrice = [[1, 2, 3], [4, 5, 6], [7, 8, 9]].
# Afiseaza toate valorile pe O SINGURA linie, despartite cu spatiu.
# (Sugestie: print(val, end=" ") in interior, print() la final.)

# Solutie:

matrice = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for rand in matrice:
    for val in rand:
        print(val, end=" ")
print()


# 20. Tabela inmultirii (cu nested for)
# -------------------------------------
# Afiseaza tabela inmultirii pentru numarul 3 (3*1=3, 3*2=6, ..., 3*10=30).
# Foloseste range(1, 11) pentru valorile inmultite.

# Solutie:

for i in range(1, 11):
    print(f"3 * {i} = {3 * i}")
