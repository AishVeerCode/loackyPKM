---
status: permanent
type: lecture
area: education
related: ["[[Lezione 8.2 - Tipologie ed Individuazione degli Errori]]", "[[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]]", "[[Lezione 13 - Dizionari Coppie Chiave Valore e Strutture Complesse]]", "[[Comandi]]", "[[University]]"]
aliases: ["Lezione 15", "Eccezioni Python", "Gestione delle Eccezioni", "Try Except Raise"]
source: "Lezione 15 - Eccezioni.ipynb"
title: "Lezione 15 - Gestione delle Eccezioni Try Except e Raise"
date: '2026-12-19'
updated: '2026-12-19T22:50'
tags: [education/university, education/programming, education/python, education/lecture]
summary: "Gestione degli errori a runtime in Python: concetto di eccezione, cattura con try-except, gestione selettiva di più tipi di eccezione, sollevamento esplicito con raise ed esercizio lookup_inverso."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 15 - Gestione delle Eccezioni Try Except e Raise]]

# Lezione 15 - Gestione delle Eccezioni Try Except e Raise

## Sintesi Esecutiva
Questa quindicesima lezione (Sapienza Università di Roma, DIAG — a cura dei proff. A. Poggi, G. Santucci e M. Schaerf) affronta la <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>gestione delle eccezioni</b></font></mark> a tempo di esecuzione (*runtime*), proseguendo il discorso sugli errori avviato in [[Lezione 8.2 - Tipologie ed Individuazione degli Errori]]. Un'<mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>eccezione</b></font></mark> è un evento che interrompe il normale flusso di esecuzione del programma quando si verifica un errore a runtime (file inesistente, tipo incompatibile, indice fuori limite, chiave assente). La lezione mostra come <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>catturare e gestire</b></font></mark> tali eventi mediante il costrutto `try-except` (sia generico sia differenziato per specifici tipi di eccezione), come costruire cicli robusti di validazione dell'input con `while`, e come <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>sollevare esplicitamente un'eccezione</b></font></mark> nelle proprie funzioni tramite l'istruzione `raise`. Chiude l'esercizio pratico `lookup_inverso` sui dizionari di [[Lezione 13 - Dizionari Coppie Chiave Valore e Strutture Complesse]].

---

## Cos'è un'Eccezione?

Un'**eccezione** è un evento anomalo che si verifica a *runtime* e interrompe il normale flusso di esecuzione: si dice che Python **solleva** (*raises*) un'eccezione, terminando il programma e stampando sullo standard output il tipo di errore e la riga che lo ha causato.

| Situazione di Errore | Esempio in Codice | Eccezione Sollevata |
| :--- | :--- | :--- |
| Apertura di un file inesistente | `f = open('prova.txt')` | `FileNotFoundError` |
| Operazione su tipi incompatibili | `'stringa' // 2` | `TypeError` |
| Accesso a un indice fuori intervallo | `s[len(s)]` | `IndexError` |
| Accesso a una chiave assente nel dizionario | `d['giallo']` | `KeyError` |
| Divisione per zero | `5 / 0` | `ZeroDivisionError` |
| Conversione numerica non valida | `int('abc')` | `ValueError` |

---

## Catturare un'Eccezione: Istruzione `try - except`

**Gestire** un'eccezione significa **catturarla** prima che termini il programma, deviando l'esecuzione verso un blocco alternativo capace di reagire o correggere il problema.

```python
try:
    istruzione1
    istruzione2
    ...
except:
    istruzione_gestione1
    istruzione_gestione2
    ...
```

**Flusso di esecuzione:**
1. Vengono eseguite le istruzioni nel blocco `try`.
2. Se **nessuna eccezione** viene sollevata, il blocco `except` viene ignorato e il programma prosegue normalmente.
3. Se viene **sollevata un'eccezione**, l'esecuzione del blocco `try` si interrompe immediatamente e passa al blocco `except`.

### Pattern di Ripristino con Ciclo `while`
Un semplice `try-except` evita il crash ma non permette di riprovare l'operazione fallita. Combinandolo con un ciclo `while` e una variabile booleana sentinella si ottiene un'acquisizione robusta (es. apertura file o inserimento di un intero):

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

---

## Gestire Più Tipi di Eccezione

Poiché uno stesso blocco `try` può fallire per cause diverse, la sintassi completa consente di specificare più clausole `except`, ciascuna associata a un tipo specifico di eccezione:

```python
try:
    istruzione_o_blocco
except TipoEccezione1:
    gestione_1
except TipoEccezione2:
    gestione_2
```

### Esempio: Divisione con Doppia Gestione (`ZeroDivisionError` e `ValueError`)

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

---

## Sollevare un'Eccezione: Istruzione `raise`

Così come le funzioni predefinite sollevano eccezioni quando ricevono input invalidi, anche le funzioni definite dal programmatore possono segnalare condizioni anomale usando <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>`raise`</b></font></mark>, permettendo al chiamante di gestirle tramite `try-except`.

```python
raise Eccezione("Messaggio opzionale descrittivo")
```

Tra i tipi di eccezione standard utilizzabili con `raise`: `Exception`, `ValueError`, `ArithmeticError`, `LookupError`, `IndexError`, `MemoryError`, `ZeroDivisionError`.

### Esempio: Conversione Senza Approssimazione (`converti_in_intero`)
Se la stringa rappresenta un numero con parte decimale (es. `'3.7'`), `int(float(s))` troncherebbe silenziosamente; la funzione verifica `i != f` e solleva `ArithmeticError` (mentre `float(s)` può sollevare `ValueError` se `s` non è numerica):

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

> [!NOTE] Propagazione delle Eccezioni Non Catturate
> Se il chiamante non prevede una clausola `except ArithmeticError` (lasciandola commentata come nella versione base del notebook), l'eccezione sollevata da `converti_in_intero` non viene catturata e interrompe il programma mostrando il messaggio passato a `raise`.

---

## Esercizio: Lookup Inverso su Dizionario (`lookup_inverso`)

**Testo:** Scrivere una funzione `lookup_inverso(diz, val)` che, dato un dizionario `diz` e un valore `val`, restituisce la chiave a cui è associato `val`. Se nessun elemento del dizionario ha valore `val`, la funzione deve sollevare un'eccezione `LookupError` con un messaggio informativo.

```python
def lookup_inverso(diz, val):
    for chiave in diz:
        if diz[chiave] == val:
            return chiave
    raise LookupError('Il valore ' + str(val) + ' non compare nel dizionario.')

d = {'blu': 2, 'bianco': 4, 'rosso': 0}
print(lookup_inverso(d, 3))  # Solleva LookupError: Il valore 3 non compare nel dizionario.
```
