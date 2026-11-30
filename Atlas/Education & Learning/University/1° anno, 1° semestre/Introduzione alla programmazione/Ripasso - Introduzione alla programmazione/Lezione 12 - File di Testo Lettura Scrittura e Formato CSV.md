---
status: permanent
type: lecture
area: education
related: ["[[Lezione 3 - Stringhe Metodi e Slicing]]", "[[Lezione 9 - Liste Sequenze Mutabili e Operazioni]]", "[[Lezione 11 - Tuple Argomenti Variabili e Insiemi]]", "[[Lezione 0.1 - Rappresentazione dei Caratteri e Dati Multimediali]]", "[[Comandi]]", "[[University]]"]
aliases: ["Lezione 12", "File di Testo", "File di Testo Lettura Scrittura e Formato CSV", "Gestione File e CSV Python"]
source: "Lezione 12 - File.ipynb"
title: "Lezione 12 - File di Testo Lettura Scrittura e Formato CSV"
date: '2026-11-30'
updated: '2026-11-30T14:44'
tags: [education/university, education/programming, education/python, education/lecture]
summary: "Gestione dei file di testo UTF-8 in Python: apertura, chiusura, cursore di lettura (read, readlines, readline, for), path, scrittura (w/a), costrutto with, split/strip, formato CSV ed esercizi."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]]

# Lezione 12 - File di Testo Lettura Scrittura e Formato CSV

## Sintesi Esecutiva
La persistenza dei dati oltre il ciclo di vita della memoria centrale richiede l'interazione diretta con il file system. Questa dodicesima lezione (Sapienza Università di Roma, DIAG — a cura dei proff. D. Lembo, A. Poggi, G. Santucci e M. Schaerf) affronta la <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>gestione dei file di testo in Python</b></font></mark>, intesi come sequenze di caratteri UNICODE (con codifica standard `UTF-8`, introdotta in [[Lezione 0.1 - Rappresentazione dei Caratteri e Dati Multimediali]]) organizzate in righe terminate da `\n`. Vengono analizzate le quattro modalità canoniche di lettura (`read()`, `readlines()`, `readline()`, iterazione `for`), il meccanismo del <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>cursore di lettura sequenziale</b></font></mark>, la distinzione tra path relativi e assoluti, la scrittura su disco (`'w'` e `'a'`) e la chiusura sicura tramite `close()` e costrutto <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>`with`</b></font></mark>. Nella seconda parte vengono approfonditi la tokenizzazione testuale con `strip()` e le sottili differenze tra `split()` e `split(',')`, fino all'elaborazione strutturata di <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>file CSV (Comma Separated Values)</b></font></mark> e alla risoluzione completa degli esercizi finali.

---

## Ciclo di Vita e Struttura di un File di Testo

Un file di testo è una sequenza lineare di caratteri UNICODE codificati (di norma `UTF-8`) in cui la separazione tra righe è rappresentata esplicitamente dal carattere di newline `\n`.

```mermaid
flowchart LR
    Open["1. Apertura: open(nome, modo, encoding='UTF-8')"]
    IO["2. Operazioni I/O (Lettura / Scrittura con Cursore)"]
    Close["3. Chiusura: f.close() o uscita da with"]
    Disk["Flush su Disco e Rilascio Risorse OS"]

    Open --> IO
    IO --> Close
    Close --> Disk
```

### Modalità di Apertura di `open()`

| Modalità | Significato | Se il file non esiste | Se il file esiste già |
| :--- | :--- | :--- | :--- |
| `'r'` (default) | Lettura (*read*) | Solleva `FileNotFoundError` | Apre in lettura con cursore all'inizio |
| `'w'` | Scrittura (*write*) | Crea un nuovo file vuoto | **Cancella tutto il contenuto precedente** e sovrascrive |
| `'a'` | Accodamento (*append*) | Crea un nuovo file vuoto | Mantiene il contenuto e posiziona il cursore alla fine |

### Percorsi (*Path*) Relativi e Assoluti
Quando il file non si trova nella stessa cartella dello script, occorre indicarne il percorso:
1. **Stessa cartella:** `open("prova.txt", encoding="UTF-8")`
2. **Path relativo** (dipende dalla directory di lavoro del programma): `open("dati/prova.txt", encoding="UTF-8")`
3. **Path assoluto** (indipendente dalla posizione dello script; inizia con `/` su Unix/macOS o lettera disco come `C:` su Windows): `open("/Users/user/Desktop/dati/prova.txt", encoding="UTF-8")`

> [!NOTE] Separatori di Path tra Sistemi Operativi
> Python accetta ovunque lo slash `/` (Unix/Linux/macOS). Se si usa il backslash `\` di Windows all'interno di una stringa Python, occorre raddoppiarlo (`\\`) perché singolo funge da carattere di escape (es. `"\\Users\\user\\Desktop\\dati\\prova.txt"`).

---

## Lettura di File di Testo e Comportamento del Cursore

Python offre quattro modalità principali per leggere un oggetto file `f = open("Esempio.txt", encoding="UTF-8")`:

| Metodo / Costrutto | Cosa Legge | Tipo Restituito | Comportamento a Fine File (EOF) |
| :--- | :--- | :--- | :--- |
| `f.read()` | Tutto il contenuto residuo | `str` (con `\n`) | Restituisce `""` (stringa vuota) |
| `f.read(N)` | Al più `N` caratteri dal cursore | `str` | Restituisce `""` |
| `f.readlines()` | Tutte le righe residue | `list` di `str` (con `\n`) | Restituisce `[]` (lista vuota) |
| `f.readline()` | Una singola riga | `str` (con `\n` finale) | Restituisce `""` |
| `for riga in f:` | Iterazione una riga alla volta | `str` (con `\n` finale) | Il ciclo termina |

```python
# 1. read() - intero file (o primi N caratteri) in una stringa
f = open("Esempio.txt", encoding="UTF-8")
s = f.read()
f.close()
print(s)

f = open("Esempio.txt", encoding="UTF-8")
s = f.read(10)
f.close()

# 2. readlines() - lista di tutte le righe
f = open("Esempio.txt", encoding="UTF-8")
l = f.readlines()
f.close()
print("l=", l)

# 3. readline() - lettura controllata con ciclo while
f = open("Esempio.txt", encoding="UTF-8")
riga = f.readline()
while len(riga) > 0:
    print(riga, end='')  # end='' evita la doppia andata a capo
    riga = f.readline()
f.close()

# 4. Scansione diretta con ciclo for
f = open("Esempio.txt", encoding="UTF-8")
for elem in f:
    print(len(elem), elem, end='')
f.close()
```

### Meccanica del Cursore Interno

> [!IMPORTANT] Avanzamento Monotono del Cursore di Lettura
> L'oggetto file mantiene un <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>cursore di posizione</b></font></mark> che parte dall'inizio del file all'apertura e avanza a ogni operazione di lettura (`read`, `readlines`, `readline`, `for`).
> - Due chiamate consecutive a `f.read()` senza chiudere e riaprire il file fanno sì che la seconda restituisca `""` (e analogamente `[]` per `readlines()`).
> - Le modalità sono combinabili: chiamare `f.read()` dopo una `f.readline()` legge tutto il file a partire dalla seconda riga fino alla fine.
> - Per rileggere il file dall'inizio occorre **chiuderlo e riaprirlo**.

### Polimorfismo sugli Iterabili: Funzione `stampa(x)`
Poiché un oggetto file è un iterabile esattamente come una stringa, una lista o un `range`, il medesimo ciclo `for elem in x` funziona uniformemente su tutti e quattro i tipi:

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

### Lettura a Blocchi di `N` Caratteri (`stampaCaratteri`)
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

---

## Scrittura su File e Costrutto `with`

### Regole Critiche della Scrittura
1. L'apertura in modalità `'w'` **tronca/cancella** immediatamente un file esistente; per preservare i dati preesistenti si utilizza `'a'` (*append*).
2. I dati scritti restano in un buffer di memoria e vengono consolidati **fisicamente su disco solo alla chiusura (`close()`)**: dimenticare `fout.close()` può lasciare il file incompleto o illeggibile.
3. I due metodi equivalenti per scrivere una stringa `s` su `fout` sono:
   - `fout.write(s)` (scrive esattamente `s`, senza aggiungere `\n`).
   - `print(s, end='', file=fout)` (senza `end=''`, `print` aggiunge automaticamente un `\n` finale).

```python
# Copia riga per riga in modalità write ('w')
fin = open("Esempio.txt", "r", encoding="UTF-8")
fout = open("Copia_Esempio.txt", "w", encoding="UTF-8")
print(file=fout)  # Aggiunge una riga vuota iniziale
for riga in fin:
    print(riga, end="", file=fout)
fin.close()
fout.close()

# Accodamento in modalità append ('a')
fin = open("Esempio.txt", "r", encoding="UTF-8")
fout = open("Copia_Esempio.txt", "a", encoding="UTF-8")
print(file=fout)
for riga in fin:
    print(riga, end="", file=fout)
fin.close()
fout.close()
```

### Gestione Automatica con `with`
L'istruzione <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>`with open(...) as ...:`</b></font></mark> (*context manager*) apre il file e garantisce la sua **chiusura automatica** all'uscita dal blocco indentato, prevenendo dimenticanze e file bloccati.

```python
fin = open("Esempio.txt", "r", encoding="UTF-8")
with open("Copia_Esempio.txt", "w", encoding="UTF-8") as fout:
    s = fin.read()
    fout.write(s)
fin.close()  # fout è già stato chiuso automaticamente da with
```

---

## Elaborazione Testuale: `strip()`, `split()` e Pulizia delle Parole

### 1. Pulizia dei Bordi con `strip()` e Filtraggio Righe
Come visto in [[Lezione 3 - Stringhe Metodi e Slicing]], `riga.strip()` rimuove spazi (`' '`), tabulazioni (`'\t'`) e ritorni a capo (`'\n'`) solo all'inizio e alla fine della stringa (mai al centro). Il test `len(riga.strip()) > 0` permette di scartare righe vuote o contenenti soli spazi bianchi.

```python
# Copia solo le righe non vuote
fin = open("Esempio.txt", "r", encoding="UTF-8")
fout = open("Copia_Esempio_righe_piene.txt", "w", encoding="UTF-8")
for riga in fin:
    if len(riga.strip()) > 0:
        print(riga, end="", file=fout)
fin.close()
fout.close()

# Copia solo le righe contenenti una data parola
def filtra(file_in, file_out, parola):
    fin = open(file_in, "r", encoding="UTF-8")
    fout = open(file_out, "w", encoding="UTF-8")
    for riga in fin:
        if parola in riga:
            print(riga, file=fout)
    fin.close()
    fout.close()
```

### 2. Differenza Critica tra `split()` e `split(sep)`

> [!CAUTION] Due Algoritmi Diversi in `str.split()`
> - **`s.split()` (senza argomenti):** estrae le *parole* ignorando sequenze contigue di whitespace (`' '`, `'\t'`, `'\n'`) e scartando spazi iniziali/finali. **Non produce mai stringhe vuote**: `"".split()` restituisce `[]`.
> - **`s.split(',')` (con separatore esplicito):** spezza la stringa in corrispondenza di ogni singola occorrenza del separatore. Separatori contigui generano stringhe vuote e `"".split(',')` restituisce `[""]` (lista di lunghezza 1 contenente la stringa vuota)!

| Espressione | Risultato | Motivazione |
| :--- | :--- | :--- |
| `'1  2'.split()` | `['1', '2']` | Spazi contigui collassati in un solo separatore |
| `'1,,2'.split(',')` | `['1', '', '2']` | Due virgole adiacenti generano `''` in mezzo |
| `",".split(',')` | `['', '']` | Una virgola divide in due sottostringhe vuote |
| `" ".split()` | `[]` | Nessuna parola presente |
| `"".split(',')` | `['']` | Nessuna virgola trovata: restituisce `[s]` |
| `"".split()` | `[]` | Nessuna parola presente |
| `"ciao mamma".split(',')` | `['ciao mamma']` | Nessuna virgola presente nella stringa |

### 3. Esercizi Guidati di Analisi Lessicale su *I Malavoglia*

#### Conteggio di un Carattere e Ritorno Multiplo (Tuple)
Sfruttando la restituzione multipla di [[Lezione 11 - Tuple Argomenti Variabili e Insiemi]], `contaCarattereMinMaiu` ritorna la coppia `(conteggio_minuscolo, conteggio_maiuscolo)`:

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

#### Estrazione di Parole Distinte e Pulizia dalla Punteggiatura
Prima di applicare `.split()`, è necessario rimuovere la punteggiatura sostituendo con spazi i caratteri non ammessi (tramite whitelist `utili` oppure blacklist di simboli):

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

> [!WARNING] Attenzione a `l.count(elem)` vs `s.count(elem)` vs `parole.count(elem)`
> Nel calcolo delle occorrenze di ogni parola distinta `elem`:
> - `l.count(elem)` (sulla lista completa delle parole ottenuta da `s.split()`) è il conteggio **corretto** delle parole esatte.
> - `s.count(elem)` (sulla stringa intera) sovrastima il risultato perché conta anche le ricorrenze in cui `elem` è **sottostringa** di un'altra parola (es. `'la'` dentro `'palla'`).
> - `parole.count(elem)` (sulla lista deduplicata) restituisce sempre `1`.

---

## File Strutturati in Formato CSV (*Comma Separated Values*)

Un file <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>CSV</b></font></mark> memorizza dati tabellari in formato testo puro: una eventuale riga di intestazione con i nomi delle colonne, seguita dalle righe di dati con campi separati da un delimitatore (tipicamente `,`) e terminate da `\n`.

Il pattern canonico di parsing di una riga CSV è:
```python
campi = riga.strip().split(",")
```
Poiché `split(",")` restituisce **sempre stringhe**, i campi numerici devono essere convertiti esplicitamente tramite `int(...)` o `float(...)` prima di confronti o somme aritmetiche.

### Esempio 1: Analisi Partite a 2 Giocatori (`Partite.csv`)
```python
def creaListaDati(nomeFile):
    f = open(nomeFile, encoding="UTF-8")
    sv = []
    for elem in f:
        elem = elem.strip().split(",")
        sv.append(elem)
    f.close()
    return sv

l = creaListaDati("Partite.csv")
g1 = 0
g2 = 0
for i in range(1, len(l)):
    if int(l[i][0]) > int(l[i][1]):
        g1 += 1
    if int(l[i][1]) > int(l[i][0]):
        g2 += 1
```

### Esempio 2: Statistiche Parametriche su `Partite3.csv`
Per ogni partita (riga ben formata con `len(dati) == giocatori`), si convertono i punteggi in interi e si classificano i risultati:
- **Pareggiata:** `min(dati) == max(dati)` (tutti i giocatori hanno lo stesso punteggio).
- **Persa:** `dati[giocatore] == min(dati)` (in partita non pareggiata).
- **Vinta:** `dati[giocatore] == max(dati)` (in partita non pareggiata).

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

### Esempio 3: Somma delle Paghe per Dipendente (`Paghe.csv`)
Individua l'indice di colonna del dipendente tramite `nomi.index(nome)` sulla riga di intestazione e somma i valori della colonna corrispondente in tutte le righe valide (`len(stipendio) == numero`):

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

### Esempio 4: Persona Sempre Più Alta (`altezze.csv`)
Prima di chiamare `split(",")` sulla prima riga, è fondamentale verificare `len(nomi) == 0` sulla stringa ripulita con `.strip()`, perché su un file vuoto `"".split(",")` produrrebbe `[""]` di lunghezza 1 mascherando il file vuoto.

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

---

## Risoluzione Dettagliata dei 4 Esercizi Finali

### Esercizio 1: Stringa Più Frequente nel File (`stringaMaxFreq`)
**Testo:** Scrivere una funzione che riceve il nome di un file di testo e una lista di stringhe `l` e restituisce la stringa di `l` che compare più volte nel file (senza distinguere tra maiuscole e minuscole). A parità di occorrenze, restituire la prima in ordine alfabetico.

```python
from tester import tester_fun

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

tester_fun(stringaMaxFreq, ['I_Malavoglia_50.txt', ['casa', 'roba', 'Trezza']], 'casa')
tester_fun(stringaMaxFreq, ['I_Malavoglia_50.txt', ['ciao', 'saluti', 'io']], 'io')
tester_fun(stringaMaxFreq, ['I_Malavoglia.txt', ['mario', 'maria', 'marco']], 'maria')
tester_fun(stringaMaxFreq, ['I_Malavoglia.txt', ['a', 'b', 'c']], 'a')
tester_fun(stringaMaxFreq, ['I_Malavoglia.txt', ['abitazione', 'costa']], 'costa')
```

---

### Esercizio 2: Copia Righe con Almeno 2 Stringhe Corrispondenti (`copiaRigheFiltro`)
**Testo:** Scrivere una funzione che riceve `file_in`, `file_out` e una lista di stringhe `l`, e copia in `file_out` tutte le righe di `file_in` che contengono almeno 2 delle stringhe presenti in `l` (distinguendo maiuscole e minuscole).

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

---

### Esercizio 3: Numeri di Riga con Almeno `n` Occorrenze di `c` (`creaListaRighe`)
**Testo:** Scrivere una funzione che prende il nome di un file, un carattere `c` e un intero `n`, e restituisce la lista dei numeri di riga (numerazione a partire da 1) in cui `c` compare almeno `n` volte.

```python
from tester import tester_fun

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

tester_fun(creaListaRighe, ["I_Malavoglia_50.txt", 'a', 25], [95, 97, 99, 101, 114, 116, 120, 122, 124, 128, 130, 132, 134, 136, 140, 142])
tester_fun(creaListaRighe, ["I_Malavoglia_50.txt", 'v', 12], [97, 99, 101, 114, 120, 128, 130, 134, 140])
tester_fun(creaListaRighe, ["I_Malavoglia_50.txt", 'z', 8], [97, 101, 114, 128])
tester_fun(creaListaRighe, ["I_Malavoglia.txt", 's', 60], [97, 99, 129, 269, 559, 1079, 1343, 1583, 1749, 2273, 2277, 2367, 2421, 2537, 2541, 2595, 2631, 2687, 2989, 3009, 3053, 3069, 3109, 3127])
tester_fun(creaListaRighe, ["I_Malavoglia.txt", 't', 65], [97, 99, 129, 269, 559, 1133, 1493, 1583, 1749, 2247, 2269, 2273, 2277, 2367, 2369, 2421, 2537, 2595, 2629, 2631, 2687, 2987, 2989, 3069])
```

---

### Esercizio 4: Parole Distinte che Iniziano e Finiscono per `c` (`creaListaParole`)
**Testo:** Scrivere una funzione che prende il nome di un file (composto solo da caratteri alfabetici, spazi bianchi e `\n`) e un carattere `c`, e restituisce la lista ordinata alfabeticamente delle parole distinte (ottenute tramite `split()`) che iniziano e finiscono con `c`.

```python
from tester import tester_fun

def creaListaParole(nomeFile, c):
    fin = open(nomeFile, "r", encoding="UTF-8")
    testo = fin.read()
    fin.close()
    ris = set()
    for parola in testo.split():
        if parola[0] == c and parola[-1] == c:
            ris.add(parola)
    return sorted(ris)

tester_fun(creaListaParole, ["testo.txt", 'a'], ['a', 'abbia', 'acqua', 'alla', 'allora', 'altra', 'amara', 'ammarrata', 'ancora', 'andava', 'anzianita', 'avea', 'aveva'])
tester_fun(creaListaParole, ["testo.txt", 'e'], ['e', 'ebbe', 'essere'])
tester_fun(creaListaParole, ["testo.txt", 'i'], ['i'])
tester_fun(creaListaParole, ["testo.txt", 'o'], ['o', 'opposto', 'orto'])
tester_fun(creaListaParole, ["testo.txt", 'u'], [])
```
