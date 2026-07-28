# =============================================================
# EXERCITII STRING
# =============================================================
# Foloseste DOAR ce am invatat: variabile, tipuri,
# print(), operatori si tot ce e in 2.string.py.
# =============================================================


# 1. Nume complet
# ---------------
# Ai variabilele:
#   prenume = "Horia"
#   nume    = "Scurtu"
# Creeaza o variabila `nume_complet` care le concateneaza cu
# un spatiu intre ele si afiseaz-o.

# Solutie:
prenume = 'Horia'
nume= 'Scurtu'
nume_complet = prenume + " " + nume
print(nume_complet)

# 2. Repetare mesaj
# -----------------
# Folosind operatorul *, afiseaza de 5 ori textul "Bun venit! ".

# Solutie:

text = 'Bun venit! ' * 5
print(text)

# 3. Lungimea unui mesaj
# ----------------------
# Calculeaza si afiseaza numarul de caractere din:
#   "Astazi invatam string-uri in Python!"

# Solutie:

denumire = "Astazi invatam string-uri in Python!"
print(len(denumire))


# 4. Litere mari si mici
# ----------------------
# Avem  text = "Python Este Un Limbaj De Programare".
# Afiseaza:
#   - varianta cu TOATE LITERELE MARI
#   - varianta cu toate literele mici
#   - varianta cu prima litera majuscula, restul mici

# Solutie:

propozitia = "Python Este Un Limbaj De Programare"
print(propozitia.upper())
print(propozitia.lower())
print(propozitia.capitalize())

# 5. Eliminare spatii
# -------------------
# Curata textul:  "    informatii despre factura   "
# de spatiile de la inceput si sfarsit si afiseaza-l.

# Solutie:

mesajul = "    informatii despre factura   "
print(mesajul.strip())


# 6. Impartire in cuvinte
# -----------------------
# Foloseste .split() pe textul:
#   "Imi place sa invat Python pentru ca este simplu"
# Afiseaza lista rezultata si lungimea ei.

# Solutie:

textul = "Imi place sa invat Python pentru ca este simplu"
print(textul.split())
print(len(textul.split()))

# 7. Unire cuvinte intr-un text
# -----------------------------
# Avem o lista:
#   limbaje = ["Python", "Java", "GO", "PHP", "Rust"]
# Foloseste .join() ca sa obtii un singur string in care
# limbajele sunt separate prin ", ". Afiseaza rezultatul.

# Solutie:

limbaje = "Python", "Java", "GO", "PHP", "Rust"
propo = ", ".join(limbaje)
print(propo)


# 8. Inlocuire cuvant
# -------------------
# Pleaca de la textul:  "Imi place Java foarte mult"
# Inlocuieste "Java" cu "Python" si afiseaza rezultatul.

# Solutie:

text ="Imi place Java foarte mult"
print(text.replace("Java", "Python"))

# 9. Slicing - primele si ultimele caractere
# ------------------------------------------
# Avem  cuvant = "Programare".
# Afiseaza:
#   - primele 4 caractere
#   - ultimele 4 caractere
#   - de la al 3-lea caracter pana la sfarsit

# Solutie:

cuvant = 'Programare'
print(cuvant[0:4])
print(cuvant[-4:])
print(cuvant[2:])


# 10. Verificare continut cu  in
# ------------------------------
# Avem  email = "popescu.maria@gmail.com".
# Afiseaza True / False pentru:
#   - contine "@"
#   - se termina in ".com"   (foloseste .endswith)
#   - contine "yahoo"

# Solutie:

email = "popescu.maria@gmail.com"
print('@' in email)
print(email.endswith(".com"))
print('yahoo' in email)


# 11. Formatare cu f-string
# -------------------------
# Avem:  nr_comanda = 123456,  client = "Maria",  total = 249.5
# Construieste si afiseaza un mesaj de forma:
#   "Comanda #123456 a clientului Maria are valoarea 249.50 lei"
# (foloseste {total:.2f} pentru cele 2 zecimale)

# Solutie:

nr_comanda = 123456
client = 'Maria'
total = 249.5
print(f"Comanda #{nr_comanda} a clientului {client} are valoarea {total:.2f} lei")


# 12. Numarare aparitii
# ---------------------
# Avem  text = "banana".
# Calculeaza si afiseaza de cate ori apare litera "a".

# Solutie:

text = 'banana'
print(text.count('a'))
