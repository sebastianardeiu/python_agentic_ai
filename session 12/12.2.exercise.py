# =============================================================
# EXERCITII *args / **kwargs / SCOPE
# =============================================================
# =============================================================
from operator import truediv


# 1. Bon de cumparaturi cu oricate produse
# ----------------------------------------
# La casa de marcat nu stii dinainte cate produse cumpara clientul.
# Defineste  bon(*preturi)  care primeste ORICATE preturi si intoarce
# un dict cu:
#   "produse" (cate au fost), "total" (suma lor), "media" (pretul mediu)
# Daca nu se scaneaza nimic, toate sunt 0 (atentie sa nu imparti la 0).
# Testeaza cu 3 produse si cu zero produse.

# Solutie:

def bon(*preturi):
    produse = len(preturi)
    total = sum(preturi)

    if produse == 0:
        media = 0
    else:
        media = total / produse

    return {
        "produse": produse,
        "total": total,
        "media": media
    }

print(bon(5, 10, 15))
print(bon())


# 2. Profil de client cu campuri optionale
# ----------------------------------------
# La inregistrare un client da NUMELE (obligatoriu) si, optional, orice
# alte detalii (email, telefon, oras...).
# Defineste  creeaza_profil(nume, **detalii)  care intoarce un dict cu
# numele + toate detaliile extra primite.
# Testeaza cu un client care da doar numele si unul care da mai multe.

# Solutie:

def creeaza_profil(nume, **detalii):
    return {
        "Nume": nume,
        "Detalii": detalii
    }

print(creeaza_profil("Sebastian"))
print(creeaza_profil("Albert", email = "albert@gmail.com", telefon = "0773991678", oras = "Timisoara"))


# 3. Tabela de scor - cine castiga?
# ----------------------------------
# La un joc, fiecare jucator are un scor. Defineste
#   castigator(**scoruri)
# care primeste perechi de forma  jucator=scor  si intoarce numele
# jucatorului cu scorul cel mai mare.
# Daca nu primeste niciun jucator, intoarce None.
# Sugestie:  max(scoruri, key=lambda nume: scoruri[nume]).

# Solutie:

def castigator(**scoruri):
    if not scoruri:
        return None
    else:
        return max(scoruri, key=lambda nume: scoruri[nume])

print(castigator(Ana=120, Horia=95, Marius=150))
print(castigator())


# 4. Setarile aplicatiei: valori implicite + ce schimba userul
# ------------------------------------------------------------
# O aplicatie are setari implicite, dar userul poate suprascrie unele.
# Defineste  setari(**modificari)  care porneste de la un dict de valori
# implicite si aplica peste el modificarile primite (restul raman default).
# Testeaza fara modificari si cu cateva modificari.

# Solutie:

def setari(**modificari):
    implicite =  {
        "Nume": "Sebastian",
        "Oras": "Timisoara",
        "Telefon": "0775689123",
    }
    implicite.update(modificari)
    return implicite

print(setari())
print(setari(Nume = "Darius", Oras = "Arad", Telefon = "889946521"))


# 5. Total vanzari pe ziua curenta (variabila globala)
# ----------------------------------------------------
# Vrei sa tii minte cat ai vandut pana acum, intr-o variabila GLOBALA.
# Defineste:
#   total_vanzari = 0   (in afara functiei)
#   inregistreaza_vanzare(suma) -> adauga suma la total si intoarce noul total
# Pentru ca REASIGNEZI variabila globala (total = total + ...), ai nevoie
# de cuvantul `global` la inceputul functiei (altfel -> UnboundLocalError).

# Solutie:

total_vanzari = 0

def inregistreaza_vanzare(suma):
    global total_vanzari
    total_vanzari = total_vanzari + suma
    return total_vanzari

print(inregistreaza_vanzare(6))
print(inregistreaza_vanzare(10))
print(inregistreaza_vanzare(4))


# 6. Comanda la restaurant (normal + *args + **kwargs impreuna)
# -------------------------------------------------------------
# Defineste  comanda(masa, *feluri, **optiuni)  unde:
#   masa    -> numarul mesei (obligatoriu)
#   feluri  -> oricate preparate (pozitionale)
#   optiuni -> detalii care pot lipsi (livrare, observatii...)
# Functia printeaza un rezumat al comenzii.
# Atentie la ORDINEA in semnatura: parametri normali -> *args -> **kwargs.

# Solutie:

def comanda(masa, *feluri, **optiuni):
    return f"Numarul mesei: {masa}, A comandat: {feluri}, Detalii: {optiuni}"

print(comanda(6, "ceafa cu cartofi", "ciorba de perisoare" , livrare = "curier", observatii = "cat mai repede"))
print(comanda(47, "salam de biscuiti", "papanasi", livrare = "ridicare", observatii = "papanasii cu ciocolata"))


# 7. Pipeline de curatare a unui text (slug pentru un titlu)
# ----------------------------------------------------------
# Vrei sa transformi un titlu intr-un "slug" pentru URL, trecandu-l prin
# mai multi pasi, in ordine.
# Defineste  proceseaza(text, *pasi)  care aplica pe rand fiecare functie
# din "pasi", fiecare primind rezultatul celei dinainte.
# Testeaza cu: elimina spatiile de la capete, litere mici, spatiile -> "-".

# Solutie:

def proceseaza(text, *pasi):
    rezultat = text

    for functie in pasi:
        rezultat = functie(rezultat)

    return rezultat

denumire = "   Salut Lume Mare   "

slug = proceseaza( denumire,str.strip, str.lower, lambda s: s.replace(" ", "-"))

print(slug)


# 8. Uneste mai multe liste de invitati
# -------------------------------------
# Organizezi un eveniment si primesti mai multe liste de invitati de la
# persoane diferite. Defineste  invitati_unici(*liste)  care primeste
# ORICATE liste de nume si intoarce o singura lista, sortata si FARA
# dubluri (acelasi nume nu apare de doua ori).
# Sugestie: aduna totul intr-un set, apoi sorted(...).

# Solutie:

def invitati_unici(*liste):
    toti = []

    for nume in liste:
        toti.extend(nume)

    return sorted(set(toti))

print(invitati_unici(
    ["Mihai", "Marian"],
    ["Sebastian", "Darius", "Mihai"],
    ["George", "Bogdan", "Marian"]
))

# 9. Validarea unui formular cu mai multe reguli
# ----------------------------------------------
# La un formular ai mai multe reguli de verificat pentru aceeasi valoare.
# Fiecare regula e o FUNCTIE care intoarce (True, "") daca trece, sau
# (False, "mesaj de eroare") daca pica.
# Defineste  verifica(valoare, *reguli)  care intoarce lista mesajelor de
# eroare (lista goala daca totul e ok).
# Apoi scrie 3 reguli pentru o parola: lungime, cifra, litera mare.

# Solutie:

def verifica(valoare, *reguli):
    erori = []

    for regula in reguli:
        ok, mesaj = regula(valoare)
        if not ok:
            erori.append(mesaj)

    return erori


def regula_lungime(p):
    if len(p) >= 6:
        return True, ""
    else:
        return False, "Parola trebuie sa aiba minim 6 caractere"

def regula_cifra(parola):
    for c in parola:
        if c.isdigit():
            return True, ""
    return False, "Parola trebuie sa contina o cifra"

def regula_litera_mare(p):
    for l in p:
        if l.isupper():
            return True, ""
        else:
            return False,  "Parola trebuie sa contina o litera mare"


print(verifica("abc"))
print(verifica("Abc123"))
print(verifica("Ab1"))


# 10. Numara vizitatorii UNICI ai unui site
# -----------------------------------------
# Vrei sa stii cati vizitatori UNICI a avut site-ul (acelasi IP nu se
# numara de doua ori). Tii un set cu IP-urile deja vazute.
# Defineste:
#   viziteaza(ip)     -> True daca e prima oara cand vezi acest IP, altfel False
#   nr_vizitatori()   -> cati vizitatori unici sunt pana acum
# Pentru .add() pe set NU ai nevoie de "global" (modifici lista in-place).

# Solutie:

ip_vazut = set()
vizitatori_unici = []
def viziteaza(ip):
    if ip not in ip_vazut:
        ip_vazut.add(ip)
        return True
    else:
        return False

def nr_vizitatori():
    return len(ip_vazut)


print(viziteaza("192.168.1.1"))
print(viziteaza("192.168.1.2"))
print(viziteaza("192.168.1.1"))

print(nr_vizitatori())


