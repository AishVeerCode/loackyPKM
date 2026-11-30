---
status: permanent
type: lecture
area: education
related: ["[[Lezione 9 - Liste Sequenze Mutabili e Operazioni]]", "[[Lezione 11 - Tuple Argomenti Variabili e Insiemi]]", "[[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]]", "[[Comandi]]", "[[University]]"]
aliases: ["Lezione 13", "Dizionari", "Dizionari Coppie Chiave Valore e Strutture Complesse", "Dict Python"]
source: "Lezione 13 - Dizionari.ipynb"
title: "Lezione 13 - Dizionari Coppie Chiave Valore e Strutture Complesse"
date: '2026-11-30'
updated: '2026-11-30T14:51'
tags: [education/university, education/programming, education/python, education/lecture]
summary: "Studio dei dizionari Python (coppie chiave-valore): proprietà, chiavi immutabili, operatori, metodi e view objects, conteggio frequenze, inversione di dizionari, strutture annidate su CSV ed esercizi."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 13 - Dizionari Coppie Chiave Valore e Strutture Complesse]]

# Lezione 13 - Dizionari Coppie Chiave Valore e Strutture Complesse

## Sintesi Esecutiva
L'analisi della frequenza di caratteri e parole nei file di testo introdotti in [[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]] evidenzia i limiti strutturali delle liste: una lista indicizzata per posizione funziona solo per alfabeti piccoli e ordinati (come le 26 lettere `a`–`z`), mentre una lista di coppie `[elemento, conteggio]` impone una ricerca lineare inefficiente a ogni aggiornamento. Questa tredicesima lezione (Sapienza Università di Roma, DIAG — a cura dei proff. D. Lembo, A. Poggi, G. Santucci e M. Schaerf) introduce i <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>dizionari (`dict`)</b></font></mark>, strutture dati associative mutabili basate su coppie <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>`chiave : valore`</b></font></mark> con accesso diretto tramite chiave. Vengono trattati i vincoli di immutabilità e unicità delle chiavi, gli operatori e le funzioni integrate, i metodi essenziali (`get`, `pop`, `copy`, `clear`, `keys`, `values`) e la semantica dinamica dei <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>dictionary view objects</b></font></mark>. La lezione sviluppa inoltre pattern avanzati come l'<mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>inversione di un dizionario</b></font></mark>, la classifica *Top Ten* delle parole e la modellazione di file CSV mediante dizionari di liste e dizionari di dizionari, chiudendo con 4 esercizi verificati con `tester_fun`.

---

## Motivazione: Frequenza dei Caratteri con Liste vs Dizionari

Prima di introdurre i dizionari, il problema del conteggio delle frequenze dei caratteri in un file mostra due approcci con liste e i rispettivi compromessi:

1. **Lista posizionale a 26 elementi (`fCaratteri`):** associa a ogni lettera minuscola `c` l'indice `ord(c) - ord('a')`. Accesso rapido $O(1)$, ma applicabile **solo** a domini piccoli con ordinamento fisso (inadatta all'intero set UTF-8).
2. **Lista di coppie `[carattere, conteggio]` (`fCaratteri2` + `aggiornaConto`):** gestisce qualsiasi carattere senza sprechi di memoria, ma a ogni carattere letto deve scandire linearmente tutta la lista ($O(k)$) per trovare la coppia da incrementare.
3. **Dizionario (`fCaratteriDiz`):** unisce i vantaggi di entrambi gli approcci — **nessuno spreco** per caratteri assenti e **accesso diretto** $O(1)$ per chiave.

```python
# Caso 1: Lista a 26 posizioni (solo lettere a-z)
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

# Caso 2: Lista di coppie [carattere, conteggio] (scansione lineare)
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

---

## Anatomia dei Dizionari (`dict`)

### Le 6 Proprietà Cardine
Un dizionario è una collezione associativa di coppie `chiave : valore` racchiusa tra parentesi graffe `{...}`:

1. **Mutabilità:** è possibile aggiungere, modificare o rimuovere coppie in-place (come per le liste di [[Lezione 9 - Liste Sequenze Mutabili e Operazioni]]).
2. **Irrilevanza dell'ordine nei confronti:** per `==` e `!=` contano esclusivamente le coppie presenti, non la loro posizione.
3. **Univocità delle chiavi:** ogni chiave compare al massimo una volta; assegnare a una chiave già esistente sovrascrive il valore associato.
4. **Accesso diretto tramite chiave:** la chiave svolge il ruolo dell'indice posizionale delle sequenze (`d[chiave]`).
5. **Appartenenza sulle sole chiavi:** `x in d` e `x not in d` verificano se `x` è una **chiave** di `d` (non un valore né una coppia).
6. **Immutabilità delle chiavi / Libertà sui valori:** le chiavi possono avere tipi eterogenei ma devono essere rigorosamente **immutabili** (`int`, `float`, `str`, `tuple` di elementi immutabili — vedi [[Lezione 11 - Tuple Argomenti Variabili e Insiemi]]). I valori possono invece essere di qualsiasi tipo, incluse liste e altri dizionari.

```python
d = {}                  # Dizionario vuoto
d['a'] = 3              # Inserisce coppia 'a': 3
d['b'] = 5              # Inserisce coppia 'b': 5
d['a'] = 7              # Sovrascrive il valore della chiave 'a' -> 7
d[1] = [1, 2, 4]        # Chiave int, valore lista
# d[[1]] = 3            # TypeError: unhashable type: 'list'

d = {'a': 777, 'b': 'casa', 'z': 99}
print(d['a'], d['b'], d['z'])
```

### Operatori, Funzioni Built-in e Scansione

| Sintassi | Descrizione |
| :--- | :--- |
| `d1 == d2` / `d1 != d2` | Confronto di uguaglianza/disuguaglianza tra coppie `chiave:valore` (ordine irrilevante) |
| `d[key]` | Accesso diretto al valore associato a `key` (solleva `KeyError` se assente) |
| `len(d)` | Numero totale di coppie `chiave:valore` presenti nel dizionario |
| `key in d` / `key not in d` | Verifica la presenza/assenza di `key` tra le **chiavi** di `d` |
| `max(d)` / `min(d)` | Chiave massima/minima (solo se le chiavi sono reciprocamente confrontabili) |
| `sum(d)` | Somma delle **chiavi** (solo se tutte numeriche `int`/`float`) |

> [!NOTE] Scansione di un Dizionario
> Il ciclo `for key in d:` itera sulle **chiavi** del dizionario; il valore corrispondente si recupera tramite `d[key]`:
> ```python
> for key in d:
>     print(key, d[key])
> ```

---

## Metodi Fondamentali e Dictionary View Objects

| Metodo | Firma | Comportamento |
| :--- | :--- | :--- |
| `clear` | `d.clear()` | Svuota completamente il dizionario in-place |
| `copy` | `d.copy()` | Restituisce una copia superficiale (*shallow copy*) del dizionario |
| `get` | `d.get(key[, default])` | Restituisce `d[key]` se presente, altrimenti `default` (`None` se omesso) senza sollevare `KeyError` |
| `pop` | `d.pop(key)` | Rimuove la coppia con chiave `key` e ne restituisce il valore (solleva `KeyError` se assente) |
| `keys` | `d.keys()` | Restituisce un *dictionary view object* su tutte le chiavi |
| `values` | `d.values()` | Restituisce un *dictionary view object* su tutti i valori |

> [!IMPORTANT] Semantica Dinamica dei *Dictionary View Objects*
> `d.keys()` e `d.values()` **non** restituiscono liste statiche, bensì viste dinamiche collegate al dizionario:
> - **Aggiornamento live:** ogni inserimento o rimozione in `d` si riflette immediatamente sulle viste già estratte.
> - **Iterabili ma non indicizzabili:** supportano `for` e `in`, ma non l'accesso per indice `v[0]`.
> - **Materializzazione in lista:** per indicizzare o ordinare occorre convertirle esplicitamente con `list(d.keys())` o `list(d.values())`.

```python
d2 = {1: 'palla', 2: 'pelle'}
o = d2.keys()
v = d2.values()
print(list(o), list(v))      # [1, 2] ['palla', 'pelle']

d2.pop(1)                    # Restituisce 'palla'; rimuove chiave 1
print(d2.get(1))             # None
print(d2.get(2))             # 'pelle'

d2[3] = "nuovo elemento"     # La modifica si riflette automaticamente in o e v
print(list(o))               # [2, 3]
print(list(v))               # ['pelle', 'nuovo elemento']
```

---

## Pattern Applicativi: Frequenze, Ordinamento e Inversione

### 1. Conteggio Frequenze con `get(k, 0)`
L'idioma canonico di accumulo su dizionario sostituisce l'`if-else` di inizializzazione con una sola riga:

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

Una variante pre-inizializzata (`fCaratteriDiz2`) crea preventivamente le 26 chiavi `'a'..'z'` con valore `0`, utile solo quando si vogliono mantenere nel risultato anche i caratteri con frequenza nulla.

### 2. Stampa Ordinata e Classifica *Top Ten* delle Parole
Poiché un dizionario non espone un metodo `.sort()`, l'ordinamento si effettua estraendo chiavi o valori in liste:

```python
# Stampa in ordine alfabetico di chiave
l = list(frequenze.keys())
l.sort()
for k in l:
    print(k, frequenze[k])

# Top Ten delle frequenze distinte (con gestione ex aequo)
vd = list(set(fp.values()))
vd.sort(reverse=True)
for elem in vd[:10]:
    print(elem, end=" ")
    for k in fp:
        if fp[k] == elem:
            print(k, end=" ")
    print()
```

### 3. Dizionario Invertito (`invertiDizionario`)
Invertire un dizionario significa trasformare i valori in chiavi e le chiavi in valori (ad esempio per passare da `{carattere: frequenza}` a `{frequenza: [caratteri]}`).

> [!CAUTION] I Due Vincoli dell'Inversione
> 1. **Immutabilità dei valori originari:** diventando nuove chiavi, i valori del dizionario di partenza devono essere immutabili.
> 2. **Non univocità dei valori originari:** poiché più chiavi possono condividere lo stesso valore, la struttura invertita deve associare a ciascun valore la **lista** di tutte le chiavi corrispondenti.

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

---

## Evoluzione della Modellazione Dati CSV (`esami1.csv`)

```mermaid
flowchart LR
    L1["1. Lista di liste per 1 studente: [['Analisi', '28'], ...]"]
    L2["2. Dizionario di liste di liste: {'Mario': [['Analisi', '28'], ...]}"]
    L3["3. Dizionario di liste di dizionari: {'Mario': [{'Esame': 'Analisi', 'Voto': '28'}]}"]

    L1 -->|"Tutti gli studenti in un solo passaggio"| L2
    L2 -->|"Accesso leggibile per nome campo"| L3
```

Quando il numero di colonne di un file CSV cresce (es. esame, voto, data, docente, aula), ricordare gli indici numerici (`elem[0]`, `elem[1]`) rende il codice fragile. Associare a ogni studente una **lista di dizionari** consente di accedere ai dati tramite chiavi auto-esplicative (`elem['Esame']`, `elem['Voto']`):

```python
def listaEsami(file):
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

---

## Risoluzione Dettagliata dei 4 Esercizi Finali con `tester_fun`

### Esercizio 1: Totale Importi per Persona (`sommaImporti`)
**Testo:** Scrivere una funzione che riceve un file CSV con righe `Nome,Importo` (interi, oppure file vuoto) e restituisce un dizionario con il totale guadagnato per ciascuna persona (`{}` se il file è vuoto).

```python
from tester import tester_fun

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

tester_fun(sommaImporti, ["importi1.csv"], {'Mario': 23, 'Giorgio': 15, 'Michela': 37})
tester_fun(sommaImporti, ["importi2.csv"], {'Alberto': 45, 'Mario': 13, 'Giorgio': 15, 'Michela': 37})
tester_fun(sommaImporti, ["vuoto.csv"], {})
```

---

### Esercizio 2: Dizionario delle Altezze nel Tempo (`creaDizionarioAltezze`)
**Testo:** Scrivere una funzione che legge un file CSV con i nomi delle persone nella prima riga e le rispettive altezze nelle righe successive, restituendo un dizionario `{nome: [lista_altezze_come_stringhe]}` (`{}` se il file è vuoto).

```python
from tester import tester_fun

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

tester_fun(creaDizionarioAltezze, ['altezze.csv'], {'Marco': ['1.50', '1.55', '1.66', '1.74'], 'Lucio': ['1.60', '1.65', '1.75', '1.76'], 'Giovanni': ['1.45', '1.49', '1.58', '1.70']})
tester_fun(creaDizionarioAltezze, ['vuoto.csv'], {})
```

---

### Esercizio 3: Studenti con Tutti i Voti Almeno 27 (`voti`)
**Testo:** Scrivere una funzione che legge il file CSV degli esami (intestazione + righe `Studente,Esame,Voto`) e restituisce la lista ordinata alfabeticamente degli studenti che hanno conseguito almeno 27 in **tutti** i loro esami.

```python
from tester import tester_fun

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

tester_fun(voti, ['esami1.csv'], ['Giovanni', 'Maria'])
tester_fun(voti, ['esami2.csv'], ['Giovanni', 'Maria', 'Mario'])
```

---

### Esercizio 4: Rubrica Telefonica Google Contacts (`infoContatto`)
**Testo:** Data una rubrica nel formato CSV di Google (`rubricaGoogle.csv`), modellare la struttura dati più opportuna e scrivere una funzione che, ricevuti `file`, una sottostringa `nome` e il nome `campo` di una colonna, restituisce la lista di coppie `[nome_completo, valore_campo]` per tutti i contatti il cui nome contiene `nome`.

**Scelta Strutturale:** Una **lista di dizionari** (uno per contatto, con chiavi pari ai nomi delle colonne della prima riga del CSV) permette accesso leggibile per nome di campo (`contatto[campo]`), preserva l'ordine del file e gestisce senza collisioni eventuali contatti omonimi.

```python
from tester import tester_fun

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

tester_fun(infoContatto, ["rubricaGoogle.csv", "Stilton", "Given Name"], [['Geronimo Stilton', 'Geronimo'], ['Tea Stilton', 'Tea']])
tester_fun(infoContatto, ["rubricaGoogle.csv", "Mouse", "Given Name"], [['Mickey Mouse', 'Mickey'], ['Minnie Mouse', 'Minnie']])
tester_fun(infoContatto, ["rubricaGoogle.csv", "paperino", "Phone 1 - Value"], [['paolino paperino', '+1 1111111']])
```
