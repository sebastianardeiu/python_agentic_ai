# =============================================================
# RECAPITULARE - EXERCITII MIXTE
# =============================================================


# 1. Generare username din nume complet
# -------------------------------------
# Avem  nume_complet = "Ana Maria Popescu".
# Construieste un username de forma:  "ana.popescu"
# Pasi:
#   1) .lower()
#   2) .split()
#   3) primul cuvant + "." + ULTIMUL cuvant
# Pentru bonus:  afiseaza si o varianta cu initiala primului cuvant si
# numele complet:  "a.popescu"

# Solutie:

nume_complet = "Ana Maria Popescu"
nume_mic = nume_complet.lower()
parti = nume_mic.split()
# 1. Generare username din nume complet
# -------------------------------------
# Avem  nume_complet = "Ana Maria Popescu".
# Construieste un username de forma:  "ana.popescu"
# Pasi:
#   1) .lower()
#   2) .split()
#   3) primul cuvant + "." + ULTIMUL cuvant
# Pentru bonus:  afiseaza si o varianta cu initiala primului cuvant si
# numele complet:  "a.popescu"
username = parti[0] + "." + parti[-1]
print(username)
print("BONUS")
usernamen_bonus = parti[0][0] + "." + parti[-1]
print(usernamen_bonus)


# 2. Permisiuni si roluri (frozenset + dict)
# ------------------------------------------
# Definim mapping de roluri:
#   roluri = {
#       frozenset({"read"}):                     "user",
#       frozenset({"read", "comment"}):          "viewer",
#       frozenset({"read", "write"}):            "editor",
#       frozenset({"read", "write", "delete"}):  "admin",
#   }
# Pentru fiecare set de permisiuni de mai jos, afiseaza rolul:
#   p1 = {"read"}
#   p2 = {"comment", "read"}
#   p3 = {"write", "read", "delete"}
# (Atentie - cautam dupa frozenset(p)!)

# Solutie:

# 2. Permisiuni si roluri (frozenset + dict)
# ------------------------------------------
# Definim mapping de roluri:
#   roluri = {
#       frozenset({"read"}):                     "user",
#       frozenset({"read", "comment"}):          "viewer",
#       frozenset({"read", "write"}):            "editor",
#       frozenset({"read", "write", "delete"}):  "admin",
#   }
# Pentru fiecare set de permisiuni de mai jos, afiseaza rolul:
#   p1 = {"read"}
#   p2 = {"comment", "read"}
#   p3 = {"write", "read", "delete"}
# (Atentie - cautam dupa frozenset(p)!)

#Solutia:

roluri = {
      frozenset({"read"}):                     "user",
      frozenset({"read", "comment"}):          "viewer",
      frozenset({"read", "write"}):            "editor",
      frozenset({"read", "write", "delete"}):  "admin",
}

print(f"p1 = {roluri[frozenset({"read"})]}\np2 = {roluri[frozenset({"read", "comment"})]}\np3 = {roluri[frozenset({"write", "read", "delete"})]}")


# 3. Diff intre 2 versiuni de fisiere (set ops)
# ---------------------------------------------
# Avem fisierele dintr-o aplicatie in doua momente:
#   v1 = ["main.py", "utils.py", "config.py", "test.py"]
#   v2 = ["main.py", "utils.py", "config.py", "api.py", "models.py"]
# Afiseaza:
#   - fisiere ADAUGATE in v2 (nu erau in v1)
#   - fisiere STERSE in v2 (erau in v1, nu mai sunt)
#   - fisiere COMUNE
#   - un mesaj de tipul:  "v2: +2 / -1 / =3"

# Solutie:

v1 = ["main.py", "utils.py", "config.py", "test.py"]
v2 = ["main.py", "utils.py", "config.py", "api.py", "models.py"]

versiunea1 = set(v1)
versiunea2 = set(v2)

adaugate = versiunea2 - versiunea1
sterse = versiunea1 - versiunea2
comune = versiunea1 & versiunea2

print(adaugate)
print(sterse)
print(comune)
print(f"v2: +{len(adaugate)} / -{len(sterse)} / ={len(comune)}")

