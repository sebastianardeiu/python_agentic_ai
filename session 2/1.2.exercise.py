# =============================================================
# EXERCITII OPERATORI
# =============================================================
# Combina mai multi operatori, conversii si formatari
# pentru a rezolva mici probleme reale.
# =============================================================


# 1. Media a trei note
# --------------------
# Ai notele: nota1 = 8, nota2 = 9, nota3 = 7.
# Calculeaza media aritmetica si afiseaza-o cu f-string,
# in formatul:  "Media este: 8.0"

# Solutie:

nota1, nota2, nota3 = 8, 9, 7
media_aritmetica = (nota1 + nota2 + nota3) / 3
print(f"Media este: {media_aritmetica}")

# 2. Pretul cu TVA si discount
# ----------------------------
# Pret produs:    pret = 250 (lei)
# TVA:            21 %
# Discount:       10 %
# Calculeaza pretul final dupa aplicarea TVA, iar apoi
# a discountului. Afiseaza rezultatul.

# Solutie:

pret_produs = 250
Pret_TVA =  pret_produs * 1.21
Pret_final = Pret_TVA * 0.90
print(f" Pret_Final: {Pret_final}")


# 3. Conversie de timp
# --------------------
# Ai un total de  total_secunde = 7384.
# Calculeaza cate ORE, MINUTE si SECUNDE reprezinta
# (foloseste // si %) si afiseaza in formatul "2h 3m 4s".

# Solutie:

total_secunde = 7384
numar_ore = total_secunde // 3600
numar_minute =  total_secunde % 3600
numar_secunde = numar_minute % 60
numar_minute //= 60
print(f" 7384 secunde reprezinta: {numar_ore}h {numar_minute}m {numar_secunde}s")

# 4. Conversie temperatura
# ------------------------
# Avem  celsius = 36.6.
# Aplica formula:  F = C * 9/5 + 32
# Afiseaza rezultatul cu un text descriptiv.

# Solutie:

grade_celsius = 36.6
F = grade_celsius * 9 / 5 + 32
print(f" Temperatura in Fahrenheit este: {F:.2f}")

# 5. An bisect
# ------------
# Ai variabila  an = 2024.
# Un an este bisect daca:
#   (este divizibil cu 4 SI nu este divizibil cu 100)
#   SAU este divizibil cu 400.
# Afiseaza rezultatul (True / False) folosind doar
# operatori (fara if).

# Solutie:

variabila_an = 2024
an_bisect = variabila_an % 4 == 0
print(an_bisect)
nu_an_bisect = variabila_an % 100 == 1
print(nu_an_bisect)


# 6. Verificare interval
# ----------------------
# Avem  varsta = 27.
# Verifica daca varsta este in intervalul [18, 65]
# (inclusiv ambele capete) folosind operatori logici.
# Afiseaza rezultatul.

# Solutie:

varsta = 27
print(varsta >=18 and varsta <=65)


# 7. Distanta dintre doua puncte
# ------------------------------
# Avem doua puncte:  (x1, y1) = (1, 2)  si  (x2, y2) = (4, 6).
# Calculeaza distanta dintre ele cu formula:
#   d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
# Afiseaza rezultatul.

# Solutie:

x1, y1 = 1, 2
x2, y2 = 4, 6
distanta = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print(distanta)

# 8. Calcul BMI
# -------------
# Greutatea: kg = 78,    Inaltimea: m = 1.80
# Calculeaza indicele de masa corporala:  BMI = kg / (m ** 2)
# Afiseaza valoarea cu 2 zecimale folosind f-string:
#   f"{bmi:.2f}

# Solutie:

greutate = 78
inaltime = 1.80
BMI = greutate / (inaltime ** 2)
print(f" BMI este: {BMI:.2f}")


# 9. Pret pe produs
# -----------------
# La un magazin am cumparat 7 produse cu un cost total
# de 152 lei. Calculeaza pretul mediu pe produs (float)
# si afiseaza-l cu 2 zecimale.

# Solutie:

cost_total = 152
nr_produs = 7
pret_mediu = cost_total / nr_produs 
print(f" Pret mediu: {pret_mediu:.2f}")


# 10. Cifra unitatilor si zecilor
# -------------------------------
# Avem  numar = 4729.
# Foloseste % si // pentru a obtine:
#   - cifra unitatilor (ex: 9)
#   - cifra zecilor    (ex: 2)
#   - cifra sutelor    (ex: 7)
# Afiseaza fiecare valoare.

# Solutie:

numar = 4729
cifra_unitatilor = numar % 10
cifra_zecilor = numar // 10 % 10
cifra_sutelor = numar // 100 % 10
print(f" cifra unitatilor: {cifra_unitatilor}")
print(f" cifra zecilor: {cifra_zecilor}")
print(f" cifra sutelor: {cifra_sutelor}")


# 11. Aplicare succesiva de reduceri
# ----------------------------------
# Pret = 1000 lei. Aplica 3 reduceri succesive de 10%, 5%, 8%.
# Foloseste operatorul *= pentru a obtine pretul final.
# Afiseaza valoarea cu 2 zecimale.

# Solutie:

pret = 1000
pret *= 0.9
pret *= 0.95
pret *= 0.92
print(f" Pretul dupa reducere este: {pret:.2f}")


# 12. Cont bancar simplu
# ----------------------
# Pleaca de la  sold = 0.
# Realizeaza operatiile:
#   - depunere de 500
#   - retragere de 120
#   - depunere de 300
#   - dobanda de 2% (sold *= 1.02)
# Foloseste operatorii compusi (+=, -=, *=) si afiseaza soldul final
# cu 2 zecimale folosind f-string.

# Solutie:

sold = 0
sold += 500
sold -= 120
sold += 300
sold *= 1.02
print(f" Soldul final este: {sold:.2f}")
