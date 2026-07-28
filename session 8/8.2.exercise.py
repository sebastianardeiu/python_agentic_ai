# =============================================================
# EXERCITII  for
# =============================================================
# Mini-scenarii care combina for cu if/elif/else, dictionare,
# liste, set-uri, tupluri si string-uri.
# (NU folosim while - urmeaza in sesiunea urmatoare.)
# =============================================================


# 1. Frequency counter pe log
# ---------------------------
# Avem  loguri = ["INFO", "ERROR", "INFO", "WARN", "INFO", "ERROR", "DEBUG"].
# Construieste un dict cu numarul de aparitii pentru fiecare nivel.
# Sugestie:  freq[n] = freq.get(n, 0) + 1
# Afiseaza:
#   - dict-ul cu frecvente
#   - nivelul cel mai frecvent (folosind max + key=lambda)

# Solutie:

loguri = ["INFO", "ERROR", "INFO", "WARN", "INFO", "ERROR", "DEBUG"]
freq = {}

for aparitie in loguri:
    freq[aparitie] = freq.get(aparitie, 0) + 1
print(freq)

cel_mai_frecvent = max(freq, key=lambda x: freq[x])
print(cel_mai_frecvent)


# 2. Group-by - produse pe categorii
# ----------------------------------
# Avem o lista de tupluri (produs, categorie):
#   produse = [
#       ("laptop",     "electronice"),
#       ("mar",         "fructe"),
#       ("mouse",       "electronice"),
#       ("para",        "fructe"),
#       ("tastatura",   "electronice"),
#       ("banana",      "fructe"),
#   ]
# Construieste un dict {categorie: [lista produselor]}.

# Solutie:

produse = [
      ("laptop",     "electronice"),
      ("mar",         "fructe"),
      ("mouse",       "electronice"),
      ("para",        "fructe"),
      ("tastatura",   "electronice"),
      ("banana",      "fructe"),
]
grupat = {}

for produs, categorie in produse:
    if categorie not in grupat:
        grupat[categorie] = []
    grupat[categorie].append(produs)
print(grupat)


# 3. Validare emailuri pe lista
# -----------------------------
# Avem  emailuri = ["ana@x.com", "fara_at.com", "horia@@x.com",
#                   "george@y.com", "vlad@z"].
# Imparte-le in 2 liste:  valide  si  invalide.
# Reguli simple: are exact UN @ si contine ".".

# Solutie:

emailuri = ["ana@x.com", "fara_at.com", "horia@@x.com",
                   "george@y.com", "vlad@z"]

valide = []
invalide = []

for x in emailuri:
    if x.count("@") == 1 and "." in x:
        valide.append(x)
    else:
        invalide.append(x)
print(valide)
print(invalide)


# 4. Total cos cu reduceri pe categorie
# -------------------------------------
# Avem un cos in care fiecare produs are pret si categorie:
#   cos = [
#       ("laptop",     4500, "electronice"),
#       ("mar",          5,  "fructe"),
#       ("monitor",   1200,  "electronice"),
#       ("para",         3,  "fructe"),
#       ("ciocolata",   12,  "dulciuri"),
#   ]
# Reduceri:
#   - "electronice"  -> 10%
#   - "fructe"       -> 0%
#   - "dulciuri"     -> 5%
#   - alta categorie -> 0%
# Calculeaza si afiseaza totalul final cu reducerile aplicate (2 zecimale).

# Solutie:

cos = [
      ("laptop",     4500, "electronice"),
      ("mar",          5,  "fructe"),
      ("monitor",   1200,  "electronice"),
      ("para",         3,  "fructe"),
      ("ciocolata",   12,  "dulciuri"),
]

total = 0

for produs, pret, categorie in cos:
    if categorie == "electronice":
        pret_final = pret * 0.90   # -10%
    elif categorie == "dulciuri":
        pret_final = pret * 0.95   # -5%
    else:
        pret_final = pret          # 0% reducere

    total += pret_final

print(f"Pretul final = {total:.2f}")


# 5. Cautare cu break + for/else
# ------------------------------
# Avem o lista cu username-uri:
#   useri = ["ana", "horia", "george", "vlad", "maria"]
# Si cautam "vlad". Foloseste for/else:
#   - daca il gasesti -> printeaza "gasit la indexul X" si break
#   - daca termini bucla fara break -> printeaza "nu exista"

# Solutie:

useri = ["ana", "horia", "george", "vlad", "maria"]

cautat = "vlad"

for i, user in enumerate(useri):
    if user == cautat:
        print("gasit la indexul", i)
        break
else:
    print("nu exista")


# 6. Numara vocale si consoane
# ----------------------------
# Avem  text = "Programare in Python".
# Numara cate vocale ("aeiouAEIOU") si cate consoane (litere care
# NU sunt vocale si NU sunt spatii).
# Foloseste for + if/elif.

# Solutie:

text = "Programare in Python"

vocale = 0
consoane = 0

for x in text:
    if x in "aeiouAEIOU":
        vocale += 1
    elif x != " ":
        consoane += 1

print(vocale)
print(consoane)


# 7. Inversare manuala a unui string
# ----------------------------------
# Avem  text = "Python".
# Construieste un string NOU cu literele in ordine inversa,
# FARA slicing [::-1].
# Foloseste for + concatenare (atentie: string-ul e imutabil,
# se construieste prin reasignare).

# Solutie:

text = "Python"
invers = ""

for i in range(len(text) - 1, -1, -1):
    invers += text[i]
print(invers)


# 8. FizzBuzz - varianta clasica
# -------------------------------
# Pentru fiecare numar de la 1 la 20:
#   - daca este divizibil cu 3 SI cu 5  -> afiseaza "FizzBuzz"
#   - daca este divizibil DOAR cu 3      -> afiseaza "Fizz"
#   - daca este divizibil DOAR cu 5      -> afiseaza "Buzz"
#   - altfel                              -> afiseaza numarul

# Solutie:

for numar in range(1, 21):
    if numar % 3 == 0 and numar % 5 == 0:
        print("FizzBuzz")
    elif numar % 3 == 0:
        print("Fizz")
    elif numar % 5 == 0:
        print("Buzz")
    else:
        print(numar)


# 9. Acces in dict imbricat (dict de dict)
# -----------------------------------------
# Avem  servere = {
#       "web-01": {"cpu": 82, "ram": 70, "online": True},
#       "web-02": {"cpu": 35, "ram": 60, "online": True},
#       "db-01":  {"cpu": 90, "ram": 95, "online": False},
#       "cache-01": {"cpu": 22, "ram": 30, "online": True},
#   }
# Genereaza un raport pentru toate serverele:
#   - daca offline           -> "DOWN"
#   - cpu >= 90 sau ram >= 90 -> "CRITIC"
#   - cpu >= 70 sau ram >= 70 -> "WARN"
#   - altfel                  -> "OK"
# Afiseaza ca:  "<nume>: <stare>"

# Solutie:

servere = {
      "web-01": {"cpu": 82, "ram": 70, "online": True},
      "web-02": {"cpu": 35, "ram": 60, "online": True},
      "db-01":  {"cpu": 90, "ram": 95, "online": False},
      "cache-01": {"cpu": 22, "ram": 30, "online": True},
}

for a in servere:
    if servere[a]["online"] == False:
        print(f"{a}: DOWN")
    elif servere[a]["cpu"] >= 90 or servere[a]["ram"] >= 90:
        print(f"{a}: CRITIC")
    elif servere[a]["cpu"] >= 70 or servere[a]["ram"] >= 70:
        print(f"{a}: WARN")
    else:
        print(f"{a}: OK")


# 10. Detectare permisiuni lipsa per user
# ---------------------------------------
# Avem  necesare = {"read", "write", "delete"}.
# Avem useri si permisiunile lor:
#   useri = {
#       "ana":    {"read", "write", "delete"},
#       "horia":  {"read", "write"},
#       "george": {"read"},
#       "vlad":   {"read", "delete"},
#   }
# Pentru fiecare user afiseaza:
#   - "<user>: OK" daca are toate permisiunile
#   - "<user>: lipseste {set_lipsuri}" altfel
# Foloseste set difference.

# Solutie:

necesare = {"read", "write", "delete"}

useri = {
      "ana":    {"read", "write", "delete"},
      "horia":  {"read", "write"},
      "george": {"read"},
      "vlad":   {"read", "delete"},
}

for nume, permisiuni in useri.items():
    lipsuri = necesare - permisiuni

    if not lipsuri:
        print(f"{nume}: OK")
    else:
        print(f"{nume}: lipseste {lipsuri}")
