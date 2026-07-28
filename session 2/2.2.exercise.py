# =============================================================
# EXERCITII STRING
# =============================================================
# Combina mai multe metode si slicing pentru rezultate utile.
# Ai voie sa folosesti DOAR ce am invatat pana acum.
# =============================================================


# 1. Inversare string
# -------------------
# Pleaca de la  cuvant = "Programare".
# Afiseaza-l INVERSAT folosind slicing  [::-1].

# Solutie:

cuvant = 'Programare'
print(cuvant[::-1])

# 2. Verificare palindrom
# -----------------------
# Un palindrom este un cuvant care se citeste la fel
# si invers (ex: "ana", "cojoc").
# Avem  cuvant = "ana".
# Afiseaza  True  daca este palindrom (cuvant == cuvant inversat),
# fara if, doar cu o expresie booleana.

# Solutie:

cuvant = 'ana'
cuvant_inversat = cuvant[::-1]
print(cuvant_inversat == cuvant)


# 3. Initialele unei persoane
# ---------------------------
# Avem  nume_complet = "horia daniel scurtu".
# Foloseste .split() si indexare pentru a construi initialele
# in formatul:  "H.D.S."
# (sugestie: ia primul caracter al fiecarui cuvant, .upper(),
#  apoi pune-le impreuna cu un "." intre)

# Solutie:

nume_complet = 'horia daniel scurtu'
nume_despartit = nume_complet.split()
print(f"{nume_despartit[0][0].upper()}.{nume_despartit[1][0].upper()}.{nume_despartit[2][0].upper()}.")

# 4. Extragere domeniu email
# --------------------------
# Avem  email = "ana.popescu@gmail.com".
# Foloseste .find() si slicing pentru a extrage doar domeniul
# (ex: "gmail.com"). Afiseaza rezultatul.

# Solutie:

email = "ana.popescu@gmail.com"
gmail = email.find("gmail.com")
print(email[12:])


# 5. Numar de vocale
# ------------------
# Numara cate vocale (a, e, i, o, u) sunt in textul:
#   "Programarea in Python este distractiva"
# Sugestie: foloseste .lower() ca sa nu te incurci cu majuscule
# si aduna count() pentru fiecare vocala.

# Solutie:

text = "Programarea in Python este distractiva"
vocale = (text.count("a") + text.count("e") + text.count("i") + text.count("o") + text.count("u"))
print(vocale)


# 6. Cuvinte cu majuscula
# -----------------------
# Avem propozitia:  "salut, eu sunt ana si invat python"
# Transform-o astfel incat fiecare cuvant sa inceapa cu majuscula.
# (sugestie: foloseste .title())

# Solutie:

propozitia = "salut, eu sunt ana si invat python"
print(propozitia.title())


# 7. Curatare si normalizare nume
# -------------------------------
# Avem  intrare = "   ANA-MARIA   POPESCU   "
# Vrem sa obtinem string-ul "Ana-Maria Popescu":
#   - fara spatii la inceput / sfarsit
#   - prima litera a fiecarui cuvant majuscula, restul mici
# Afiseaza rezultatul.

# Solutie:

intrare = "   ANA-MARIA   POPESCU   "
nume = " ".join(intrare.split())
print(nume.title())


# 8. Mascarea unui numar de card
# ------------------------------
# Avem  card = "1234567812345678".
# Vrem sa afisam doar ultimele 4 cifre, restul inlocuite cu *.
# Format dorit:  "************5678"
# Foloseste slicing si concatenare cu * .

# Solutie:

card = "1234567812345678"
ultimele = card[-4:]
stelute = '*' * 12
numar = stelute + ultimele
print(numar)
# mascat = "*" * (len(card) - 4) + card[-4:] (solutie alternativa mai smart)

# 9. Verificare format email simpla
# ---------------------------------
# Avem  email = "ana@gmail.com".
# Construieste o expresie booleana care returneaza True daca:
#   - email-ul contine "@"
#   - SI se termina cu ".com"
#   - SI are mai mult de 5 caractere
# Afiseaza rezultatul.

# Solutie:

email = "ana@gmail.com"
print("@" in email and email.endswith(".com") and len(email) > 5)


# 10. Bon fiscal cu f-string si aliniere
# --------------------------------------
# Avem:
#   produs1 = "Paine"; pret1 = 4.5
#   produs2 = "Lapte"; pret2 = 7.99
#   produs3 = "Cafea"; pret3 = 23.0
# Afiseaza sub forma de bon (folosind alinierea f-string-urilor),
# astfel incat numele produsului sa aiba 15 caractere si pretul
# sa fie aliniat la dreapta cu 8 caractere si 2 zecimale:
#   f"{produs1:<15}{pret1:>8.2f}"
# La final, afiseaza si totalul.

# Solutie:

produs1 = "Paine"; pret1 = 4.5
produs2 = "Lapte"; pret2 = 7.99
produs3 = "Cafea"; pret3 = 23.0
total_nume = "TOTAL"; total_calcul = pret1 + pret2 + pret3
print(f"{produs1:<15}{pret1:>8.2f}")
print(f"{produs2:<15}{pret2:>8.2f}")
print(f"{produs3:<15}{pret3:>8.2f}")
print(f"{total_nume:<15}{total_calcul:>8.2f}")

# 11. Extragere extensie fisier
# -----------------------------
# Avem  fisier = "raport_anual_2026.pdf".
# Foloseste .find() (sau .rfind()) si slicing pentru a extrage
# doar extensia: "pdf". Afiseaza rezultatul.

# Solutie:

fisier = "raport_anual_2026.pdf"
pdf = fisier.rfind(".")+1
print(pdf)
extensie = fisier[pdf:]
print(extensie)


# 12. Construire URL slug
# -----------------------
# Avem un titlu:  titlu = "Invata Python in 30 de Zile"
# Vrem sa construim un slug pentru URL: "invata-python-in-30-de-zile"
# Pasi:
#   - .lower()
#   - .replace(" ", "-")
# Afiseaza rezultatul.

# Solutie:

titlu = "Invata Python in 30 de Zile"
litere_mici = titlu.lower().replace(" ", "-")
print(litere_mici)


# 13. Numarare cuvinte
# --------------------
# Avem  paragraf = "Python este simplu. Python este puternic. Python este peste tot."
# Calculeaza si afiseaza:
#   - cate cuvinte sunt in total (foloseste .split() si len())
#   - de cate ori apare cuvantul "Python"

# Solutie:

paragraf = "Python este simplu. Python este puternic. Python este peste tot."
numar_cuvinte = paragraf.split()
print(len(numar_cuvinte))
print(numar_cuvinte.count("Python"))


# 14. Inlocuiri multiple in lant
# ------------------------------
# Pleaca de la  text = "Imi place Java si Java este cool".
# Inlantuie .replace() astfel incat sa obtii:
#   "Imi place Python si Python este foarte cool"
# (doua replace-uri lipite unul de altul)

# Solutie:

text = "Imi place Java si Java este cool"
inlocuire = text.replace("Java", "Python").replace("cool", "foarte cool")
print(inlocuire)


# 15. Capitalizare propozitie cu spatii in plus
# ---------------------------------------------
# Pleaca de la  intrare = "   buna     ziua,    cum esti?   "
# Vrem la final:  "Buna ziua, cum esti?"
#   - elimina spatiile de la capete (.strip())
#   - elimina spatiile multiple dintre cuvinte
#     (sugestie: foloseste .split() FARA argument - elimina automat
#      spatiile multiple, apoi .join cu un singur spatiu)
#   - capitalizeaza prima litera (.capitalize())
# Afiseaza rezultatul.

# Solutie:

intrare = "   buna     ziua,    cum esti?   "
spatii = " ".join(intrare.split())
rezultat = spatii.capitalize()
print(rezultat)


