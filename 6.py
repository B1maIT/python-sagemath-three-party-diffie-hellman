#Dmytro Stefko KY3
#Algorytm DH dla trzech uczestnikow

import random

#1. Generacja parametrow 
#wejscie:
#b – liczba bitow
#wyjscie:
#p – liczba pierwsza postaci p = 2n + 1
#n – liczba pierwsza, taka ze p = 2n + 1
#g – generator podgrupy rzedu n
def g_parametry(b):   
    p_ground = 2^(b - 1)
    p_top = 2^b - 1
    while True:
        p_random = randint(p_ground, p_top) 
        p = next_prime(p_random)
        if p > p_top:
            continue  #jesli p z poza zakresu,to probuj dalej
        n = (p - 1) // 2
        if is_prime(n):
            break  #p i n sa takie, ze p = 2n+1 i oba sa pierwsze

    F = GF(p)
    while True:
        g = F.random_element()
        if g.multiplicative_order() == n:
            break
    return p, n, g
#Po uruchomieniu prodramu(Funkcji): p = 719 , n = 359 , g = 499

#2. Generacja pary kluczy (prywatny, publiczny)
#wejscie: p, n, g
#wyjscie: priv – klucz prywatny, pub – klucz publiczny g^priv mod p (wyswietlany jest tylko klucz publiczny)
def g_klucze(p, n, g):
    priv = randint(2, n - 1)
    pub = power_mod(g, priv, p)
    return priv, pub
#Po uruchomieniu prodramu(Funkcji): A: klucz pub = 52, B: klucz pub = 236, C: klucz pub = 96

#3.Pierwsza runda - przekazanie kluczy i obliczenia
#wejscie: klucz prywatny, klucz publiczny od innego uczestnika, p
#wyjscie: wynik potegowania klucza publicznego do potegi klucza prywatnego mod p
def p_runda(priv, pub_sasiada, p):
    return power_mod(pub_sasiada, priv, p)

#4.Druga runda - obliczenie wspolnego klucza
#wejscie: klucz prywatny, wynik z pierwszej rundy, p
#wyjscie: wynik koncowy – wspolny klucz
def d_runda(priv, wartosc_z_pierwszej_rundy, p):
    return power_mod(wartosc_z_pierwszej_rundy, priv, p)
#Po uruchomieniu prodramu(Funkcji): Klucz A: 578, Klucz B: 578, Klucz C: 578

#Protokow (dzialanie)
b = 10
p, n, g = g_parametry(b)
print("Parametry: p =", p, ", n =", n, ", g =", g)

#Generacja kluczy
print("\nGeneracja kluczy:")
a_priv, A = g_klucze(p, n, g)
b_priv, B = g_klucze(p, n, g)
c_priv, C = g_klucze(p, n, g)

print("A: klucz pub =", A)
print("B: klucz pub =", B)
print("C: klucz pub =", C)

A1 = p_runda(a_priv, C, p)  # A dostaje C
B1 = p_runda(b_priv, A, p)  # B dostaje A
C1 = p_runda(c_priv, B, p)  # C dostaje B
KA = d_runda(a_priv, C1, p)
KB = d_runda(b_priv, A1, p)
KC = d_runda(c_priv, B1, p)

print("\nKlucz A:", KA)
print("Klucz B:", KB)
print("Klucz C:", KC)

if KA == KB == KC:
    print("Wspolny klucz jest poprawny:", KA)
else:
    print("Blad: Klucze nie sa rowne")

___________________________________________________________________________________________________
#Output:
#Parametry: p = 719 , n = 359 , g = 499

#Generacja kluczy:
#A: klucz pub = 52
#B: klucz pub = 236
#C: klucz pub = 96

#Klucz A: 578
#Klucz B: 578
#Klucz C: 578
#Wspolny klucz jest poprawny: 578
