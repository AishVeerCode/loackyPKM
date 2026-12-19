---
status: permanent
type: reference
area: education
related: ["[[Lezione 1 - Introduzione a Python ed Espressioni Numeriche]]", "[[Lezione 2 - Variabili Assegnazione Input e Output]]", "[[Lezione 3 - Stringhe Metodi e Slicing]]", "[[Lezione 4 - Ciclo For Sequenze e Variabili Accumulatore]]", "[[Lezione 5 - Condizioni e Istruzione If]]", "[[Lezione 6 - Funzioni Parametri Scope ed Esercizi Algoritmici]]", "[[Lezione 7 - Ciclo While Iterazioni Indefinite e Sentinella]]", "[[Lezione 8.1 - Istruzioni Break e Continue nei Cicli]]", "[[Lezione 8.2 - Tipologie ed Individuazione degli Errori]]", "[[Lezione 9 - Liste Sequenze Mutabili e Operazioni]]", "[[Lezione 10 - Modello di Memoria Stack Heap e Oggetti Mutabili]]", "[[Lezione 11 - Tuple Argomenti Variabili e Insiemi]]", "[[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]]", "[[Lezione 13 - Dizionari Coppie Chiave Valore e Strutture Complesse]]", "[[Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re]]", "[[Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione]]", "[[Lezione 14.3 - Caratteri Speciali Quantificatori e Sequenze di Escape]]", "[[Lezione 15 - Gestione delle Eccezioni Try Except e Raise]]", "[[Teoria di programmazione]]", "[[University]]"]
aliases: ["Comandi", "Comandi Python", "Prontuario Sintassi Lezioni 1-15"]
source: ["Lezione 1 - Introduzione.ipynb", "Lezione 2 - Variabili.ipynb", "Lezione 3 - Stringhe.ipynb", "Lezione 4 - Ciclo 'for'.ipynb", "Lezione 5 - Commandi if.ipynb", "Lezione 6 - Funzioni.ipynb", "Lezione 7 - Ciclo 'while'.ipynb", "Lezione 8.1 - Break and Continue.ipynb", "Lezione 8.2 - Error Correction.ipynb", "Lezione 9 - Liste.ipynb", "Lezione 10 - Memoria Notebook.ipynb", "Lezione 11 - Tuple_Insiemi.ipynb", "Lezione 12 - File.ipynb", "Lezione 13 - Dizionari.ipynb", "Lezione 14.1 - EspressioniRegolari.ipynb", "Lezione 14.2 - EspressioniRegolariLight.ipynb", "Lezione 14.3 - CaratteriSpeciali.ipynb", "Lezione 15 - Eccezioni.ipynb"]
title: "Comandi"
date: '2026-10-15'
updated: '2026-12-19T22:50'
tags: [education/university, education/programmazione, education/comandi]
summary: "Prontuario del codice, della sintassi e dei comandi Python utilizzati nelle lezioni da 1 a 15 senza commenti esplicativi."
---

[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Comandi]]

# Comandi

## Lezione 1

```python
+
-
*
/
//
%
**
```

```python
1 + 5
1.0 + 5
7 * (5 + 2)
21 ** 31
2 / 5
6 / 2
6 // 3
6 // 4
-2 // 3
5 % 2
15 % 12
```

```python
'stringa con apici singoli'
"stringa con doppi apici"
'Il mio amico ha detto "Salve a tutti!" con voce sicura'
'prova' + ' ' + 'del nove'
'ciao ' * 5
```

```python
secondi = 137
minuti = secondi // 60
resto = secondi % 60
print(secondi, 'secondi =', minuti, 'minuti e', resto, 'secondi')
```

---

## Lezione 2

```python
raggio = 2.0
area = raggio * raggio * 3.14
print(area)
```

```python
print(-3.2)
print('-3.2')
print(4 * 3)
print("moltiplicando 4.5 con 3.7 ottengo:", 4.5 * 3.7)
```

```python
var1 = 'ciao'
print(var1)
var2 = var1 * 4
print(var2)
```

```python
area = 5
print("ora area vale:", area)
area = 99
print("dopo l'assegnazione area vale :", area)
```

```python
input()
input('Inserisci un dato: ')
```

```python
n = int(input('Inserisci un intero: '))
r = float(input('Inserisci un reale: '))
s = str(123)
```

```python
float('3.55')
int('45')
str(45.6)
```

```python
raggio = input('Inserisci il valore del raggio: ')
raggio = float(raggio)
area = raggio * raggio * 3.14
print('raggio =', raggio, 'area =', area)
```

```python
giorno = 12
mese = 10
anno = 2010
print(giorno, '/', mese, '/', anno, sep='')
print(str(giorno) + '/' + str(mese) + '/' + str(anno))
```

---

## Lezione 3

```python
\
\n
\t
\b
\'
\"
\\
```

```python
print(5, \
      6)

x = 'prima \
prova\b \n\ndi una \t riga nuova con tabulazione e caratteri speciali \', \" e \\'
print(x)
```

```python
len(s)
```

```python
s[0]
s[1]
s[-1]
s[-2]
```

```python
s[i:j]
s[:j]
s[i:]
s[:]
s[i:j:k]
s[::-1]
s[-1:-len(s)-1:-1]
```

```python
range(stop)
range(start, stop)
range(start, stop, step)
list(range(i, j, n))
```

```python
s.lower()
s.upper()
```

```python
s.count('a')
s.count('lo')
s.count('')
```

```python
s.find('o')
s.find('olo')
s.find('o', start)
s.find('o', start, end)
s.rfind('o')
```

```python
s.replace('l', 'r')
s.replace('l', 'r', 2)
s.replace('Pa', 'Colla')
s.replace('a', '')
```

```python
s.strip()
```

```python
ord(c)
chr(n)
chr(ord(c) + 1)
```

---

## Lezione 4

```python
for c in s:
    print(c)
```

```python
for c in 'pippo':
    print(c, ord(c))
```

```python
for elem in [7, 'pippo', 5.7, 'casa']:
    print(elem)
```

```python
for i in range(n):
    print(i)
```

```python
for i in range(1, 11):
    print(i)
```

```python
for i in range(0, 10, 2):
    print(i)
```

```python
for i in range(len(s)):
    print(s[i])
```

```python
for i in range(len(s) - 1, -1, -1):
    print(s[i])
```

```python
somma = 0
for num in range(n1, n2 + 1):
    somma = somma + num
```

```python
s1 = ''
for c in s:
    prox = chr(ord(c) + 1)
    s1 += prox
```

```python
for i in range(l):
    print("*" * l)
```

```python
for i in range(ct):
    print("*" * (i + 1))
```

```python
from random import randint

num = randint(0, n)
```

```python
from random import randint

somma = 0
for i in range(rip):
    num = randint(0, n)
    somma += num
media = somma / rip
```

---

## Lezione 5

```python
True
False
```

```python
==
!=
<
<=
>
>=
```

```python
and
or
not
```

```python
in
not in
```

```python
s.isalpha()
s.isdecimal()
s.islower()
s.isupper()
```

```python
if condizione:
    istruzione
```

```python
if condizione:
    istruzione_1
else:
    istruzione_2
```

```python
if condizione_1:
    istruzione_1
elif condizione_2:
    istruzione_2
else:
    istruzione_3
```

```python
if voto > 17:
    print("promosso")
    print("bravo!")
```

```python
if s.isdecimal():
    n = int(s)
else:
    print("Non intero")
```

```python
if n > 27:
    print("A")
elif n > 24:
    print("B")
elif n > 20:
    print("C")
elif n > 17:
    print("C-")
else:
    print("D")
```

```python
min(n1, n2)
max(n1, n2)
abs(x)
```

```python
from math import *

x = sqrt(2)
if abs(x**2 - 2) < 10e-6:
    print(True)
```

```python
if (s.count(c) >= 2):
    primaOcc = s.find(c)
    secondaOcc = s.find(c, primaOcc + 1)
    print(s[primaOcc:secondaOcc + 1])
```

```python
if '.' not in s:
    convertibile = s.isdecimal()
else:
    iP = s.find('.')
    pi = s[0:iP]
    pf = s[iP+1:]
    if len(pi) == 0:
        convertibile = pf.isdecimal()
    elif len(pf) == 0:
        convertibile = pi.isdecimal()
    else:
        convertibile = pi.isdecimal() and pf.isdecimal()
```

---

## Lezione 6

```python
def nome_funzione(parametro):
    return valore
```

```python
def raddoppia(n):
    k = 2 * n
    return k

ris = raddoppia(7)
print(ris)
```

```python
def isPari(n):
    if n % 2 == 0:
        return True
    else:
        return False

def isPari1(n):
    return n % 2 == 0
```

```python
def stampaIlDoppio(n):
    print(2 * n)
    return None

v = 5
stampaIlDoppio(v)
```

```python
def aggiunginum(m):
    global num
    m = m + num
    return m
```

```python
def modifica_g(n):
    global g
    g = n
    return g + n
```

```python
def incrementa2(n, passo=1, lunghezza=1):
    return n + passo * lunghezza

x = 4
incrementa2(x)
incrementa2(x, 3)
incrementa2(x, 3, 2)
incrementa2(x, lunghezza=5)
```

```python
def rimuovoNonAlpha(s):
    ris = ''
    for c in s:
        if c.isalpha():
            ris += c
    return ris
```

```python
def contaCarattere(s, c):
    somma = 0
    for car in s:
        if car == c:
            somma += 1
    return somma
```

```python
def conta(s, c, start=0, end=None):
    s1 = s[start:end]
    num = 0
    if c == '':
        return len(s1) + 1
    offset = len(c) - 1
    for i in range(len(s1) + 1 - len(c)):
        if s1[i+num*offset:i+len(c)+num*offset] == c:
            num = num + 1
    return num
```

```python
def fattoriale(n):
    ris = 1
    for i in range(1, n + 1):
        ris *= i
    return ris
```

```python
def maxdivisore(n):
    for i in range(n // 2, 0, -1):
        if n % i == 0:
            return i
```

```python
def collegaNoRipetizioni(s1, s2):
    ris = ''
    for c in s1 + s2:
        if c not in ris:
            ris += c
    return ris
```

```python
def sostituisci(s, c1, c2, count=None):
    return s.replace(c1, c2) if count is None else s.replace(c1, c2, count)
```

```python
from mieFunzioni import isPari
from tester import tester_fun

tester_fun(raddoppia, [2], 4)
tester_fun(isPari, [4], True)
```

---

## Lezione 7

```python
while condizione:
    istruzione
```

```python
somma = 0
n = int(input('Inserisci un numero intero (0 per terminare): '))

while n != 0:
    somma = somma + n
    n = int(input('Inserisci un numero intero (0 per terminare): '))
print(somma)
```

```python
import random

c = 333
while chr(c) != "o":
    c = random.randint(ord("a"), ord("z"))
    print(chr(c), end='')
```

```python
corretto = False
while not corretto:
    s = input("Inserisci un intero tra 1 e 10: ")
    n = int(s)
    if n >= 1 and n <= 10:
        print("Il valore inserito è corretto:")
        corretto = True
    else:
        print("Il valore inserito NON è corretto:")
print(n)
```

```python
i = "0"
while i != "*":
    i = input("inserisci un intero (* per terminare): ")
    if i != '*':
        print("Hai inserito:", int(i))
```

```python
i = input("inserisci un intero (* per terminare): ")
while i != "*":
    print("Hai inserito:", int(i))
    i = input("inserisci un intero (* per terminare): ")
```

```python
finito = False
while not finito:
    i = input("inserisci un intero (* per terminare): ")
    if i == "*":
        finito = True
    else:
        print("Hai inserito:", int(i))
```

```python
n = int(input("inserisci il numero di volte che vuoi stampare la parola 'CIAO': "))
i = 1
while i <= n:
    print(i, 'CIAO')
    i += 1
```

```python
i = 1
while i <= 127:
    print(i, chr(i))
    i += 1
```

```python
n = int(input("inserisci il numero di interi di cui vuoi i quadrati: "))
i = 1
while i <= n:
    print(i, i**2)
    i += 1
```

```python
n = int(input("Inserire un numero intero non negativo: "))
while n >= 0:
    print(n)
    n = n - 1
```

```python
i = 0
while i < n:
    i = i + 1
```

```python
i = 0
while i < len(sequenzaElementi):
    e = sequenzaElementi[i]
    i = i + 1
```

```python
def fattoriale(n):
    ris = 1
    for i in range(2, n + 1):
        ris = ris * i
    return ris

finito = False
while not finito:
    n = int(input("inserisci un intero positivo: "))
    print("il fattoriale di", n, "è", fattoriale(n))
    s1 = input("----Finisco (si/no)? ")
    if s1.lower() == "si":
        finito = True
```

```python
def conta_vocali(s):
    conta = 0
    for c in s:
        if c in 'aeiou':
            conta = conta + 1
    return conta

max_vocali = 0
s = input('Inserisci la prima stringa (stringa vuota per terminare): ')

while s != '':
    conta = conta_vocali(s)
    if conta > max_vocali:
        max_vocali = conta
    s = input('Inserisci un\'altra stringa (stringa vuota per terminare): ')

print(max_vocali)
```

```python
import random

totale = 0
c = 333
n = 100000
for i in range(n):
    s = ''
    while chr(c) != "o":
        c = random.randint(ord("a"), ord("z"))
        s += chr(c)
    c = 333
    totale += len(s)
print(totale / n)
```

```python
def is_primo(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True

def filtra_unicode_primi(s):
    ris = ""
    for c in s:
        if is_primo(ord(c)):
            ris += c
    return ris
```

```python
def int2bin(n):
    if n == 0:
        return "0"
    binario = ""
    while n > 0:
        resto = n % 2
        binario = str(resto) + binario
        n = n // 2
    return binario

def bin2int(s):
    valore = 0
    for c in s:
        valore = valore * 2 + int(c)
    return valore
```
---

## Lezione 8.1

```python
n = int(input("Inserire un numero naturale maggiore di 1: "))
i = 2
limite = n // 2
while i <= limite:
    if n % i == 0:
        print('numero non primo')
        break
    i += 1
if i > limite:
    print('numero primo')
```

```python
n = int(input("Inserire un numero naturale maggiore di 1: "))
primo = True
i = 2
limite = n // 2
while i <= limite and primo:
    if n % i == 0:
        primo = False
    i += 1
if primo:
    print('numero primo')
else:
    print('numero non primo')
```

```python
var = 10
while var > 0:
    var = var - 1
    if var == 5:
        continue
    print("valore variabile corrente:", var)
print("fine!")
```

```python
var = 0
while var < 51:
    var = var + 1
    if var % 3 != 0:
        continue
    print("valore variabile corrente:", var)
print("fine!")
```

```python
var = 0
while var < 51:
    var = var + 1
    if var % 3 == 0:
        print("valore variabile corrente:", var)
print("fine!")
```

```python
n = int(input('Inserire un numero naturale maggiore di 1: '))
primo = True
for i in range(2, (n // 2) + 1):
    if n % i == 0:
        primo = False
        break
if primo:
    print('numero primo')
else:
    print('numero non primo')
```

```python
k = 1000
divisioni = 0
primi = 0
for n in range(2, k + 1):
    primo = True
    limite = n // 2
    for i in range(2, limite + 1):
        divisioni += 1
        if n % i == 0:
            primo = False
    if primo:
        print(n, end=' ')
        primi += 1
print('\ndivisioni=', divisioni)
print('numeri primi=', primi)
```

```python
k = 1000
divisioni = 0
primi = 1
print(2, '', end='')
for n in range(3, k + 1, 2):
    primo = True
    limite = n // 2
    for i in range(2, limite + 1):
        divisioni += 1
        if n % i == 0:
            primo = False
            break
    if primo:
        print(n, '', end='')
        primi += 1
print('\ndivisioni=', divisioni)
print('numeri primi=', primi)
```

```python
finito = False
while not finito:
    base = input("inserisci la base (2..16): ")
    if not (base.isdecimal() and (2 <= int(base) <= 16)):
        print('inserito un input errato per la base')
        continue
    base = int(base)
    s = input("numerale in base " + str(base) + ": ")
    valore = 0
    potenza = len(s) - 1
    errore = False
    for c in s:
        if not (c.isdecimal() or c in "ABCDEF"):
            print('inserito un numerale errato per le basi')
            errore = True
            break
        if c in "ABCDEF":
            c = ord(c) - ord("A") + 10
        else:
            c = int(c)
        if not (0 <= c < base):
            print('inserito un numerale errato per la base')
            errore = True
            break
        valore = valore + c * base ** potenza
        potenza = potenza - 1
    if not errore:
        print(s, "vale", valore)
    s1 = input("----Finisco (si/no)? ")
    finito = s1.lower() == "si"
```

```python
s = input("Inserisci una stringa: ")
n = int(input("Inserisci un intero positivo n: "))
trovato = False
for c in s:
    if ord(c) % n == 0:
        print(c)
        trovato = True
        break
```

```python
a = int(input("Inserisci a: "))
b = int(input("Inserisci b: "))
mcd = 1
for d in range(min(a, b), 0, -1):
    if a % d == 0 and b % d == 0:
        mcd = d
        break
print(mcd)
```

```python
s = input("Inserisci una stringa: ")
ha_doppia = False
for i in range(len(s) - 1):
    if s[i].isalpha() and s[i] == s[i + 1]:
        ha_doppia = True
        break
if ha_doppia:
    print("SI")
else:
    print("NO")
```

---

## Lezione 8.2

```python
s = int(input("Inserisci un intero"))
print("hai inserito l'intero", s)
```

```python
n = int(input("Inserisci un intero"))
if n > 0:
    print("positivo")
```

```python
n = int(input("Inserisci un intero: "))
if n > 0:
    print("intero positivo")
    print("radice quadrata di n=", n ** 0.5)
else:
    print("radice immaginaria")
```

```python
sommaMultipliDin = 0
n = 4
x = -100
y = 100
i = x
while i < y:
    if i % n == 0:
        sommaMultipliDin += i
    i = i + 1
print('somma=', sommaMultipliDin)
```

```python
s = input("Inserisci un intero  (* per terminare) ")
m = 1
while s != "*":
    if len(s) > 0 and (s.isdecimal() or (s[0] in "+-" and s[1:].isdecimal())):
        s_val = int(s)
        m = m * s_val
    s = input("Inserisci un intero  (* per terminare) ")
print("totale = ", m)
```

```python
c = input("Inserisci un carattere: ")
conteggio = 0
s = input("Inserisci una stringa: ")
while s != "":
    if c.lower() in s and c.upper() in s:
        conteggio += 1
    s = input("Inserisci una stringa: ")
print(conteggio)
```

```python
def maxdivisore(n):
    for d in range(n // 2, 0, -1):
        if n % d == 0:
            return d
    return 1
```

```python
def maxfreq(s):
    if len(s) == 0:
        return ""
    max_c = s[0]
    max_cnt = 0
    for c in s:
        cnt = s.count(c)
        if cnt > max_cnt:
            max_cnt = cnt
            max_c = c
    return max_c
```

```python
def collegaNoRipetizioni(s1, s2):
    ris = ""
    for c in s1 + s2:
        if c not in ris:
            ris += c
    return ris
```

```python
def maxlung(s):
    if len(s) == 0:
        return 0
    max_len = 0
    cur_len = 0
    for c in s:
        if c != " ":
            cur_len += 1
            if cur_len > max_len:
                max_len = cur_len
        else:
            cur_len = 0
    return max_len
```

```python
def sostituisci(s, c1, c2, count=None):
    if c1 == "":
        return s
    ris = ""
    i = 0
    sost = 0
    while i < len(s):
        if s[i:i + len(c1)] == c1 and (count is None or sost < count):
            ris += c2
            i += len(c1)
            sost += 1
        else:
            ris += s[i]
            i += 1
    return ris
```

---

## Lezione 9

```python
L1 = [2, 4, 6, 7]
L2 = ['casa', 'palla', 'strada']
L3 = ['casa', -7.5, 'a', 33]
```

```python
print(len(L3))
```

```python
for elem in L3:
    print(elem)
```

```python
for i in range(len(L3)):
    print(i, L3[i])
```

```python
x = 2
y = -5
L = [x, y ** 2 + 1, x == 3]
print(L)
```

```python
LL1 = [1, 2, 'pippo']
LL2 = [1, 2, 'pippo']
print(LL1 == LL2)
```

```python
LL1 = [1, 2, 'pippo']
LL2 = [1, 1 + 1, 'pippo']
print(LL1 == LL2)
```

```python
LL1 = [1, 2, 'pippo']
LL2 = [1.0, 2, 'pippo']
print(LL1 == LL2)
```

```python
LL1 = [1, 2, 'pippo']
LL2 = ['1', 2, 'pippo']
print(LL1 == LL2)
```

```python
LL1 = [1, 2, 'pippo']
LL2 = [1.0, 2, 'pippo']
print(LL1 + LL2)
```

```python
lista = ['casa', -7.5, 'a', 33]
lista[1] = 99
print(lista)
```

```python
print(lista[1:3])
```

```python
LL1 = [1, 2, 'pippo']
LL2 = LL1
LL2[0] = 'ciao'
print(LL1)
print(LL2)
```

```python
LL1 = [1, 2, 'pippo']
LL2 = LL1.copy()
LL2[0] = 'ciao'
print(LL1)
print(LL2)
```

```python
LL1 = [1, 2, 'pippo']
LL2 = LL1[:]
LL2[0] = 'ciao'
print(LL1)
print(LL2)
```

```python
import copy
LL1 = [1, 2, ['a', 'b']]
LL2 = copy.deepcopy(LL1)
LL2[2][0] = 'z'
print(LL1)
print(LL2)
```

```python
l = [1, 2, 3]
min(l)
max(l)
sum(l)
```

```python
l = [1, 2, 3]
l.append(4)
print(l)
```

```python
l = [1, 2, 3]
l.insert(1, 'pippo')
print(l)
```

```python
l = [1, 2, 3]
l.extend([4, 5, 6])
print(l)
```

```python
l = [1, 2, 3, 4]
elem = l.pop(2)
print(elem)
print(l)
```

```python
l = ['a', 'b', 'c', 'b']
l.remove('b')
print(l)
```

```python
l = ['a', 'b', 'c']
print(l.index('b'))
```

```python
l = ['a', 'b', 'a', 'a']
print(l.count('a'))
```

```python
l = [3, 1, 4, 1, 5, 9]
l.sort()
print(l)
```

```python
l = [3, 1, 4, 1, 5, 9]
l.reverse()
print(l)
```

```python
LL1 = [1, 2, 3]
print(2 in LL1)
print(4 in LL1)
```

```python
n = 10
l = [0] * n
print(l)
```

```python
s = "buonasera a tutti"
distinti = []
for c in s:
    if c not in distinti:
        distinti.append(c)
print(distinti)
```

```python
s = 'mamma'
l = list(s)
print(l)
```

```python
def ordinaStringa(s):
    l = list(s)
    l.sort()
    ris = ''
    for i in l:
        ris += i
    return ris

print(ordinaStringa('mamma'))
```

```python
def maxfrequenza(l):
    ris = l[0]
    maxfreq = l.count(l[0])
    for el in l:
        if l.count(el) > maxfreq:
            ris = el
            maxfreq = l.count(el)
    return ris
```

```python
def listaContiene(l, s):
    ris = []
    for el in l:
        if s in el:
            ris.append(el)
    ris.sort()
    return ris
```

```python
def listaSelezioni(ls, ln):
    ris = []
    for el in ln:
        if -len(ls) <= el < len(ls):
            ris.append(ls[el])
    return ris
```

```python
def contaIniziali(l1, l2):
    ris = 0
    for i in range(min(len(l1), len(l2))):
        if l1[i] != "" and l2[i] != "" and l1[i][0] == l2[i][0]:
            ris += 1
    return ris
```

---

## Lezione 10

```python
def aggiungi1(l, n):
    l.append(n)

def aggiungi2(l, n):
    l2 = l.copy()
    l2.append(n)
    return l2

lista = [2, 4, 5]
n = 7
aggiungi1(lista, n)
print(lista)
lista2 = aggiungi2(lista, 99)
print(lista)
print(lista2)
```

```python
def raddoppiaValore(a):
    a = a * 2

n = 5
raddoppiaValore(n)
print(n)
```

```python
def raddoppiaElementi(l):
    for i in range(len(l)):
        l[i] = l[i] * 2

lista = [1, 2, 3]
raddoppiaElementi(lista)
print(lista)
```

```python
def svuotaLista(l):
    while len(l) > 0:
        l.pop()

lista = [1, 2, 3]
svuotaLista(lista)
print(lista)
```

```python
def rimuovi(l, el):
    if el in l:
        l.remove(el)
        return True
    return False

k = ['nel', 'mezzo', 'cammino', 'mezzo']
print(rimuovi(k, 'mezzo'))
print(k)
```

```python
def rimuoviTutti(l, el):
    rimosso = el in l
    while el in l:
        l.remove(el)
    return rimosso

k = ['nel', 'mezzo', 'cammino', 'mezzo', 'giorno']
print(rimuoviTutti(k, 'mezzo'))
print(k)
```

```python
l = [1, 2, 3]
l.append(4)
print(l)
print(id(l))

l = [1, 2, 3]
l = l + [4]
print(l)
print(id(l))
```

```python
def raddoppiaUltimo(ls):
    if len(ls) > 0:
        ls = ls + [ls[-1]]

l = [2, 4, 5]
raddoppiaUltimo(l)
print(l)
```

```python
l = [2, 4, 5]
l[len(l):] = [6]
print(l)
```

```python
l = [3, 2, 4, 5, 1]
l.sort()
print(l)
```

```python
l = [3, 2, 4, 5, 1]
print(sorted(l))
print(l)
```

```python
def sommaVettori(v1, v2):
    length = len(v1)
    l = [0 for _ in range(length)]
    for j in range(length):
        l[j] = v1[j] + v2[j]
    return l
```

```python
def stringaMax(l):
    if len(l) == 0:
        return 0
    max_len = 0
    for s in l:
        if len(s) > max_len:
            max_len = len(s)
    return max_len
```

```python
def ultimoPos(l):
    for i in range(len(l) - 1, -1, -1):
        if l[i] >= 0:
            return i
    return -1
```

```python
def inserisciStringa(l, s):
    len_s = len(s)
    inserito = False
    for i in range(len(l)):
        if len_s <= len(l[i]):
            l.insert(i, s)
            inserito = True
            break
    if not inserito:
        l.append(s)
    return l
```

```python
def somma(l):
    totale = 0
    for elem in l:
        if type(elem) == int:
            totale += elem
    return totale
```

```python
def eliminaStringhe(l, i):
    idx = 0
    while idx < len(l):
        if len(l[idx]) > i:
            l.pop(idx)
        else:
            idx += 1
    return l
```

```python
def merge(l1, l2):
    ris = []
    i = 0
    j = 0
    n1 = len(l1)
    n2 = len(l2)
    while i < n1 and j < n2:
        if len(l2[j]) <= len(l1[i]):
            ris.append(l2[j])
            j += 1
        else:
            ris.append(l1[i])
            i += 1
    while i < n1:
        ris.append(l1[i])
        i += 1
    while j < n2:
        ris.append(l2[j])
        j += 1
    return ris
```

---

## Lezione 11

```python
coordinatePunto = (10, -3, 4)
print(coordinatePunto)
coordinatePunto = 20, 1, 12
print(coordinatePunto)
print(coordinatePunto[1])
```

```python
tuple()
tuple(iterabile)
t.count(x)
t.index(x)
```

```python
t1 = ('a', 10, 'b', 20)
print(len(t1))
print(t1[1])
print(t1[:2])
```

```python
l = ['a', 20, 'b', 40]
t2 = tuple(l)
print(t1 + t2)
x = (t1 + t2).count('a')
print(x)
```

```python
t = (3,)
print(len(t))
```

```python
prezzo, quantita = 19.95, 12
(prezzo, quantita) = (19.95, 12)
print((prezzo, quantita))
print(prezzo)
```

```python
def leggiData():
    print("Inserisci una data")
    giorno = int(input("inserisci il giorno: "))
    mese = int(input("inserisci il mese: "))
    anno = int(input("inserisci l'anno: "))
    return giorno, mese, anno

g, m, a = leggiData()
print(g)
print(m)
print(a)
```

```python
def somma(*valori):
    totale = 0
    for elemento in valori:
        totale = totale + elemento
    return totale
```

```python
insieme0 = set('palla')
insieme1 = {1, 2, 'palla'}
insieme2 = set()
insieme3 = set('casa')
insieme4 = set([1, 2, 3, 3, 2])
print(insieme0, insieme1, insieme2, insieme3, insieme4)
print({1, 2, 3} == {3, 1, 2})
```

```python
insieme1.add(7)
insieme1.add('palla')
insieme3.discard('a')
insieme3.discard('x')

for e in insieme1:
    print(e)

print('a' in insieme1)
print(7 in insieme1)
```

```python
A | B
A.union(B)
A & B
A.intersection(B)
A - B
A.difference(B)
A ^ B
A.symmetric_difference(B)
A <= B
A.issubset(B)
A >= B
A.issuperset(B)
```

```python
insieme1 = {1, 2, 3}
insieme2 = {3, 'a', 'b'}
print('Unione:', insieme1 | insieme2)
print('Intersezione:', insieme1 & insieme2)
print('Differenza:', insieme1 - insieme2)
print('Differenza simmetrica:', insieme1 ^ insieme2)
print('Contenimento ?:', insieme1 <= insieme2)
```

```python
def creaInsieme(s):
    insieme = set(s)
    lista = list(insieme)
    print("lista:", lista)
    lista.sort()
    return lista
```

```python
def unisci(l1, l2):
    ris = []
    for i in range(min(len(l1), len(l2))):
        ris.append((l1[i], l2[i]))
    return ris
```

```python
def divisoriComuni(l):
    if len(l) == 0:
        return set()
    comuni = set()
    for d in range(1, l[0] + 1):
        if l[0] % d == 0:
            comuni.add(d)
    for n in l[1:]:
        div_n = set()
        for d in range(1, n + 1):
            if n % d == 0:
                div_n.add(d)
        comuni = comuni & div_n
    return comuni
```

---

## Lezione 12

```python
f = open("Esempio.txt", encoding="UTF-8")
f = open("Esempio.txt", "r", encoding="UTF-8")
fout = open("prova.txt", "w", encoding="UTF-8")
fout = open("prova.txt", "a", encoding="UTF-8")
f.close()
```

```python
open("prova.txt", encoding="UTF-8")
open("dati/prova.txt", encoding="UTF-8")
open("/Users/user/Desktop/dati/prova.txt", encoding="UTF-8")
```

```python
f = open("Esempio.txt", encoding="UTF-8")
s = f.read()
f.close()
print(s)

f = open("Esempio.txt", encoding="UTF-8")
s = f.read(10)
f.close()
```

```python
f = open("Esempio.txt", encoding="UTF-8")
l = f.readlines()
f.close()
print("l=", l)
```

```python
f = open("Esempio.txt", encoding="UTF-8")
riga = f.readline()
while len(riga) > 0:
    print(riga, end='')
    riga = f.readline()
f.close()
```

```python
f = open("Esempio.txt", encoding="UTF-8")
for elem in f:
    print(len(elem), elem, end='')
f.close()
```

```python
def stampa(x):
    for elem in x:
        print(elem)

stampa('abcdefg')
stampa([1, 3, 5, 7, 'abc'])
stampa(range(1, 10, 2))
f = open("Esempio.txt", encoding="UTF-8")
stampa(f)
f.close()
```

```python
def contaCarattere(nomeFile, c):
    f = open(nomeFile, encoding="UTF-8")
    s = f.read()
    f.close()
    return s.count(c)

def contaCarattereMinMaiu(nomeFile, c):
    f = open(nomeFile, encoding="UTF-8")
    s = f.read()
    minuscolo = c.lower()
    maiuscolo = c.upper()
    f.close()
    return s.count(minuscolo), s.count(maiuscolo)
```

```python
s.split()
s.split(',')
s.strip()
riga.strip().split(",")
```

```python
print(' pallone    palla\tpippo\npelle\n\n\ncasa'.split())
print(''.split())
print('1  2'.split())
print('1,,2'.split(','))
print(",".split(','))
print(" ".split())
print("".split(','))
print("".split())
print("ciao mamma".split(','))
```

```python
def creaListaParoleNoDoppioni(nomeFile):
    f = open(nomeFile, encoding="UTF-8")
    s = f.read()
    f.close()
    sv = s.split()
    ris = []
    for elem in sv:
        if elem not in ris:
            ris.append(elem)
    ris.sort()
    return ris
```

```python
def inutili(s, utili):
    ris = ''
    for c in s:
        c = c.lower()
        if c not in utili and c not in ris:
            ris = ris + c
    return ris

def creaListaParoleNoDoppioni2(nomeFile):
    f = open(nomeFile, encoding="UTF-8")
    s = f.read()
    f.close()
    utili = 'abcdefghijklmnopqrstuvwxyzàèéìòù \n0123456789'
    togli = inutili(s, utili)
    for c in togli:
        s = s.replace(c, ' ')
    sv = s.split()
    ris = []
    for elem in sv:
        elem = elem.lower()
        if elem not in ris:
            ris.append(elem)
    ris.sort()
    return ris
```

```python
def stampaCaratteri(nomeFile_in, N):
    fin = open(nomeFile_in, "r", encoding="UTF-8")
    c = fin.read(N)
    while c != "":
        print(c)
        if '@' in c:
            fin.close()
            return
        c = fin.read(N)
    fin.close()
```

```python
fout.write(s)
print(s, end='', file=fout)
print(file=fout)
```

```python
fin = open("Esempio.txt", "r", encoding="UTF-8")
fout = open("Copia_Esempio.txt", "w", encoding="UTF-8")
print(file=fout)
for riga in fin:
    print(riga, end="", file=fout)
fin.close()
fout.close()
```

```python
fin = open("Esempio.txt", "r", encoding="UTF-8")
fout = open("Copia_Esempio.txt", "a", encoding="UTF-8")
print(file=fout)
for riga in fin:
    print(riga, end="", file=fout)
fin.close()
fout.close()
```

```python
with open('prova.txt', 'w', encoding="UTF-8") as file:
    file.write('Buongiorno !')
```

```python
fin = open("Esempio.txt", "r", encoding="UTF-8")
with open("Copia_Esempio.txt", "w", encoding="UTF-8") as fout:
    s = fin.read()
    fout.write(s)
fin.close()
```

```python
fin = open("Esempio.txt", "r", encoding="UTF-8")
fout = open("Copia_Esempio_righe_piene.txt", "w", encoding="UTF-8")
for riga in fin:
    if len(riga.strip()) > 0:
        print(riga, end="", file=fout)
fin.close()
fout.close()
```

```python
def filtra(file_in, file_out, parola):
    fin = open(file_in, "r", encoding="UTF-8")
    fout = open(file_out, "w", encoding="UTF-8")
    for riga in fin:
        if parola in riga:
            print(riga, file=fout)
    fin.close()
    fout.close()
```

```python
f = open("I_Malavoglia.txt", encoding="utf-8")
s = f.read()
f.close()
for elem in '.,;:!?<>"-«»()\'':
    s = s.replace(elem, " ")
l = s.split()
parole = []
for elem in l:
    if elem not in parole:
        parole.append(elem)
parole.sort()
fout = open('parole.txt', 'w', encoding='utf-8')
for elem in parole:
    numero = l.count(elem)
    print(elem, numero, file=fout)
fout.close()
```

```python
def aggiungiParoleFile(file_out, s):
    fout = open(file_out, "a", encoding="UTF-8")
    parole = s.split()
    for parola in parole:
        print(parola, file=fout)
    fout.close()
```

```python
def creaListaDati(nomeFile):
    f = open(nomeFile, encoding="UTF-8")
    sv = []
    for elem in f:
        elem = elem.strip().split(",")
        sv.append(elem)
    f.close()
    return sv
```

```python
def statistichePartite(nomeFile, giocatore):
    fin = open(nomeFile, "r", encoding="UTF-8")
    riga = fin.readline()
    nomi = riga.strip().split(",")
    nome = nomi[giocatore]
    riga = fin.readline()
    dati = riga.strip().split(",")
    partite = 0
    vinte = 0
    perse = 0
    pareggiate = 0
    while len(riga) > 0:
        if len(dati) == 3:
            partite += 1
            for i in range(len(dati)):
                dati[i] = int(dati[i])
            if min(dati) == max(dati):
                pareggiate += 1
            elif dati[giocatore] == min(dati):
                perse += 1
            elif dati[giocatore] == max(dati):
                vinte += 1
        riga = fin.readline()
        dati = riga.strip().split(",")
    fin.close()
    return nome, partite, vinte, perse, pareggiate
```

```python
def statistichePartiteTutti(nomeFile):
    fin = open(nomeFile, "r", encoding="UTF-8")
    riga = fin.readline()
    nomi = riga.strip().split(",")
    fin.close()
    giocatori = len(nomi)
    risultati = [[] for i in range(giocatori)]
    for giocatore in range(giocatori):
        nome = nomi[giocatore]
        vinte = 0
        perse = 0
        pareggiate = 0
        fin = open(nomeFile, "r", encoding="UTF-8")
        fin.readline()
        riga = fin.readline()
        dati = riga.strip().split(",")
        while len(riga) > 0:
            if len(dati) == giocatori:
                for i in range(len(dati)):
                    dati[i] = int(dati[i])
                if min(dati) == max(dati):
                    pareggiate += 1
                elif dati[giocatore] == min(dati):
                    perse += 1
                elif dati[giocatore] == max(dati):
                    vinte += 1
            riga = fin.readline()
            dati = riga.strip().split(",")
        risultati[giocatore] = [nome, vinte, perse, pareggiate]
        fin.close()
    vittorie = []
    for elem in risultati:
        vittorie.append(elem[1])
    vmax = max(vittorie)
    return risultati, vmax
```

```python
def sommaPaghe(nomeFile, nome):
    f = open(nomeFile, 'r', encoding="UTF-8")
    riga = f.readline()
    nomi = riga.strip().split(',')
    numero = len(nomi)
    if nome not in nomi:
        f.close()
        return 0
    pos = nomi.index(nome)
    totale = 0
    for riga in f:
        stipendio = riga.strip().split(',')
        if len(stipendio) == numero:
            totale = totale + int(stipendio[pos])
    f.close()
    return totale
```

```python
def semprePiuAlto(nomeFile):
    fin = open(nomeFile, "r", encoding="UTF-8")
    semprealto = ""
    nomi = fin.readline().strip()
    if len(nomi) == 0:
        fin.close()
        return "file vuoto"
    nomi = nomi.split(",")
    riga = fin.readline().strip().split(",")
    while len(riga) == len(nomi):
        for i in range(len(riga)):
            riga[i] = float(riga[i])
        for i in range(len(riga)):
            if riga[i] == max(riga):
                if semprealto == "":
                    semprealto = nomi[i]
                elif semprealto != nomi[i]:
                    fin.close()
                    return "non c'è uno sempre più alto"
        riga = fin.readline().strip().split(",")
    fin.close()
    return semprealto
```

```python
def stringaMaxFreq(nomeFile, l):
    f = open(nomeFile, "r", encoding="UTF-8")
    testo = f.read().lower()
    f.close()
    ordinata = sorted(l, key=str.lower)
    ris = ordinata[0]
    max_occ = testo.count(ordinata[0].lower())
    for parola in ordinata[1:]:
        occ = testo.count(parola.lower())
        if occ > max_occ:
            max_occ = occ
            ris = parola
    return ris
```

```python
def copiaRigheFiltro(file_in, file_out, l):
    fin = open(file_in, "r", encoding="UTF-8")
    fout = open(file_out, "w", encoding="UTF-8")
    for riga in fin:
        trovate = 0
        for s in l:
            if s in riga:
                trovate += 1
        if trovate >= 2:
            fout.write(riga)
    fin.close()
    fout.close()
```

```python
def creaListaRighe(nomeFile, c, n):
    fin = open(nomeFile, "r", encoding="UTF-8")
    ris = []
    num_riga = 0
    for riga in fin:
        num_riga += 1
        if riga.count(c) >= n:
            ris.append(num_riga)
    fin.close()
    return ris
```

```python
def creaListaParole(nomeFile, c):
    fin = open(nomeFile, "r", encoding="UTF-8")
    testo = fin.read()
    fin.close()
    ris = set()
    for parola in testo.split():
        if parola[0] == c and parola[-1] == c:
            ris.add(parola)
    return sorted(ris)
```

---

## Lezione 13

```python
d = {}
d['a'] = 3
d['b'] = 5
d['a'] = 7
d[1] = [1, 2, 4]
```

```python
d = {'a': 777, 'b': 'casa', 'z': 99}
print(d['a'])
print(d['b'])
print(d['z'])
```

```python
d1 == d2
d1 != d2
d[key]
len(d)
key in d
key not in d
max(d)
min(d)
sum(d)
```

```python
for key in d:
    print(key, d[key])
```

```python
d.clear()
d.copy()
d.get(key)
d.get(key, default)
d.pop(key)
d.keys()
d.values()
list(d.keys())
list(d.values())
```

```python
d = {}
d[1] = 'palla'
d[2] = 'pelle'
d2 = d.copy()
d.clear()

d2 = {1: 'palla', 2: 'pelle'}
print(d2.keys())
print(list(d2.keys()))
print(d2.values())
print(list(d2.values()))
print(d2.pop(1))
print(d2.get(1))
print(d2.get(2))
o = d2.keys()
v = d2.values()
d2[3] = "nuovo elemento"
print(list(o))
print(list(v))
```

```python
def fCaratteri(file_in):
    l = [0 for i in range(ord('z') - ord('a') + 1)]
    fin = open(file_in, "r", encoding="UTF-8")
    c = fin.read(1).lower()
    while c != "":
        if 'a' <= c <= 'z':
            l[ord(c) - ord('a')] += 1
        c = fin.read(1).lower()
    fin.close()
    return l
```

```python
def aggiornaConto(l, c):
    for coppia in l:
        if coppia[0] == c:
            coppia[1] += 1
            return
    l.append([c, 1])

def fCaratteri2(file_in):
    l = []
    fin = open(file_in, "r", encoding="UTF-8")
    c = fin.read(1)
    while c != "":
        aggiornaConto(l, c)
        c = fin.read(1)
    fin.close()
    return l
```

```python
def fCaratteriDiz(file_in):
    fin = open(file_in, "r", encoding="UTF-8")
    d = {}
    c = fin.read(1)
    while c != "":
        d[c] = d.get(c, 0) + 1
        c = fin.read(1)
    fin.close()
    return d
```

```python
def fCaratteriDiz2(file_in):
    fin = open(file_in, "r", encoding="UTF-8")
    f = {}
    for i in range(26):
        f[chr(ord('a') + i)] = 0
    c = fin.read(1).lower()
    while c != "":
        if 'a' <= c <= 'z':
            f[c] += 1
        c = fin.read(1).lower()
    fin.close()
    return f
```

```python
l = list(frequenze.keys())
l.sort()
for k in l:
    print(k, frequenze[k])

valori = list(frequenze.values())
valori.sort(reverse=True)
for v in valori[:10]:
    print(v)
```

```python
def fParoleDiz(file_in):
    fin = open(file_in, "r", encoding="UTF-8")
    d = {}
    s = fin.read()
    fin.close()
    for c in s:
        if not c.isalpha():
            s = s.replace(c, " ")
    parole = s.split()
    for p in parole:
        d[p] = d.get(p, 0) + 1
    return d
```

```python
vd = list(set(fp.values()))
vd.sort(reverse=True)
for elem in vd[:10]:
    print(elem, end=" ")
    for k in fp:
        if fp[k] == elem:
            print(k, end=" ")
    print()
```

```python
def invertiDizionario(d):
    valori = set(d.values())
    di = {}
    for elem in valori:
        di[elem] = []
    for k in d:
        di[d[k]].append(k)
    return di
```

```python
def listaEsamiStudente(file, nome):
    fin = open(file, "r", encoding="UTF-8")
    l = []
    campi = fin.readline()
    if len(campi) == 0:
        fin.close()
        return l
    campi = campi.strip().split(",")
    riga = fin.readline()
    while len(riga) > 0:
        riga = riga.strip().split(',')
        if len(riga) == len(campi):
            if riga[0] == nome:
                l.append([riga[1].strip(), riga[2].strip()])
        riga = fin.readline()
    fin.close()
    return l
```

```python
def listaEsamiDiz(file):
    fin = open(file, "r", encoding="UTF-8")
    d = {}
    campi = fin.readline()
    if len(campi) == 0:
        fin.close()
        return d
    campi = campi.strip().split(",")
    riga = fin.readline()
    while len(riga) > 0:
        riga = riga.strip().split(',')
        if len(riga) == len(campi):
            if riga[0] in d:
                d[riga[0]].append([riga[1].strip(), riga[2].strip()])
            else:
                d[riga[0]] = [[riga[1].strip(), riga[2].strip()]]
        riga = fin.readline()
    fin.close()
    return d
```

```python
def listaEsamiDizDiz(file):
    fin = open(file, "r", encoding="UTF-8")
    d = {}
    campi = fin.readline()
    if len(campi) == 0:
        fin.close()
        return d
    campi = campi.strip().split(",")
    riga = fin.readline()
    while len(riga) > 0:
        riga = riga.strip().split(',')
        if len(riga) == len(campi):
            record = {'Esame': riga[1].strip(), 'Voto': riga[2].strip()}
            if riga[0] in d:
                d[riga[0]].append(record)
            else:
                d[riga[0]] = [record]
        riga = fin.readline()
    fin.close()
    return d
```

```python
def sommaImporti(file):
    fin = open(file, "r", encoding="UTF-8")
    d = {}
    for riga in fin:
        riga = riga.strip()
        if len(riga) > 0:
            campi = riga.split(",")
            nome = campi[0].strip()
            importo = int(campi[1].strip())
            d[nome] = d.get(nome, 0) + importo
    fin.close()
    return d
```

```python
def creaDizionarioAltezze(file):
    fin = open(file, "r", encoding="UTF-8")
    d = {}
    prima = fin.readline().strip()
    if len(prima) == 0:
        fin.close()
        return d
    nomi = [n.strip() for n in prima.split(",")]
    for nome in nomi:
        d[nome] = []
    for riga in fin:
        riga = riga.strip()
        if len(riga) > 0:
            valori = riga.split(",")
            if len(valori) == len(nomi):
                for i in range(len(nomi)):
                    d[nomi[i]].append(valori[i].strip())
    fin.close()
    return d
```

```python
def voti(file):
    fin = open(file, "r", encoding="UTF-8")
    intestazione = fin.readline()
    if len(intestazione.strip()) == 0:
        fin.close()
        return []
    studenti = {}
    for riga in fin:
        riga = riga.strip()
        if len(riga) > 0:
            campi = riga.split(",")
            studente = campi[0].strip()
            voto = int(campi[2].strip())
            if studente in studenti:
                studenti[studente].append(voto)
            else:
                studenti[studente] = [voto]
    fin.close()
    ris = []
    for studente in studenti:
        if min(studenti[studente]) >= 27:
            ris.append(studente)
    ris.sort()
    return ris
```

```python
def infoContatto(file, nome, campo):
    fin = open(file, "r", encoding="UTF-8")
    intestazione = fin.readline().strip().split(",")
    rubrica = []
    for riga in fin:
        riga = riga.strip()
        if len(riga) > 0:
            valori = riga.split(",")
            contatto = {}
            for i in range(min(len(intestazione), len(valori))):
                contatto[intestazione[i]] = valori[i]
            rubrica.append(contatto)
    fin.close()
    ris = []
    for contatto in rubrica:
        nome_completo = contatto.get(intestazione[0], "")
        if nome in nome_completo:
            ris.append([nome_completo, contatto.get(campo, "")])
    return ris
```

---

## Lezione 14.1

```python
import re
from re import *
```

```python
re.match(pattern, string, flags=0)
re.search(pattern, string, flags=0)
re.findall(pattern, string, flags=0)
re.finditer(pattern, string, flags=0)
re.sub(pattern, repl, string, count=0, flags=0)
```

```python
re.DOTALL
re.IGNORECASE
re.MULTILINE
re.search(pattern, string, flags=re.IGNORECASE | re.MULTILINE)
re.search(pattern, string, re.IGNORECASE | re.MULTILINE)
```

```python
m.group()
m.group(0)
m.group(1)
m.start()
m.end()
m.span()
```

```python
s = r'\nprova\n'
s1 = '\nprova\n'
print('La stringa s è lunga:', len(s), 'e vale:\n', s)
print('La stringa s1 è lunga:', len(s1), 'e vale:\n', s1)
```

```python
import re
s = 'piedistallo'
m = re.search('a.*o', s)
print(m)
if m:
    print(s[m.span()[0]:m.span()[1]])
```

```python
import re
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342'
pattern = 'Mario'
m = re.search(pattern, elenco)
if m:
    print("trovato: " + m.group())
    print("trovato:", elenco[m.span()[0]:m.span()[1]])
else:
    print("non trovato")
```

```python
import re
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342'
pattern = 'Mario[a-zA-Z0-9 ]*'
m = re.search(pattern, elenco)
pattern = 'Mario[^-]*'
m = re.search(pattern, elenco)
```

```python
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342'
pattern = '(Mario) ([A-Z][a-z]*) ([0-9]*)'
m = re.search(pattern, elenco)
if m:
    print("nome: " + m.group(1))
    print("cognome: " + m.group(2))
    print("telefono: " + m.group(3))
print('Gruppo 0:', m.group(0))
```

```python
import re
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342'
pattern = '([A-Z][a-z]*) ([A-Z][a-z]*) ([0-9]*)'
mn = re.finditer(pattern, elenco)
for m in mn:
    print('nome: ' + m.group(1) + ' ' 'cognome: ' + m.group(2) + ' ' 'telefono: ' + m.group(3))
```

```python
import re
s1 = 'appallottolato'
m = re.search('a[a-z]*l', s1)
m = re.search('a[a-z]*?l', s1)
```

```python
import re
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342 - Gemma Neri 82342342'
pattern = r'([A-Z][a-z]*) ([A-Z][a-z]*) ([0-9]*) .* ([A-Z][a-z]*) ([A-Z][a-z]*) \3 ?'
m = re.search(pattern, elenco)
if m:
    print('Nome:', m.group(1), ' ', 'Cognome:', m.group(2))
    print('Nome:', m.group(4), ' ', 'Cognome:', m.group(5))
```

```python
import re
testo = open("I_Malavoglia_soloTesto.txt", encoding="UTF-8").read()
l = re.findall(r'\b\w+\b', testo, re.IGNORECASE)
l = re.findall(r'\ba\w*a\b', testo, re.IGNORECASE)
ris1 = re.search(r'^(\w).*?\1', testo, re.IGNORECASE)
l = re.findall(r'^(\w)(.*?\1)', testo, re.IGNORECASE | re.MULTILINE)
ris2 = re.search(r'^([aeiou]).*?\1\.\n', testo, re.IGNORECASE | re.MULTILINE)
ris3 = re.findall(r'^([aeiou])(.*\1\.\n)', testo, re.IGNORECASE | re.MULTILINE)
ris4 = re.finditer(r'^([aeiou]).*\1\.\n', testo, re.IGNORECASE | re.MULTILINE)
```

```python
import re
filein = open('prova.py', encoding='UTF-8')
fileout = open('nuovoprova2.py', 'w', encoding='UTF-8')
pattern = 'print (.*)(\n?)'
repl = r'print(\1)\2'
for riga in filein:
    if 'print' in riga:
        nuova = re.sub(pattern, repl, riga)
        fileout.write(nuova)
    else:
        fileout.write(riga)
filein.close()
fileout.close()
```

```python
def trovaParole(file):
    import re
    f = open(file, encoding='UTF-8')
    testo = f.read()
    f.close()
    pattern = r'\b(\w)\w*\b\W*\b\1\w*\b'
    ris = re.search(pattern, testo, re.IGNORECASE)
    return ris
```

```python
def trovaParole2(file):
    import re
    f = open(file, encoding='UTF-8')
    testo = f.read()
    f.close()
    pattern = r'\b(\w)(\w*\b\W*\b\1){2}\w*\b'
    ris = re.finditer(pattern, testo, re.IGNORECASE)
    return ris
```

```python
def trovaParole3(file, c):
    import re
    f = open(file, encoding='UTF-8')
    testo = f.read()
    f.close()
    pattern = r'\b' + c + r'\w*\b\W*\b' + c + r'\w*\b\W*\b' + c + r'\w*\b'
    ris = re.search(pattern, testo, re.IGNORECASE)
    return ris
```

```python
def trovaParole4(file, c, n):
    import re
    f = open(file, encoding='UTF-8')
    testo = f.read()
    f.close()
    pattern = r'\b' + c + (r'\w*\b\W*\b' + c) * (n - 1) + r'\w*\b'
    ris = re.search(pattern, testo, re.IGNORECASE)
    return ris
```

```python
import re
def listaRighe(file):
    filein = open(file, encoding='UTF-8')
    pattern = r'^(\w).*\1\.?$'
    lista = []
    for riga in filein:
        rigaPulita = riga.strip()
        if re.search(pattern, rigaPulita, re.IGNORECASE):
            lista.append(rigaPulita)
    filein.close()
    return lista
```

```python
import re
def conta(file):
    f = open(file, "r", encoding="UTF-8")
    testo = f.read()
    f.close()
    regex = r'(\b(\w)\w*(\2)\b)\W*\b\1\w*(\w)\b\W*\b\2\w*\b'
    ris = re.findall(regex, testo, re.IGNORECASE)
    return len(ris)
```

```python
import re
def conta2(file):
    f = open(file, "r", encoding="UTF-8")
    testo = f.read()
    f.close()
    regex = r'\b\w*(\w)\w*(\w)\w*\b\W*\b\w*\1\w*\2\w*\b'
    ris = re.findall(regex, testo, re.IGNORECASE)
    return len(ris)
```

```python
pattern1 = '[0-9][0-9]/[0-9][0-9]/[0-9][0-9][0-9][0-9]'
pattern2 = '[0-9]?[0-9]/[0-9]?[0-9]/[0-9][0-9][0-9][0-9]'
pattern3 = '[0-9]?[0-9]/[0-9]?[0-9]/([0-9][0-9])?[0-9][0-9]'
i = re.finditer(pattern3, testo)
for m in i:
    print(m.group())
```

```python
import re
def trovaCF(file):
    pattern = '[A-Z]{3} ?[A-Z]{3} ?[0-9]{2}([A-Z])([0-9]{2}) ?[A-Z][0-9]{3}[A-Z]'
    s = open(file).read()
    l = re.finditer(pattern, s)
    l_u = []
    l_d = []
    mesi = 'ABCDEHLMPRST'
    for m in l:
        cf = m.group(0)
        giorno = int(m.group(2))
        mese = m.group(1)
        if (1 <= giorno <= 31) or (41 <= giorno <= 71) and mese in mesi:
            if giorno <= 31:
                l_u.append(cf)
            else:
                l_d.append(cf)
    l_u.sort()
    l_d.sort()
    return l_u, l_d
```

```python
def converti(s):
    pattern = r'(\d?\d)/(\d?\d)/(\d\d)?(\d\d)'
    repl = r'\2/\1/\4'
    return re.sub(pattern, repl, s)
```

```python
def oreAmericane(s):
    coppia = s.split(':')
    ore = int(coppia[0])
    minuti = coppia[1]
    if ore >= 13:
        oraAm = str(ore - 12)
        ampm = 'pm'
    elif ore == 12:
        oraAm = '12'
        ampm = 'pm'
    elif ore == 0:
        oraAm = '12'
        ampm = 'am'
    else:
        oraAm = str(ore)
        ampm = 'am'
    if len(oraAm) == 1:
        oraAm = '0' + oraAm
    return oraAm + ':' + minuti + ampm

def month(s):
    n = int(s)
    months = ('January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December')
    return months[n - 1]

def day(s):
    n = int(s[-1])
    if len(s) > 1:
        d = s[0]
    else:
        d = None
    if n == 1 and d != '1':
        return s + 'st'
    if n == 2 and d != '1':
        return s + 'nd'
    if n == 3 and d != '1':
        return s + 'rd'
    return s + 'th'

def inglesizza(filein, fileout):
    f1 = open(filein, encoding='UTF-8')
    f2 = open(fileout, 'w', encoding='UTF-8')
    s = f1.read()
    patternDate = r'(\d?\d)/(\d?\d)/(\d\d)?(\d\d)'
    patternOre = r'(\d?\d)[:.](\d\d)'
    for match in re.finditer(patternDate, s):
        d = day(match.group(1))
        m = month(match.group(2))
        if match.group(3) == None:
            year = '19' + match.group(4)
        else:
            year = match.group(3) + match.group(4)
        nuova = m + ' ' + d + ' ' + year
        s = s.replace(match.group(), nuova)
    for match in re.finditer(patternOre, s):
        nuova = oreAmericane(match.group(1) + ':' + match.group(2))
        s = s.replace(match.group(), nuova)
    f2.write(s)
    f1.close()
    f2.close()
```

---

## Lezione 14.2

```python
import re
re.search(pattern, testo)
re.fullmatch(pattern, testo)
re.findall(pattern, testo)
re.sub(pattern, rimpiazzo, testo)
re.split(pattern, testo)
```

```python
import re
print(re.search(r'c.sa', 'la cosa rossa'))
print(re.search(r'[0-9]', 'pagina 42'))
print(re.search(r'\d', 'pagina 42'))
print(re.search(r'[A-Z]', 'roma e Milano'))
print(re.search(r'[^a-z ]', 'solo lettere e 1 cifra'))
print(re.search(r'3.14', 'valore 3514'))
print(re.search(r'3\.14', 'valore 3514'))
```

```python
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342'
print(re.search(r'\d+', elenco).group())
print(re.search(r'Mario [A-Z][a-z]+', elenco).group())
print(re.search(r'Mario[^-]*', elenco).group())
print(re.search(r'\d{9}', elenco).group())
```

```python
import re
s = 'esame-aula15_2'
print(re.search(r'aula\d+_\d', s))
print(re.fullmatch(r'aula\d+_\d', s))
print(re.fullmatch(r'esame-aula\d+_\d', s))
print(re.search(r'^esame', s), re.search(r'^aula', s))
print(re.fullmatch(r".", "😀"))
print(re.fullmatch(r"[A-Z]{6}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]", "SNNLRA68B08H501T"))
```

```python
def matricola_valida(m):
    return re.fullmatch(r'\d{7}', m) is not None
```

```python
m = re.search(r'(Mario) ([A-Z][a-z]*) (\d+)', elenco)
print(m.group(1), m.group(2), m.group(3), m.group())

for s in ['ho un gatto', 'ho due gatti', 'ho un cane', 'ho un pesce']:
    m = re.search(r'gatt(o|i)|can(e|i)', s)
    print(s, '->', m.group() if m else None)
```

```python
s = 'il 123456789 2302664'
print(re.search(r'\d{7}', s).group())
print(re.search(r'\b\d{7}\b', s).group())

s = 'sasso osso giorno'
print(re.search(r'\b(\w)\w*\1\b', s).group())
```

```python
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342'
print(re.findall(r'\d+', elenco))
print(re.findall(r'M[a-z]+ [A-Z][a-z]+', elenco))
print(re.findall(r'([A-Z][a-z]+) [A-Z][a-z]+ \d+', elenco))
print(re.findall(r'([A-Z][a-z]+) ([A-Z][a-z]+) (\d+)', elenco))
```

```python
html = '<b>grassetto</b> e <i>corsivo</i>'
print(re.findall(r'<.+>', html))
print(re.findall(r'<[^>]+>', html))
print(re.findall(r'<.+?>', html))
```

```python
s = 'troppi     spazi   in    questa  frase'
print(re.sub(r'\s+', ' ', s))

s = 'Rossi 2302664, Bianchi 2328416'
print(re.sub(r'\b\d{7}\b', 'XXXXXXX', s))

s = 'esame il 24/11/2026 e il 15/01/2027'
print(re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\3-\2-\1', s))

frutti = 'mele, pere;banane ,  kiwi'
print(re.split(r'\s*[,;]\s*', frutti))
```

---

## Lezione 14.3

```python
import re
m = re.search(r'\section', '\section')
print(m)
m = re.search('\\\\section', '\section')
print(m)
m = re.search(r'\\section', '\section')
print(m)
```

```python
r'.'
r'^'
r'$'
r'*'
r'+'
r'?'
r'*?'
r'+?'
r'??'
r'{m}'
r'{m,n}'
r'{m,}'
r'{m,n}?'
r'[...]'
r'[^...]'
r'A|B'
r'(...)'
```

---

## Lezione 15

```python
try:
    istruzione1
    istruzione2
except:
    istruzione3
```

```python
try:
    istruzione1
except TipoEccezione1:
    istruzione2
except TipoEccezione2:
    istruzione3
```

```python
raise Eccezione("messaggio")
```

```python
try:
    file = 'prova.txt'
    f = open(file)
except:
    print('Non ho trovato il file', file + '.')
```

```python
s = input("Inserisci l'indirizzo del file da aprire:")
aperto = False
while not aperto:
    try:
        f = open(s)
        aperto = True
    except:
        print('Non ho trovato il file', s + '.')
        s = input("Inserisci nuovamente l'indirizzo del file da aprire:")
print('Aperto il file', s + '.')
f.close()
```

```python
s = input('Inserisci un intero:')
intero = False
while not intero:
    try:
        n = int(s)
        intero = True
    except:
        print(s, 'non è un intero.')
        s = input('Inserisci un intero:')
print("Hai inserito l'intero", n)
```

```python
a = 5
b = input("Inserisci un valore numerico: ")
fatto = False
while not fatto:
    try:
        b = int(float(b))
        res = a / b
        print("5 / ", b, " = ", res)
        fatto = True
    except ZeroDivisionError:
        print("Attenzione: 5 non può essere diviso per zero.")
        b = input("Inserisci un nuovo valore numerico: ")
    except ValueError:
        print("Attenzione: il valore inserito deve poter essere convertito in un numero intero.")
        b = input("Inserisci un nuovo valore numerico: ")
```

```python
def converti_in_intero(s):
    f = float(s)
    i = int(f)
    if i != f:
        raise ArithmeticError("Il valore inserito non può essere convertito in un numero intero senza approssimarlo.")
    return i

a = 5
b = input("Inserisci un valore intero: ")
fatto = False
while not fatto:
    try:
        b = converti_in_intero(b)
        res = a / b
        print(a, "/", b, " = ", res)
        fatto = True
    except ZeroDivisionError:
        print("Attenzione: 5 non può essere diviso per zero.")
        b = input("Inserisci un nuovo valore numerico: ")
    except ValueError:
        print("Attenzione: il valore inserito non può essere convertito in un numero intero.")
        b = input("Inserisci un nuovo valore numerico: ")
    except ArithmeticError:
        print("Attenzione: il valore inserito non può essere convertito in un numero intero senza approssimarlo.")
        b = input("Inserisci un nuovo valore numerico: ")
```

```python
def lookup_inverso(diz, val):
    for chiave in diz:
        if diz[chiave] == val:
            return chiave
    raise LookupError('Il valore ' + str(val) + ' non compare nel dizionario.')

d = {'blu': 2, 'bianco': 4, 'rosso': 0}
print(lookup_inverso(d, 3))
```
