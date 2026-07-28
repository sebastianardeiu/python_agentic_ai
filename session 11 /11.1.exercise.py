# =============================================================
# EXERCITII FUNCTII
# =============================================================
# Foloseste DOAR ce am invatat pana acum: variabile, tipuri,
# operatori, string-uri, liste, dict-uri, set-uri, tupluri,
# if/elif/else, for, while, si tot ce e in 11.functions.py.
# (Nu folosim *args / **kwargs - sesiunea urmatoare.)
# =============================================================


# 1. Functie care saluta
# ----------------------
# Defineste o functie  saluta()  care printeaza "Salut, lume!".
# Apoi cheama-o.

# Solutie:

def salut():
    print("Salut, lume")

salut()


# 2. Functie cu un parametru
# --------------------------
# Defineste  saluta_pe(nume)  care printeaza "Salut, <nume>!".
# Cheam-o pentru "Ana" si pentru "Horia".

# Solutie:

def salut_pe(nume):
    print(f"Salut, {nume}")

salut_pe("Ana")
salut_pe("Horia")


# 3. Suma a doua numere - return
# ------------------------------
# Defineste  aduna(a, b)  care RETURNEAZA suma. Foloseste-o pentru
# a calcula 3+5 si afiseaza rezultatul.

# Solutie:

def aduna(a, b):
    return a + b

print(int(aduna(3, 5)))


# 4. Patratul unui numar
# ----------------------
# Defineste  patrat(x)  care returneaza  x ** 2.
# Afiseaza patratul lui 7.

# Solutie:

def patrat(x):
    return x ** 2

print(patrat(7))


# 5. Cubul unui numar (lambda)
# ----------------------------
# Defineste  cub  ca o LAMBDA care intoarce  x ** 3.
# Afiseaza cubul lui 4.

# Solutie:

cub = lambda x: x ** 3
print(cub(4))


# 6. Verifica par sau impar
# -------------------------
# Defineste  este_par(n)  care returneaza  True / False
# in functie de paritate. Testeaza pe 4 si pe 7.

# Solutie:

def este_par(n):
    return True if n % 2 == 0 else False

print(este_par(4))
print(este_par(7))



# 7. Maximul a 2 numere
# ---------------------
# Defineste  maxim(a, b)  care returneaza valoarea mai mare
# (FARA sa folosesti max()).

# Solutie:

def maxim(a, b):
    if a > b:
        return a
    else:
        return b

print(maxim(77, 9))


# 8. Aria unui dreptunghi cu default
# ----------------------------------
# Defineste  aria(lung, lat=1)  care returneaza  lung * lat.
# Cheam-o cu un singur argument (lat va fi 1) si cu doua.

# Solutie:

def aria(lung, lat=1):
    return lung * lat

print(aria(5))
print(aria(14, 7))


# 9. Salutare cu mesaj configurabil
# ---------------------------------
# Defineste  saluta(nume, mesaj="Salut")  care printeaza:
#   "<mesaj>, <nume>!"
# Cheam-o:
#   - saluta("Ana")
#   - saluta("Horia", "Buna seara")
#   - saluta(nume="Geo", mesaj="Hi")

# Solutie:

def saluta(nume, mesaj="Salut"):
    print(f"{mesaj}, {nume}!")

saluta("Ana")
saluta("Horia", "Buna seara")
saluta(nume="Geo", mesaj="Hi")


# 10. Suma cifrelor
# -----------------
# Defineste  suma_cifrelor(n)  care returneaza suma cifrelor lui n.
# Sugestie: foloseste un while cu  % 10  si  // 10.

# Solutie:



def suma_cifrelor(n):
    suma = 0
    while n > 0:
        suma += n % 10
        n //= 10
    return suma

print(suma_cifrelor(1998))


# 11. Factorial
# -------------
# Defineste  factorial(n)  care returneaza  1 * 2 * 3 * ... * n.
# Pentru n = 0 returneaza 1.

# Solutie:

def factorial(n):
    rezultat = 1

    for i in range(1, n + 1):
        rezultat *= i

    return rezultat

print(factorial(0))
print(factorial(5))


# 12. Verifica daca un numar este prim
# ------------------------------------
# Defineste  este_prim(n) -> bool.
# (n trebuie sa fie >= 2 si sa nu se imparta exact la nici un 2..n-1)

# Solutie:

def este_prim(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

print(este_prim(7))
print(este_prim(9))
print(este_prim(2))


# 13. Min si max simultan (return tuplu)
# --------------------------------------
# Defineste  min_max(numere)  care returneaza un TUPLU (min, max).
# Apeleaz-o si despacheteaza in 2 variabile.

# Solutie:

def min_max(numere):
    return (min(numere), max(numere))

print(min_max([7, 3, 9, 1]))

a, b = min_max([7, 3, 9, 1])

print(a)
print(b)


# 14. Validare email
# ------------------
# Defineste  email_valid(email) -> bool.
# Reguli:
#   - exact UN @
#   - cel putin un . (in domeniu, nu e necesar sa verifici pozitia)
#   - cel putin 5 caractere

# Solutie:

def email_valid(email) -> bool:
    if email.count("@") == 1 in email and "." in email and len(email) >= 5:
        return True
    else:
        return False

print(email_valid("sebastian@gmail.com"))


# 15. Functii intr-un dict (calculator simplu)
# --------------------------------------------
# Defineste functii  add, sub, mul, div  (cele de baza).
# Pune-le intr-un dict cu cheile "+", "-", "*", "/".
# Apeleaza dict-ul pentru semn = "*", a = 6, b = 7. Afiseaza rezultatul.

# Solutie:

def add (a, b):
    return a + b

def sub (a, b):
    return a - b

def mult (a, b):
    return a * b

def div (a, b):
    return a / b

operatii = {

    "+": add,
    "-": sub,
    "*": mult,
    "/": div

}

print(operatii["*"](6, 7))
