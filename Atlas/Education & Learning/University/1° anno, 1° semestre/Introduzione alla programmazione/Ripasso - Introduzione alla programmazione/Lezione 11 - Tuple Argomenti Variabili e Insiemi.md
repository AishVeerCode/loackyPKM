---
status: permanent
type: lecture
area: education
related: ["[[Lezione 9 - Liste Sequenze Mutabili e Operazioni]]", "[[Lezione 10 - Modello di Memoria Stack Heap e Oggetti Mutabili]]", "[[Lezione 6 - Funzioni Parametri Scope ed Esercizi Algoritmici]]", "[[Lezione 3 - Stringhe Metodi e Slicing]]", "[[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]]", "[[Comandi]]", "[[University]]"]
aliases: ["Lezione 11", "Tuple ed Insiemi", "Tuple Argomenti Variabili e Insiemi", "Insiemi Set Python"]
source: "Lezione 11 - Tuple_Insiemi.ipynb"
title: "Lezione 11 - Tuple Argomenti Variabili e Insiemi"
date: '2026-11-30'
updated: '2026-11-30T14:44'
tags: [education/university, education/programming, education/python, education/lecture]
summary: "Studio delle tuple immutabili, assegnazioni multiple, ritorni multipli, argomenti variabili (*args) e degli insiemi (set) con operatori insiemistici ed esercizi."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 11 - Tuple Argomenti Variabili e Insiemi]]

# Lezione 11 - Tuple Argomenti Variabili e Insiemi

## Sintesi Esecutiva
Dopo aver analizzato le liste in [[Lezione 9 - Liste Sequenze Mutabili e Operazioni]] e il modello di memoria Stack/Heap in [[Lezione 10 - Modello di Memoria Stack Heap e Oggetti Mutabili]], questa undicesima lezione (Sapienza Università di Roma, DIAG — a cura dei proff. D. Lembo, A. Poggi, G. Santucci e M. Schaerf) introduce due strutture dati fondamentali del linguaggio Python: le <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>tuple</b></font></mark> (`tuple`) e gli <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>insiemi</b></font></mark> (`set`). Le tuple modellano sequenze ordinate, eterogenee e rigorosamente **immutabili**, abilitando idiomi chiave come l'<mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>assegnazione multipla (tuple unpacking)</b></font></mark>, la restituzione di più valori da una funzione e la definizione di funzioni con <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>numero variabile di argomenti (`*args`)</b></font></mark>. Gli insiemi, al contrario, sono collezioni **mutabili**, **non ordinate** e prive di duplicati, dotate di metodi rapidi di modifica (`add`, `discard`) e di un'algebra completa di operatori insiemistici (`|`, `&`, `-`, `^`, `<=`, `>=`). La lezione si chiude con l'applicazione pratica alla deduplicazione di caratteri e con 6 esercizi algoritmici verificati con `tester_fun`.

---

## Confronto Strutturale tra Stringhe, Liste, Tuple e Insiemi

```mermaid
flowchart TD
    Collezioni["Collezioni di Dati in Python"]
    Sequenze["Sequenze Ordinate (Indicizzabili)"]
    NonOrd["Collezioni Non Ordinate (Non Indicizzabili)"]
    Str["str: Immutabile, Omogenea (soli caratteri)"]
    Tuple["tuple: Immutabile, Eterogenea"]
    List["list: Mutabile, Eterogenea"]
    Set["set: Mutabile, Senza Duplicati"]

    Collezioni --> Sequenze
    Collezioni --> NonOrd
    Sequenze --> Str
    Sequenze --> Tuple
    Sequenze --> List
    NonOrd --> Set
```

| Proprietà | `str` | `list` | `tuple` | `set` |
| :--- | :--- | :--- | :--- | :--- |
| **Sintassi letterale** | `'...'` / `"..."` | `[...]` | `(...)` o valori separati da `,` | `{...}` o `set()` |
| **Ordinata / Indicizzabile** | Sì (`s[i]`) | Sì (`l[i]`) | Sì (`t[i]`) | No (`TypeError` su `s[i]`) |
| **Mutabile** | No | Sì | No | Sì |
| **Eterogenea** | No (soli caratteri) | Sì | Sì | Sì (elementi immutabili/hashabili) |
| **Ammette duplicati** | Sì | Sì | Sì | No (elementi distinti) |

---

## Le Tuple (`tuple`)

### Definizione, Creazione e Immutabilità
Una <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>tupla</b></font></mark> è una sequenza **immutabile** capace di ospitare valori di qualunque tipo di dato. È concettualmente l'equivalente immutabile della lista (così come le stringhe viste in [[Lezione 3 - Stringhe Metodi e Slicing]] sono sequenze immutabili di soli caratteri).

Sintatticamente gli elementi sono racchiusi tra parentesi tonde `(` e `)` e separati da virgole; tuttavia, in molti contesti **le parentesi possono essere omesse** (*tuple packing*), poiché è la virgola a determinare la creazione della tupla.

```python
# Creazione con e senza parentesi tonde
coordinatePunto = (10, -3, 4)
print(coordinatePunto)        # (10, -3, 4)

coordinatePunto = 20, 1, 12   # Tuple packing implicito
print(coordinatePunto)        # (20, 1, 12)
print(coordinatePunto[1])     # 1

# Tentativo di modifica in-place -> solleva TypeError
coordinatePunto[0] = 25       # TypeError: 'tuple' object does not support item assignment
```

### Operatori, Funzioni Built-in e Costruttore `tuple()`
Alle tuple si applicano tutti gli operatori e le funzioni non mutazionali già introdotti per le liste:
- **Concatenazione:** `t1 + t2` (genera una nuova tupla).
- **Confronto:** `==`, `!=`.
- **Appartenenza:** `in`, `not in`.
- **Indicizzazione e slicing:** `t[i]`, `t[i:j]`.
- **Funzioni integrate:** `len(t)`, `min(t)`, `max(t)`, `sum(t)`.
- **Conversione `tuple(iterabile)`:** trasforma qualsiasi oggetto iterabile (lista, stringa, range, insieme) in una tupla. Invocata senza argomenti, `tuple()` restituisce la tupla vuota `()`.

### Metodi Disponibili per le Tuple
Poiché la tupla è immutabile, **non possiede alcun metodo modificatore** (niente `append`, `insert`, `pop`, `remove`, `sort`, `reverse`). Gli unici due metodi disponibili sono:
1. `t.count(x)`: restituisce il numero di occorrenze di `x` nella tupla.
2. `t.index(x)`: restituisce l'indice della prima occorrenza di `x` nella tupla (solleva `ValueError` se assente).

```python
t1 = ('a', 10, 'b', 20)
print(len(t1))            # 4
print(t1[1])              # 10
print(t1[:2])             # ('a', 10)

l = ['a', 20, 'b', 40]
t2 = tuple(l)             # ('a', 20, 'b', 40)
print(t1 + t2)            # ('a', 10, 'b', 20, 'a', 20, 'b', 40)
x = (t1 + t2).count('a')
print(x)                  # 2
```

### Tuple di Dimensione 1 (Singleton Tuple)

> [!WARNING] La Virgola Obbligatoria nelle Tuple a Singolo Elemento
> Per creare una tupla contenente un solo elemento è **indispensabile inserire una virgola finale** dopo l'elemento: `(3,)`. Senza la virgola, `(3)` viene interpretato da Python come una semplice espressione aritmetica tra parentesi di tipo `int`.

```python
t = (3,)       # Tupla di lunghezza 1
print(len(t))  # 1

t = (3)        # Intero 3 (NON è una tupla!)
print(t)       # 3
print(len(t))  # TypeError: object of type 'int' has no len()
```

---

## Assegnazioni Multiple, Ritorni Multipli e Argomenti Variabili

### 1. Assegnazioni Multiple (*Tuple Unpacking*)
Python permette di assegnare contemporaneamente più valori a più variabili in una singola istruzione. Dal punto di vista sintattico si tratta dello spacchettamento di una tupla sul lato destro nelle corrispondenti variabili sul lato sinistro dell'`=`.

```python
prezzo, quantita = 19.95, 12   # Equivalente a (prezzo, quantita) = (19.95, 12)
print((prezzo, quantita))      # (19.95, 12)
print(prezzo)                  # 19.95

# Dal punto di vista della potenza espressiva è equivalente a due assegnazioni distinte
prezzo = 20
quantita = 10
print(prezzo)                  # 20
```

### 2. Funzioni che Restituiscono Più Valori
Come approfondito per le funzioni in [[Lezione 6 - Funzioni Parametri Scope ed Esercizi Algoritmici]], l'istruzione `return` restituisce sempre un unico oggetto. Restituendo più espressioni separate da virgole (`return giorno, mese, anno`), Python impacchetta automaticamente i valori in una <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>tupla di ritorno</b></font></mark>, che il chiamante può spacchettare direttamente in variabili distinte (schema riutilizzato anche per i file in [[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]]).

```python
def leggiData():
    print("Inserisci una data")
    giorno = int(input("inserisci il giorno: "))
    mese = int(input("inserisci il mese: "))
    anno = int(input("inserisci l'anno: "))
    return giorno, mese, anno  # Equivalente a return (giorno, mese, anno)

g, m, a = leggiData()
print(g)
print(m)
print(a)
```

### 3. Funzioni con Numero Variabile di Argomenti (`*parametro`)
Anteponendo un asterisco `*` al nome del parametro formale nella firma della funzione (es. `def somma(*valori):`), la funzione accetta un **numero arbitrario di argomenti posizionali** (proprio come la funzione built-in `print()`).

> [!IMPORTANT] Natura del Parametro `*valori`
> All'interno del corpo della funzione, il parametro preceduto da `*` è fisicamente una **tupla** contenente tutti gli argomenti passati nella chiamata. Se la funzione viene invocata senza argomenti (`somma()`), il parametro assume il valore della tupla vuota `()`.

```python
from tester import tester_fun

def somma(*valori):
    totale = 0
    for elemento in valori:
        totale = totale + elemento
    return totale

tester_fun(somma, [1, 2, 3], 6)
tester_fun(somma, [5, 6], 11)
```

---

## Gli Insiemi (`set`)

### Proprietà e Creazione di Insiemi
Il tipo <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>`set` (insieme)</b></font></mark> modella il concetto matematico di insieme finito:
1. **Unicità degli elementi:** non sono ammessi duplicati; eventuali valori ripetuti vengono automaticamente eliminati alla creazione o all'inserimento.
2. **Assenza di ordine:** l'ordine degli elementi non è garantito né rilevante per l'uguaglianza (`{1, 2, 3} == {3, 1, 2}` è `True`).
3. **Non indicizzabilità:** non esiste alcun indice posizionale; tentare `insieme[i]` solleva `TypeError: 'set' object is not subscriptable`.
4. **Mutabilità:** è possibile aggiungere o rimuovere elementi in-place.

Esistono due modalità per creare un insieme:
- **Notazione letterale con parentesi graffe `{...}`:** elencando esplicitamente gli elementi (attenzione: `{}` crea un dizionario vuoto, **non** un insieme vuoto).
- **Costruttore `set()`:**
  - `set()` senza argomenti crea l'<mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>insieme vuoto</b></font></mark>.
  - `set(stringa)` crea l'insieme dei caratteri distinti della stringa.
  - `set(lista)` crea l'insieme degli elementi distinti della lista.

```python
insieme0 = set('palla')             # {'a', 'p', 'l'}
insieme1 = {1, 2, 'palla'}          # {1, 2, 'palla'}
insieme2 = set()                    # set() (insieme vuoto)
insieme3 = set('casa')              # {'s', 'a', 'c'}
insieme4 = set([1, 2, 3, 3, 2])     # {1, 2, 3}

print(insieme0, insieme1, insieme2, insieme3, insieme4)
print({1, 2, 3} == {3, 1, 2})       # True
# insieme1[1] -> TypeError: 'set' object is not subscriptable
```

### Modifica, Iterazione e Appartenenza
- `S.add(x)`: aggiunge `x` all'insieme `S` solo se non è già presente (nessun errore se duplicato).
- `S.discard(x)`: rimuove `x` dall'insieme `S` se presente; **non solleva errore** se `x` non appartiene all'insieme.
- `for e in S`: itera su tutti gli elementi di `S` in ordine non predeterminato.
- `x in S` / `x not in S`: verifica l'appartenenza in tempo medio $O(1)$.

```python
insieme1 = {1, 2, 'palla'}
insieme3 = set('casa')

insieme1.add(7)          # {1, 2, 'palla', 7}
insieme1.add('palla')    # Già presente: nessuna modifica
insieme3.discard('a')    # {'s', 'c'}
insieme3.discard('x')    # Assente: nessun errore

for e in insieme1:
    print(e)

print('a' in insieme1)   # False
print(7 in insieme1)     # True
```

### Algebra e Operatori sugli Insiemi

| Operatore | Metodo Equivalente | Semantica Matematica | Effetto |
| :--- | :--- | :--- | :--- |
| `A \| B` | `A.union(B)` | $A \cup B$ | Restituisce l'insieme unione di `A` e `B` |
| `A & B` | `A.intersection(B)` | $A \cap B$ | Restituisce l'insieme intersezione di `A` e `B` |
| `A - B` | `A.difference(B)` | $A \setminus B$ | Elementi in `A` che non appartengono a `B` |
| `A ^ B` | `A.symmetric_difference(B)` | $A \triangle B = (A \setminus B) \cup (B \setminus A)$ | Elementi presenti in uno solo dei due insiemi (esclusi quelli comuni) |
| `A <= B` | `A.issubset(B)` | $A \subseteq B$ | `True` se ogni elemento di `A` appartiene a `B` |
| `A >= B` | `A.issuperset(B)` | $A \supseteq B$ | `True` se `A` contiene tutti gli elementi di `B` |

> [!TIP] Applicazione della Differenza Simmetrica (`^`)
> Se le risposte corrette di un test Vero/Falso formano l'insieme $S = \{A, B, D, F\}$ e le risposte fornite dallo studente sono $R = \{A, D, G\}$, allora l'insieme degli errori è esattamente $E = S \triangle R = S\text{.symmetric\_difference}(R) = \{B, F, G\}$ (risposte omesse $B, F$ e risposta errata $G$). Il numero totale di errori è $\text{len}(E) = 3$.

```python
insieme1 = {1, 2, 3}
insieme2 = {3, 'a', 'b'}

print('Unione:', insieme1 | insieme2)                 # {1, 2, 3, 'a', 'b'}
print('Intersezione:', insieme1 & insieme2)           # {3}
print('Differenza:', insieme1 - insieme2)             # {1, 2}
print('Differenza simmetrica:', insieme1 ^ insieme2)  # {1, 2, 'a', 'b'}
print('Contenimento ?:', insieme1 <= insieme2)        # False
```

### Esercizio Guidato: Caratteri Distinti Ordinati con gli Insiemi (`creaInsieme`)
Scrivere una funzione che riceve una stringa e restituisce la lista dei suoi caratteri **distinti** ordinata alfabeticamente. Poiché la conversione `set(s)` elimina i duplicati ma fa perdere l'ordine originale di apparizione, la lista risultante viene ordinata alfabeticamente con `.sort()`.

> [!CAUTION] Trappola `return lista.sort()`
> Il metodo `lista.sort()` modifica la lista in-place e restituisce `None`. Scrivere `return lista.sort()` è errato: occorre prima eseguire `lista.sort()` e poi `return lista`.

```python
from tester import tester_fun

def creaInsieme(s):
    insieme = set(s)
    lista = list(insieme)
    print("lista:", lista)
    lista.sort()
    return lista

tester_fun(creaInsieme, ["paperopoli"], ['a', 'e', 'i', 'l', 'o', 'p', 'r'])
tester_fun(creaInsieme, ["casa bella"], [' ', 'a', 'b', 'c', 'e', 'l', 's'])
```

---

## Risoluzione Dettagliata dei 6 Esercizi con `tester_fun`

### Esercizio 1: Elemento Più Frequente (`maxfrequenza`)
**Testo:** Scrivere una funzione che prende in ingresso una lista non vuota `l` e restituisce l'elemento più frequente. Se più elementi compaiono lo stesso numero di volte, restituire quello che compare più all'inizio della lista.

```python
from tester import tester_fun

def maxfrequenza(l):
    ris = l[0]
    maxfreq = l.count(l[0])
    for el in l:
        if l.count(el) > maxfreq:
            ris = el
            maxfreq = l.count(el)
    return ris

tester_fun(maxfrequenza, [[1, 2, 3, 4, 2, 3, 2]], 2)
tester_fun(maxfrequenza, [[1, 2, 3, 4, 2, 3, 2, 'alfa', 1, 1, 1]], 1)
tester_fun(maxfrequenza, [[1, 2, 3, 4, 2, 3, 'alfa', 'a', 'a', 1, 'a']], 'a')
tester_fun(maxfrequenza, [['a', 1]], 'a')
tester_fun(maxfrequenza, [[1]], 1)
```

---

### Esercizio 2: Filtro per Sottostringa e Ordinamento (`listaContiene`)
**Testo:** Scrivere una funzione che prende in ingresso una lista `l` di stringhe ed una stringa `s` e restituisce la lista composta dagli elementi di `l` che contengono `s`, ordinata alfabeticamente.

```python
from tester import tester_fun

def listaContiene(l, s):
    ris = []
    for el in l:
        if s in el:
            ris.append(el)
    ris.sort()
    return ris

tester_fun(listaContiene, [['casa', 'sala', 'pasta', 'prosciutto'], 'sa'], ['casa', 'sala'])
tester_fun(listaContiene, [['casa', 'sala', 'pasta', 'prosciutto'], 'a'], ['casa', 'pasta', 'sala'])
tester_fun(listaContiene, [['casa', 'saluti', 'sala', 'pasta', 'prosciutto'], 'sa'], ['casa', 'sala', 'saluti'])
tester_fun(listaContiene, [['casa', 'sala', 'pasta', 'prosciutto'], 'se'], [])
tester_fun(listaContiene, [['salto', 'casa', 'sala', 'pasta', 'prosciutto'], 'sa'], ['casa', 'sala', 'salto'])
```

---

### Esercizio 3: Selezione Posizionale con Indici Positivi e Negativi (`listaSelezioni`)
**Testo:** Scrivere una funzione che prende in input una lista `ls` di stringhe ed una lista `ln` di numeri e restituisce una nuova lista contenente le stringhe di `ls` alle posizioni indicate in `ln`, ignorando gli indici fuori intervallo $[-\text{len}(ls), \text{len}(ls)-1]$.

```python
from tester import tester_fun

def listaSelezioni(ls, ln):
    ris = []
    n = len(ls)
    for idx in ln:
        if -n <= idx < n:
            ris.append(ls[idx])
    return ris

tester_fun(listaSelezioni, [['casa', 'sala', 'pasta', 'prosciutto'], [2, 3, 0]], ['pasta', 'prosciutto', 'casa'])
tester_fun(listaSelezioni, [['casa', 'sala', 'pasta', 'prosciutto'], [2, 7, -1]], ['pasta', 'prosciutto'])
tester_fun(listaSelezioni, [['casa', 'saluti', 'sala', 'pasta', 'prosciutto'], [2, -3, 0, 6]], ['sala', 'sala', 'casa'])
tester_fun(listaSelezioni, [['casa', 'sala', 'pasta', 'prosciutto'], [0, -5, -4, 0]], ['casa', 'casa', 'casa'])
tester_fun(listaSelezioni, [['salto', 'casa', 'sala', 'pasta', 'prosciutto'], [-1, 3, 3, -7]], ['prosciutto', 'pasta', 'pasta'])
```

---

### Esercizio 4: Conteggio Iniziali Uguali (`contaIniziali`)
**Testo:** Scrivere una funzione che prende in input due liste di stringhe `l1` e `l2` e restituisce il numero di volte in cui le stringhe nella stessa posizione iniziano per lo stesso carattere (gestendo correttamente eventuali stringhe vuote).

```python
from tester import tester_fun

def contaIniziali(l1, l2):
    ris = 0
    for i in range(min(len(l1), len(l2))):
        if l1[i] != '' and l2[i] != '' and l1[i][0] == l2[i][0]:
            ris += 1
    return ris

tester_fun(contaIniziali, [['casa', 'sala', 'pasta', 'prosciutto'], ['sala', 'pasta', 'prosciutto', 'casa', 'saluti']], 1)
tester_fun(contaIniziali, [['casa', 'sala', 'pasta', 'prosciutto'], ['pasta', 'palla', 'prosciutto']], 1)
tester_fun(contaIniziali, [['casa', 'saluti', 'sala', 'pasta', 'prosciutto'], ['casa', 'sala', 'pasta', 'prosciutto']], 3)
tester_fun(contaIniziali, [['sala', 'pasta', 'prosciutto'], ['casa', 'casa', 'casa']], 0)
tester_fun(contaIniziali, [['salto', 'casa', 'sala', 'pasta', 'prosciutto'], ['casa', '', 'sala', 'pasta', 'prosciutto']], 3)
```

---

### Esercizio 5: Accoppiamento in Lista di Tuple (`unisci`)
**Testo:** Scrivere una funzione che riceve in ingresso due liste di stringhe `l1` ed `l2` e restituisce una nuova lista di lunghezza uguale al minimo tra le lunghezze di `l1` ed `l2` in cui ogni elemento è una tupla composta dai valori corrispondenti in `l1` e `l2`.

```python
from tester import tester_fun

def unisci(l1, l2):
    ris = []
    for i in range(min(len(l1), len(l2))):
        ris.append((l1[i], l2[i]))
    return ris

tester_fun(unisci, [['casa', 'sala', 'pasta', 'prosciutto'], ['sala', 'pasta', 'prosciutto', 'casa', 'saluti']], [('casa', 'sala'), ('sala', 'pasta'), ('pasta', 'prosciutto'), ('prosciutto', 'casa')])
tester_fun(unisci, [['casa', 'sala', 'pasta', 'prosciutto'], ['pasta', 'palla', 'prosciutto']], [('casa', 'pasta'), ('sala', 'palla'), ('pasta', 'prosciutto')])
tester_fun(unisci, [['casa', 'saluti', 'sala', 'pasta', 'prosciutto'], ['casa', 'sala', 'pasta', 'prosciutto']], [('casa', 'casa'), ('saluti', 'sala'), ('sala', 'pasta'), ('pasta', 'prosciutto')])
tester_fun(unisci, [['sala', 'pasta', 'prosciutto'], ['casa', 'casa', 'casa']], [('sala', 'casa'), ('pasta', 'casa'), ('prosciutto', 'casa')])
tester_fun(unisci, [['salto', 'casa', 'sala', 'pasta', 'prosciutto'], []], [])
```

---

### Esercizio 6: Insieme dei Divisori Comuni (`divisoriComuni`)
**Testo:** Scrivere una funzione che prende in ingresso una lista di numeri interi `l` e restituisce l'insieme dei numeri che sono divisori di **tutti** i numeri della lista.

**Strategia Insiemistica:** Per ciascun intero $n \in l$, si costruisce l'insieme dei suoi divisori positivi $D(n) = \{d \in \mathbb{N} \mid 1 \le d \le n \land n \bmod d = 0\}$ e si calcola l'intersezione progressiva:
$$\text{ris} = \bigcap_{n \in l} D(n)$$

```python
from tester import tester_fun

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

tester_fun(divisoriComuni, [[2, 4]], {1, 2})
tester_fun(divisoriComuni, [[4, 6, 8]], {1, 2})
tester_fun(divisoriComuni, [[3, 6, 12]], {1, 3})
tester_fun(divisoriComuni, [[25, 5, 15]], {1, 5})
tester_fun(divisoriComuni, [[2, 3]], {1})
```
