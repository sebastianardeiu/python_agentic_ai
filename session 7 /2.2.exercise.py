# =============================================================
# EXERCITII  if / elif / else
# =============================================================

# (NU folosim for / while - nu le-am invatat inca.)
# =============================================================


# 1. Validare email cu mesaje clare
# ---------------------------------
# Avem  email = "ana@@example".
# Verifica IN ORDINE si afiseaza primul mesaj care se potriveste:
#   - "lipseste @"            daca nu contine @
#   - "prea multi @"          daca contine mai mult de un @
#   - "lipseste ."            daca nu contine .
#   - "prea scurt"            daca are mai putin de 5 caractere
#   - "valid"                 altfel

# Solutie:

email = "ana@@example"

if "@" not in email:
    print("lipseste @")
elif email.count("@") > 1:
    print("prea multi @")
elif "." not in email:
    print("lipseste .")
elif len(email) < 5:
    print("prea scurt")
else:
    print("valid")


# 2. Mesaj pentru cod HTTP cu fallback
# ------------------------------------
# Avem un dict de coduri:
#   coduri = {200: "OK", 301: "Moved", 404: "Not Found", 500: "Server Error"}
# Si un cod primit:  cod = 418
# Daca codul este in dict -> afiseaza  "<cod>: <mesaj>"
# Altfel -> afiseaza "Cod necunoscut: <cod>"

# Solutie:

coduri = {200: "OK", 301: "Moved", 404: "Not Found", 500: "Server Error", 418: "Bravo Seba"}
cod = 418

if cod in coduri:
    print(f"{cod}: {coduri[cod]}")
else:
    print(f"Cod necunosut: {cod}")
#AM ADAUGAT VALOAREA IN DICTIONAR PENTRU A VEDEA CUM FUNCTIONEAZA


# 3. BMI cu interpretare
# ----------------------
# Avem  greutate = 78  si  inaltime = 1.78.
# Calculeaza  bmi = greutate / (inaltime ** 2)
# Apoi clasifica:
#   - bmi < 18.5         -> "subponderal"
#   - bmi < 25           -> "normal"
#   - bmi < 30           -> "supraponderal"
#   - altfel             -> "obez"
# Afiseaza:  "BMI = X.XX -> categorie"

# Solutie:

greutate = 78
inaltime = 1.78
bmi = greutate / (inaltime ** 2)
rezultat = ""

if bmi < 18.5:
    rezultat = "subponderal"
elif bmi < 25:
    rezultat = "normal"
elif bmi < 30:
    rezultat = "supraponderal"
else:
    rezultat = "obez"

print(f"BMI = {bmi:.2f} -> {rezultat}")



# 4. Login (multi-criteriu)
# -------------------------
# Avem un "registru" de useri:
#   useri = {
#       "ana":   {"parola": "abc12345", "blocat": False},
#       "horia": {"parola": "qwerty12", "blocat": True},
#   }
# Si un input:  username = "ana", parola_intrare = "abc12345"
# Verifica:
#   - daca username NU exista -> "user inexistent"
#   - daca user este blocat   -> "cont blocat"
#   - daca parola nu se potriveste -> "parola gresita"
#   - altfel -> "login reusit pentru <username>"

# Solutie:

useri = {
      "ana":   {"parola": "abc12345", "blocat": False},
      "horia": {"parola": "qwerty12", "blocat": True},
}
username = "ana"
parola_intrare = "abc12345"

if username not in useri:
    print("user inexistent")
elif useri[username]["blocat"] == True:
    print("cont blocat")
elif useri[username]["parola"] != parola_intrare:
    print("parola gresita")
else:
    print(f"login reusit pentru {username}")


# 5. Disponibilitate username
# ---------------------------
# Avem o lista de username-uri deja folosite:
#   existente = {"ana", "horia", "george", "vlad", "maria"}
# Si un username dorit:  dorit = "Horia "
# Pasi:
#   - curata-l: .strip().lower()
#   - daca este SUB 3 caractere -> "prea scurt"
#   - daca contine SPATIU -> "spatii nepermise"
#   - daca este in `existente` -> "deja folosit"
#   - altfel -> "disponibil"

# Solutie:

existente = {"ana", "horia", "george", "vlad", "maria"}
dorit = "Horia "
curatare = dorit.strip().lower()

if len(curatare) < 3:
    print("prea scurt")
elif " " in curatare:
    print("spatii nepermise")
elif curatare in existente:
    print("deja folosit")
else:
    print("disponibil")


# 6. Recomandare film (varsta + gen)
# ----------------------------------
# Avem  varsta = 14  si  gen = "horror".
# Reguli:
#   - "kids"     -> oricine
#   - "general"  -> minim 6
#   - "horror"   -> minim 16
#   - "documentar" -> oricine
#   - alt gen    -> "gen necunoscut"
# Decide si afiseaza "permis" / "interzis" / "gen necunoscut".

# Solutie:

varsta = 14
gen = "horror"

rezultat = ""

if gen == "kids":
    rezultat = "permis"

elif gen == "general":
    if varsta >= 6:
        rezultat = "permis"
    else:
        rezultat = "interzis"

elif gen == "horror":
    if varsta >= 16:
        rezultat = "permis"
    else:
        rezultat = "interzis"

elif gen == "documentar":
    rezultat = "permis"

else:
    rezultat = "gen necunoscut"

print(rezultat)


# 7. Calcul taxa progresiv (transe de venit)
# ------------------------------------------
# Avem  venit = 7500.
# Transe (lunare):
#   - <= 2000       -> 0% taxa
#   - <= 5000       -> 10% pe ce depaseste 2000
#   - <= 10000      -> 10% pe (5000-2000) + 20% pe ce depaseste 5000
#   - peste 10000   -> 10% pe (5000-2000) + 20% pe (10000-5000) + 30% pe ce depaseste 10000
# Calculeaza si afiseaza taxa cu 2 zecimale.

# Solutie:

venit = 7500
calcul = 0

if venit <= 2000:
    calcul = 0

elif venit <= 5000:
    calcul = (venit - 2000) * 0.10

elif venit <= 10000:
    calcul = (5000 - 2000) * 0.10 + (venit - 5000) * 0.20

elif venit > 10000:
    calcul = (5000 - 2000) * 0.10 + (10000 - 5000) * 0.20 + (venit - 10000) * 0.30

print(f"calcul = {calcul:.2f}")


# 8. Detectare tip fisier dupa extensie
# -------------------------------------
# Avem  fisier = "raport.PDF".
# Curata-l (lower) si decide:
#   - .pdf, .docx, .txt        -> "document"
#   - .png, .jpg, .jpeg, .gif   -> "imagine"
#   - .mp4, .mov, .avi          -> "video"
#   - .zip, .tar, .gz           -> "arhiva"
#   - altceva                    -> "necunoscut"
# Sugestie: foloseste .endswith() in if/elif.

# Solutie:

fisier = "raport.PDF"

fisier = fisier.lower()

if fisier.endswith((".pdf", ".docx", ".txt")):
    print("document")

elif fisier.endswith((".png", ".jpg", ".jpeg", ".gif")):
    print("imagine")

elif fisier.endswith((".mp4", ".mov", ".avi")):
    print("video")

elif fisier.endswith((".zip", ".tar", ".gz")):
    print("arhiva")

else:
    print("necunoscut")


# 9. Status server complet (dict imbricat + if)
# ----------------------------------------------
# Avem  server = {
#     "nume": "web-01",
#     "cpu":  82,           # procent
#     "ram":  77,           # procent
#     "disk": 91,           # procent
#     "online": True,
# }
# Reguli:
#   - daca offline -> "DOWN"
#   - daca disk >= 90 sau cpu >= 90 sau ram >= 90 -> "CRITIC"
#   - daca disk >= 75 sau cpu >= 75 sau ram >= 75 -> "WARN"
#   - altfel -> "OK"
# Afiseaza un mesaj "<nume>: <stare>"

# Solutie:

server = {
    "nume": "web-01",
    "cpu":  82,
    "ram":  77,
    "disk": 91,
    "online": True,
}

stare = ""

if server["online"] is False:
    stare = "DOWN"

elif server["disk"] >= 90 or server["cpu"] >= 90 or server["ram"] >= 90:
    stare = "CRITIC"

elif server["disk"] >= 75 or server["cpu"] >= 75 or server["ram"] >= 75:
    stare = "WARN"

else:
    stare = "OK"

print(f"{server["nume"]}: {stare}")



# 10. Cupon de reducere - validare
# --------------------------------
# Avem un set de cupoane valide si datele de intrare:
#   cupoane = {"PRIMA10", "BLACKFRIDAY", "SUMMER25"}
#   cupon_user = "blackfriday"
#   total_cos = 250
# Reguli:
#   - cuponul trebuie comparat case-INsensitive cu cele din set
#     (sugestie:  cupon_user.upper() in cupoane)
#   - cosul trebuie sa fie >= 100 lei pentru a accepta cupon
# Daca toate sunt OK -> aplica 15% reducere si afiseaza pretul final.
# Altfel -> afiseaza motivul ("cupon invalid" sau "cos prea mic").

# Solutie:

cupoane = {"PRIMA10", "BLACKFRIDAY", "SUMMER25"}
cupon_user = "blackfriday"
total_cos = 250

cupoane = {"PRIMA10", "BLACKFRIDAY", "SUMMER25"}
cupon_user = "blackfriday"
total_cos = 250

if cupon_user.upper() in cupoane:

    if total_cos >= 100:
        pret_final = total_cos * 0.85
        print(pret_final)

    else:
        print("cos prea mic")

else:
    print("cupon invalid")



# 11. Statistici cos in functie de prag
# -------------------------------------
# Avem un cos:
#   cos = {"laptop": 4500, "mouse": 79, "tastatura": 199, "monitor": 1200}
# Calculeaza:
#   - total = sum(cos.values())
# Decide nivelul:
#   - total < 100   -> "free shipping NU se aplica"
#   - total < 500   -> "free shipping standard"
#   - altfel        -> "free shipping express"
# Afiseaza un raport.

# Solutie:

cos = {"laptop": 4500, "mouse": 79, "tastatura": 199, "monitor": 1200}

total = sum(cos.values())

if total < 100:
    status = "free shipping NU se aplica"

elif total < 500:
    status = "free shipping standard"

else:
    status = "free shipping express"

print("Total:", total)
print("Status:", status)


# 12. Permisiuni minime pentru o actiune
# --------------------------------------
# Avem permisiunile unui user:
#   permisiuni = {"read", "write"}
# Si o lista de actiuni dorite, fiecare cu permisiunile necesare:
#   - actiune: "edit_articol"   -> are nevoie de  {"read", "write"}
#   - actiune: "publish"        -> are nevoie de  {"read", "write", "publish"}
#   - actiune: "stergere_user"  -> are nevoie de  {"read", "delete"}
# Pentru actiunea  ceruta = "publish",  decide:
#   - "permis" daca permisiunile contin tot ce trebuie (issubset)
#   - "lipseste: {set_ce_lipseste}"  altfel
# Sugestie:
#   nevoie = {"read", "write", "publish"}
#   if nevoie.issubset(permisiuni): ...
#   altfel: lipsesc = nevoie - permisiuni

# Solutie:

permisiuni = {"read", "write"}

actiuni = {
    "edit_articol": {"read", "write"},
    "publish": {"read", "write", "publish"},
    "stergere_user": {"read", "delete"}
}

actiune = "publish"
nevoie = actiuni[actiune]

if nevoie.issubset(permisiuni):
    print("permis")
else:
    lipseste = nevoie - permisiuni
    print("lipseste:", lipseste)



