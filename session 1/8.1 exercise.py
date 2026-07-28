# 1. Conversie de la int la float
# Defineste un numar intreg si converteste-l in float. Afiseaza rezultatul.

numar = 7
numar_float = float(numar)
print(numar_float)

# 2. Conversie de la float la int
# Defineste un numar zecimal si converteste-l in intreg. Afiseaza rezultatul.

numar_float = 7.5
numar_int = int(numar_float)
print(numar_int)

# 3. Conversie de la string la int
# Defineste un string numeric si transforma-l in intreg. Afiseaza tipul variabilei inainte si dupa conversie.

denumire = '8'
numarul = int(denumire)
print(numarul)

# 4. Conversie de la int la string
# Defineste un numar intreg si converteste-l in string. Concateaneaza-l cu un alt text si afiseaza rezultatul.

numar_text = 5
textul = str(numar_text)
print(textul)

# 5. Conversie de la string la float
# Defineste un string care contine un numar zecimal si converteste-l in float. Afiseaza rezultatul.

textul_meu = '6.9'
textul_flaot = float(textul_meu)
print(textul_flaot)

# 6. Conversie de la boolean la int
# Defineste doua variabile booleene (True si False) si converteste-le in intregi.

boolean = True
numar = int(boolean)
print(numar)

# 7. Conversie de la int la boolean
# Defineste un numar intreg si converteste-l in boolean. Afiseaza rezultatul.

numarul = 0
boolean = bool(numarul)
print(boolean)

# 8. Conversie combinata
# Defineste un string numeric si converteste-l mai intai in int, apoi in float si boolean. Afiseaza rezultatele.

textul = '1'
numar = int(textul)
decimalu = float(numar)
adevarat = bool(decimalu)
print(adevarat)