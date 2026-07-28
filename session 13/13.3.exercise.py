# =============================================================
# EXCEPTII
# =============================================================
from pprint import PrettyPrinter


# 1. try / except TIP  -  evita impartirea la zero
# ------------------------------------------------
# CONTEXT: calculezi pretul mediu pe produs dintr-un cos.
# CERINTA: scrie  pret_mediu(total, nr_produse)  care intoarce
#          total / nr_produse, dar daca cosul e gol (nr_produse == 0)
#          intoarce 0 in loc sa crape (prinde ZeroDivisionError).

# Solutie:

def pret_mediu(total, nr_produse):
        try:
            total / nr_produse
        except ZeroDivisionError:
            return 0
        return total / nr_produse

print(pret_mediu(total = 10, nr_produse = 0))


# 2. except TIP as e  -  citeste mesajul erorii
# ---------------------------------------------
# CONTEXT: utilizatorul completeaza varsta intr-un formular.
# CERINTA: scrie  parseaza_varsta(text)  care intoarce int(text).
#          Daca textul nu e numar, prinde ValueError, printeaza mesajul
#          erorii cu `as e` si intoarce None.

# Solutie:

def parseaza_varsta(text):
    try:
        return int(text)
    except ValueError as e:
        print(e)
        return None

print(parseaza_varsta("zece"))


# 3. PATTERN "incearca, altfel default"  (+ tuplu de tipuri)
# ----------------------------------------------------------
# CONTEXT: vrei cantitatea ca numar, dar inputul poate fi orice.
# CERINTA: scrie  ca_int(text, default=1)  care intoarce int(text),
#          iar daca nu se poate (ValueError SAU TypeError) intoarce
#          valoarea default.

# Solutie:

def ca_int(text, default=1):
    try:
        return int(text)
    except (ValueError, TypeError):
        return default

print(ca_int("douazeci"))
print(ca_int("20"))
print(ca_int("adiosamigos", 77))


# 4. KeyError  -  citire sigura dintr-un raspuns JSON
# ---------------------------------------------------
# CONTEXT: un API iti da un dict, dar uneori lipsesc campuri.
# CERINTA: scrie  ia_nume(raspuns)  care intoarce raspuns["name"];
#          daca cheia lipseste, prinde KeyError si intoarce "anonim".

# Solutie:

def ia_nume(raspuns):
    try:
       return raspuns["name"]
    except KeyError:
        return "anonim"

print(ia_nume({"name": "Altair"}))
print(ia_nume({}))


# 5. MAI MULTE except + ORDINEA (specific -> general)
# ---------------------------------------------------
# CONTEXT: procesezi un raspuns si calculezi un raport.
# CERINTA: scrie  raport(date)  care face  100 / date["scor"]  si
#          intoarce rezultatul. Trateaza, IN ACEASTA ORDINE:
#            - KeyError          -> "lipseste 'scor'"
#            - ZeroDivisionError -> "scor zero"
#            - Exception         -> f"alta eroare: {e}"  (plasa de siguranta)

# Solutie:

def raport(date):
    try:
        return 100 / date["scor"]
    except KeyError:
        return "lipseste 'scor'"
    except ZeroDivisionError:
        return "scor zero"
    except Exception as e:
        return f"alta eroare: {e}"

print(raport({"scor": 10}))
print(raport({"scor": 0}))
print(raport({}))
print(raport(10))




# 6. TUPLU de exceptii  -  aduna doar valorile valide
# ---------------------------------------------------
# CONTEXT: primesti o lista cu valori amestecate dintr-un formular.
# CERINTA: scrie  suma_valida(valori)  care aduna int-urile posibile.
#          Pentru fiecare valoare care da (ValueError, TypeError),
#          printeaza ca o sari si continui.

# Solutie:


def suma_valida(valori):
    total = 0

    for valoare in valori:
        try:
            total += int(valoare)
        except (ValueError, TypeError):
            print(f"Sar peste: {valoare}")

    return total

print(suma_valida([10, 8, "sase", 9, "optsprezece", 22, 87, 69]))
print(suma_valida(["noua"]))


# 7. raise  -  arunca propria exceptie
# ------------------------------------
# CONTEXT: nu accepti o varsta negativa la inregistrare.
# CERINTA: scrie  seteaza_varsta(v)  care, daca v < 0, arunca
#          ValueError cu un mesaj clar PENTRU OM; altfel intoarce v.
#          Apoi apeleaz-o intr-un try/except si printeaza mesajul.

# Solutie:

def seteaza_varsta(v):
    if v < 0:
        raise ValueError("Varsta trebuie sa fie pozitiva")
    return v

try:
    print(seteaza_varsta(-20))
except ValueError as e:
    print(e)


# 8. re-raise  -  prinde, logheaza, arunca mai departe
# ----------------------------------------------------
# CONTEXT: vrei sa LOGHEZI o eroare de plata, dar tot s-o lasi sa urce
#          ca s-o trateze codul de mai sus.
# CERINTA: scrie  proceseaza_plata(suma)  care face  100 / suma; la
#          ZeroDivisionError printeaza "[log] plata esuata: ..." si
#          re-arunca aceeasi exceptie cu  raise  (fara argument).

# Solutie:

# def proceseaza_plata(suma):
#     try:
#         return 100 / suma
#     except ZeroDivisionError as e:
#         print(f"[log] plata esuata: {e}")
#         raise
#
# print(proceseaza_plata(0))


# 9. TOTUL LA UN LOC  -  raport de procesare in masa
# ---------------------------------------------------
# CONTEXT: procesezi un cos brut; unele produse au pretul stricat sau lipsa.
# CERINTA: scrie  totalizeaza(items)  unde fiecare item e un dict cu cheia
#          "pret" (string). Aduna preturile valide si intoarce un dict:
#            {"total": <suma>, "ok": <nr valide>, "erori": [<mesaje>]}
#          Foloseste KeyError (lipsa "pret"), ValueError (pret ne-numar) si
#          `else` ca sa numeri doar succesele.

# Solutie:

def totalizeaza(items):
    total = 0
    ok = 0
    erori = []

    for item in items:
        try:
            pret = float(item["pret"])
            total += pret
        except KeyError:
            erori.append("lipsa pret")
        except ValueError:
            erori.append(f"pret invalid: {item.get('pret')}")
        else:
            ok += 1

    return {
        "total": total,
        "ok": ok,
        "erori": erori
    }


items = [
    {"pret": "10"},
    {"pret": "abc"},
    {},
    {"pret": "5"}
]
rezultat = totalizeaza(items)
print(rezultat)