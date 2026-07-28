# =============================================================
# SCOPE  -  unde este "vizibila" o variabila
# =============================================================
# Regula L E G B: Python cauta un nume IN ORDINE, se opreste la primul gasit.
#   L LOCAL     -> in functia curenta
#   E ENCLOSING -> in functia care o contine
#   G GLOBAL    -> la nivel de fisier
#   B BUILT-IN  -> nume din Python (print, len, range...)


# 1. LOCAL: ce creezi in functie (inclusiv parametrii) traieste doar acolo.

def calculeaza():
    rezultat = 42             # LOCALA, dispare dupa return
    print(rezultat)
    return rezultat

print(calculeaza())           # 42
# print(rezultat)               # NameError - nu exista in afara functiei


# 2. CITIRE globala: merge direct, fara nimic special.

app_name = 'Myapp'

def afiseaza_app():
    print(f"Ruleaza aplicatia {app_name}.")

afiseaza_app()              # Ruleaza aplicatia Myapp.
print(app_name)

# 3. SCHIMBARE globala: ai nevoie de `global`.
# Fara el,  total += 1  da UnboundLocalError (Python crede ca e local).

total = 0
def incrementeaza():
    global total
    total += 1
    print(total)


incrementeaza()  #1
incrementeaza()  #2
print(total)


# EXCEPTIE: modificarea in-place a unei liste/dict NU cere `global`.
# (reasignare = nume nou local | .append/[k]=.../.update = acelasi obiect)

log = []
def adauga_element(x):
    log.append(x)

adauga_element(1)
adauga_element(2)
print(log)


# 4. ENCLOSING: o functie pusa IN interiorul alteia.
# Functia interioara vrea sa SCHIMBE variabila celei exterioare -> `nonlocal`.
#   global   -> "e variabila de la nivel de fisier"
#   nonlocal -> "e variabila din functia de deasupra mea"


def creeaza_contor():
    n = 0                       # n apartine functiei creeaza_contor

    def incrementeaza():
        nonlocal n              # modifica n-ul de mai sus, nu unul nou
        n += 1
        print(n)
        return n
    return incrementeaza

contor = creeaza_contor()

print(contor(), contor(), contor())  # 1, 2, 3, -> n nu se reseteaza





# =============================================================
# DE RETINUT
# =============================================================
# - Citire globala: direct.  Schimbare globala: `global`.
# - Modificare in-place de lista/dict: nu cere `global`.
# - Schimbare in functia exterioara (closure): `nonlocal`.
# - Prefera RETURN in loc sa modifici globale.
# - Nu umbri built-in-uri (list, dict, str, sum, id...).
#
# =============================================================