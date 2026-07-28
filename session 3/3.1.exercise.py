# =============================================================
# EXERCITII LISTE
# =============================================================
# Foloseste DOAR ce am invatat pana acum: variabile, tipuri,
# print(), operatori, string-uri si tot ce e in 3.list.py.
# =============================================================


# 1. Crearea unei liste
# ---------------------
# Creeaza o lista numita `fructe` cu valorile:
# "mar", "para", "banana", "capsuna".
# Afiseaza lista intreaga.

# Solutie:

fructe = ["mar", "para", "banana", "capsune"]
print(fructe)


# 2. Accesarea elementelor
# ------------------------
# Folosind lista de mai sus, afiseaza:
#   - primul fruct
#   - al treilea fruct
#   - ultimul fruct (folosind index negativ)

# Solutie:

print(fructe[0])
print(fructe[2])
print(fructe[-1])

# 3. Slicing
# ----------
# Avem  numere = [10, 20, 30, 40, 50, 60, 70, 80].
# Afiseaza:
#   - primele 3 elemente
#   - ultimele 3 elemente
#   - elementele de la indexul 2 pana la 5 (inclusiv 4, exclusiv 5)

# Solutie:

numere = [10, 20, 30, 40, 50, 60, 70, 80]

print(numere[:3])
print(numere[-3:])
print(numere[2:5])

# 4. Modificarea unui element
# ---------------------------
# Avem  fructe = ["mar", "para", "banana"].
# Inlocuieste "para" cu "kiwi" si afiseaza lista actualizata.

# Solutie:

fructe = ["mar", "para", "banana"]
fructe[1] = "kiwi"
print(fructe)


# 5. Adaugare la final - append()
# -------------------------------
# Avem  cumparaturi = ["paine", "lapte"].
# Adauga la final "branza" si "iaurt", apoi afiseaza lista.

# Solutie:

cumparaturi = ["paine", "lapte"]
cumparaturi.append("branza")
cumparaturi.append("iaurt")
print(cumparaturi)

# 6. Adaugare cu extend()
# -----------------------
# Avem  lista_a = ["Python", "Java"]   si   lista_b = ["GO", "Rust"].
# Adauga toate elementele din lista_b la finalul listei_a folosind .extend().
# Afiseaza rezultatul.

# Solutie:

lista_a = ["Python", "Java"]
lista_b = ["GO", "Rust"]
lista_a.extend(lista_b)
print(lista_a)


# 7. Insert la o pozitie
# ----------------------
# Avem  numere = [1, 2, 4, 5].
# Insereaza valoarea 3 pe pozitia corecta (intre 2 si 4) folosind .insert().
# Afiseaza lista finala.

# Solutie:

numere = [1, 2, 4, 5]
numere.insert(2, 3)
print(numere)


# 8. Stergere cu remove()
# -----------------------
# Avem  animale = ["caine", "pisica", "oaie", "vaca", "pisica"].
# Sterge prima aparitie a "pisica" si afiseaza lista.

# Solutie:

animale = ["caine", "pisica", "oaie", "vaca", "pisica"]
animale.remove("pisica")
print(animale)


# 9. Stergere cu pop()
# --------------------
# Avem  numere = [10, 20, 30, 40, 50].
# Foloseste .pop() pentru a extrage ULTIMUL element.
# Afiseaza valoarea extrasa SI lista ramasa.

# Solutie:

numere = [10, 20, 30, 40, 50]
numar_sters = numere.pop()
print(numar_sters)
print(numere)


# 10. Lungimea listei
# -------------------
# Avem  oameni = ["Ana", "Maria", "Ion", "Vlad", "George"].
# Calculeaza si afiseaza cati oameni sunt in lista.

# Solutie:

oameni = ["Ana", "Maria", "Ion", "Vlad", "George"]
print(len(oameni))


# 11. Verificare apartenenta cu  in
# ---------------------------------
# Avem  fructe = ["mar", "para", "banana"].
# Afiseaza True / False pentru:
#   - exista "mar" in lista
#   - exista "kiwi" in lista
#   - "banana" NU este in lista

# Solutie:

fructe = ["mar", "para", "banana"]
print("mar" in fructe)
print("kiwi" in fructe)
print("banana" not in fructe)


# 12. Concatenare si repetare
# ---------------------------
# Avem  a = [1, 2, 3]   si   b = [4, 5, 6].
# Afiseaza:
#   - lista combinata a + b
#   - lista a repetata de 3 ori

# Solutie:

a = [1, 2, 3]
b = [4, 5, 6]
lista_combinata = a + b
lista_repetata = a * 3
print(lista_combinata)
print(lista_repetata)


# 13. Min, max, sum, media
# ------------------------
# Avem  note = [8, 9, 7, 10, 6, 8].
# Afiseaza:
#   - cea mai mica nota
#   - cea mai mare nota
#   - suma notelor
#   - media notelor (cu 2 zecimale, folosind f-string)

# Solutie:

note = [8, 9, 7, 10, 6, 8]
print(min(note))
print(max(note))
print(sum(note))
media = sum(note) / len(note)
print(f"media notelor aflate in lista este: {media:.2f}")


# 14. Sortare
# -----------
# Avem  preturi = [99.99, 19.5, 250, 49.9, 5.0].
# Sorteaza lista crescator (cu .sort()) si afiseaz-o.
# Apoi sorteaza descrescator si afiseaza din nou.

# Solutie:

preturi = [99.99, 19.5, 250, 49.9, 5.0]
preturi.sort()
print(preturi)
preturi.sort(reverse=True)
print(preturi)

# 15. Inversare
# -------------
# Avem  litere = ["a", "b", "c", "d", "e"].
# Inverseaza ordinea cu .reverse() si afiseaza lista.

# Solutie:

litere = ["a", "b", "c", "d", "e"]
litere.reverse()
print(litere)



# 16. Lista combinata
# -------------------
# Creeaza doua liste:
#   - una cu 3 fructe
#   - una cu 3 legume
#
# Combina listele intr-una singura
# si afiseaza rezultatul.

#Solutie:

fructe = ["mar", "para", "banana"]
legume = ["castravete", "morcov", "cartof"]
lista_comuna = fructe + legume
print(lista_comuna)



# 17. Accesare dupa modificare
# ----------------------------
# Avem:
# filme = ["Matrix", "Avatar", "Titanic"]
#
# Inlocuieste "Avatar" cu "Interstellar"
# apoi afiseaza:
#   - lista completa
#   - al doilea element

#Solutie:

filme = ["Matrix", "Avatar", "Titanic"]
filme[1] = "Interstellar"
print(filme)
print(filme[1])


# 18. Folosirea len() si index
# ----------------------------
# Avem:
# nume = ["Ana", "Mihai", "George", "Elena"]
#
# Afiseaza:
#   - cate elemente are lista
#   - primul element
#   - ultimul element

nume = ["Ana", "Mihai", "George", "Elena"]
print(len(nume))
print(nume[0])
print(nume[-1])

# 19. Exercitiu combinat
# ----------------------
# Creeaza o lista cu 5 numere.
#
# Fa urmatoarele operatii:
#   - adauga un numar la final
#   - sterge ultimul element
#   - sorteaza lista crescator
#   - inverseaza lista
#
# Afiseaza lista dupa fiecare operatie.

numere = [20, 10, 50, 30, 40]
numere.append(60)
print(numere)
numere.remove(60)
print(numere)
numere.sort()
print(numere)
numere.sort(reverse=True)
print(numere)


# 20. Media numerelor
# -------------------
# Avem:
# note = [10, 9, 8, 7, 10]
#
# Calculeaza media notelor
# si afiseaz-o cu 2 zecimale folosind f-string.

note = [10, 9, 8, 7, 10]
media = sum(note) / len(note)
print(f"Media este:{media:.2f}")