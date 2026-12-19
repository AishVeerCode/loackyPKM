---
status: permanent
type: lecture
area: education
related: ["[[Lezione 3 - Stringhe Metodi e Slicing]]", "[[Lezione 12 - File di Testo Lettura Scrittura e Formato CSV]]", "[[Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione]]", "[[Lezione 14.3 - Caratteri Speciali Quantificatori e Sequenze di Escape]]", "[[Comandi]]", "[[University]]"]
aliases: ["Lezione 14.1", "Espressioni Regolari", "Regex Python", "Modulo re"]
source: "Lezione 14.1 - EspressioniRegolari.ipynb"
title: "Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re"
date: '2026-12-19'
updated: '2026-12-19T22:50'
tags: [education/university, education/programming, education/python, education/lecture]
summary: "Trattazione completa delle espressioni regolari in Python: fondamenti teorici, stringhe raw, modulo re (match, search, findall, finditer, sub), flag, gruppi, backreference, quantificatori greedy/non-greedy ed esercizi avanzati."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re]]

# Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re

## Sintesi Esecutiva
Questa prima parte della quattordicesima lezione (Sapienza Università di Roma, DIAG — a cura dei proff. D. Lembo, A. Poggi, G. Santucci e M. Schaerf) introduce in modo completo le <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>espressioni regolari (regex)</b></font></mark> in Python tramite il <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>modulo `re`</b></font></mark>. Partendo dal modello matematico su alfabeti $A$ e linguaggi $A^*$, la lezione chiarisce le differenze tra la teoria formale e la ricerca pratica di sottostringhe nei testi (gestione di occorrenze multiple, sovrapposizioni e quantificatori <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>ingordi / greedy</b></font></mark> vs minimali). Vengono approfonditi le <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>stringhe raw (`r'...'`)</b></font></mark>, i metodi fondamentali (`re.match`, `re.search`, `re.findall`, `re.finditer`, `re.sub`), gli oggetti `Match` (`group`, `start`, `end`, `span`), i flag (`re.IGNORECASE`, `re.MULTILINE`, `re.DOTALL`), i gruppi con cattura e i riferimenti all'indietro (<mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>backreference `\1`, `\2`</b></font></mark>). Completano la trattazione undici esercizi svolti su file reali (come *I Malavoglia*, date, codici fiscali e conversione Python 2 → 3) e quattro esercizi finali verificati con `tester_fun`. Per la versione compatta vedi [[Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione]]; per il riferimento ai metacaratteri vedi [[Lezione 14.3 - Caratteri Speciali Quantificatori e Sequenze di Escape]].

---

## Fondamenti Teorici e Uso Pratico in Python

### Modello Matematico delle Espressioni Regolari
Nella teoria formale dei linguaggi, una stringa è definita su un insieme ordinato di simboli $A$ detto **alfabeto**:
- $A^n$ indica l'insieme di tutte le stringhe di lunghezza esattamente $n$ costruite con simboli di $A$.
- $A^*$ indica l'insieme di tutte le stringhe di lunghezza arbitraria (compresa la stringa vuota) su $A$.

Un'espressione regolare specifica un sottoinsieme di $A^*$ formato da tutte e sole le stringhe che rispettano determinati vincoli sintattici. Si dice che una stringa **soddisfa** o **collima** con l'espressione regolare (chiamata *pattern* in Python). Ad esempio, il pattern `a.*o` descrive tutte le stringhe che iniziano con `'a'` e terminano con `'o'` (`'ao'`, `'atto'`, `'allo'`, ...).

### Differenze tra Teoria e Ricerca in Python
In Python le espressioni regolari servono soprattutto per **cercare sottostringhe** all'interno di un testo più ampio. Ciò introduce tre scelte operative risolte dai metodi di `re` e dai caratteri speciali:

1. **Più corrispondenze distinte:** in `'paapera casa baaviera'`, `re.search('.aa.', s)` restituisce la **prima** occorrenza (`'paap'`), non `'baav'`.
2. **Corrispondenze sovrapposte (comportamento greedy):** in `'allo aot'`, `re.search('a.*o', 'allo aot')` restituisce la corrispondenza **più lunga** (`'allo ao'`) anziché `'allo'`.
3. **Posizionamento nella stringa:** per default `re.search('ot', 'ot aot')` si ferma alla prima posizione da sinistra (`'ot'` iniziale); per vincolare inizio o fine si usano ancore (`^`, `$`) o `re.match`.

```python
import re
s = 'piedistallo'
m = re.search('a.*o', s)   # <re.Match object; span=(7, 11), match='allo'>
if m:
    print(s[m.span()[0]:m.span()[1]])
```

---

## Stringhe Raw (`r'...'`)

Nelle normali stringhe Python il carattere `\` introduce sequenze di escape (`\n`, `\t`, `\b`). Nelle regex il backslash è onnipresente (`\d`, `\w`, `\b`, `\1`). Prefissando una stringa con `r` si crea una <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>stringa raw</b></font></mark>, in cui ogni carattere rappresenta letteralmente se stesso senza interpretare sequenze di escape.

```python
s = r'\nprova\n'   # lunghezza 9: '\', 'n', 'p', 'r', 'o', 'v', 'a', '\', 'n'
s1 = '\nprova\n'   # lunghezza 7: newline + 'prova' + newline
```

> [!WARNING] Limite Sintattico delle Stringhe Raw
> Una stringa raw deve comunque essere sintatticamente valida in Python: **non può terminare con un numero dispari di backslash** (es. `r"\"` è un errore di sintassi perché `\"` viene letto dal parser come chiusura di virgolette escapata).

---

## Costruzione Progressiva dei Pattern: Classi, Negazione, Gruppi e Ripetizioni

### Classi di Caratteri e Negazione
- `[insieme]`: collima con **un solo carattere** appartenente all'insieme (es. `[a-zA-Z0-9 ]`).
- `[^insieme]`: collima con **un solo carattere NON appartenente** all'insieme (es. `[^-]` indica qualunque carattere diverso dal trattino).
- Indicatori di occorrenza (quantificatori): `?` (0 o 1), `*` (0 o più), `+` (1 o più).

```python
import re
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342'

m1 = re.search('Mario[a-zA-Z0-9 ]*', elenco)  # definizione positiva
m2 = re.search('Mario[^-]*', elenco)          # definizione per negazione
```

### Gruppi con Parentesi Tonde `(...)`
Racchiudendo parti di un pattern tra parentesi tonde si definiscono <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>gruppi di cattura</b></font></mark>, numerati da `1` in poi da sinistra a destra. Il gruppo `0` (`m.group()` oppure `m.group(0)`) rappresenta l'intera sottostringa collimata.

```python
pattern = '(Mario) ([A-Z][a-z]*) ([0-9]*)'
m = re.search(pattern, elenco)
if m:
    print("nome:", m.group(1), "cognome:", m.group(2), "telefono:", m.group(3))
    print("tutto:", m.group(0))
```

### Comportamento Ingordo (Greedy) vs Minimale (Non-Greedy)
Per default `*`, `+` e `?` sono **ingordi** (*greedy*): consumano il massimo numero possibile di caratteri. Aggiungendo `?` subito dopo (`*?`, `+?`, `??`) il quantificatore diventa **minimale** (*non-greedy*).

```python
s1 = 'appallottolato'
re.search('a[a-z]*l', s1).group()    # 'appallottol' (più lunga)
re.search('a[a-z]*?l', s1).group()   # 'appal' (più corta)
```

---

## Metodi Fondamentali del Modulo `re`, Oggetti `Match` e Flag

### Funzioni di Ricerca e Sostituzione

| Funzione | Comportamento | Valore Restituito |
| :--- | :--- | :--- |
| `re.match(pattern, string, flags=0)` | Cerca corrispondenza **solo all'inizio** della stringa (prende la più lunga) | Oggetto `Match` oppure `None` |
| `re.search(pattern, string, flags=0)` | Cerca la **prima** posizione (più a sinistra) in cui il pattern collima (prende la più lunga da quella posizione) | Oggetto `Match` oppure `None` |
| `re.findall(pattern, string, flags=0)` | Trova tutte le corrispondenze **non sovrapposte** da sinistra a destra | Lista di stringhe; se ci sono gruppi `(...)`, lista di stringhe (1 gruppo) o di **tuple** (più gruppi) |
| `re.finditer(pattern, string, flags=0)` | Come `findall`, ma restituisce un iteratore pigro di oggetti `Match` | Iteratore di oggetti `Match` |
| `re.sub(pattern, repl, string, count=0, flags=0)` | Sostituisce tutte le occorrenze non sovrapposte (o al massimo `count`) con `repl` (supporta `\1`, `\2`...) | Nuova stringa modificata |

### Metodi dell'Oggetto `Match`

| Metodo | Scopo |
| :--- | :--- |
| `m.group()` / `m.group(0)` | Intera sottostringa che collima con il pattern |
| `m.group(i)` | Sottostringa catturata dal gruppo `i`-esimo ($i \ge 1$) |
| `m.start()` | Indice iniziale della corrispondenza |
| `m.end()` | Indice immediatamente successivo alla fine della corrispondenza (escluso, come negli slice) |
| `m.span()` | Tupla `(m.start(), m.end())` |

### Flag Principali (`flags`)
I flag possono essere combinati con l'operatore bitwise OR `|` (es. `re.IGNORECASE | re.MULTILINE`):

- **`re.IGNORECASE`:** ignora la distinzione tra maiuscole e minuscole.
- **`re.MULTILINE`:** fa sì che `^` collimi con l'inizio di **ogni riga** e `$` con la fine di **ogni riga** (non solo inizio/fine dell'intera stringa).
- **`re.DOTALL`:** permette al punto `.` di collimare con qualsiasi carattere, **incluso `\n`**.

---

## Sequenze Speciali, Confini di Parola e Backreference

| Sequenza | Equivalenza / Significato |
| :--- | :--- |
| `\d` / `\D` | Cifra decimale `[0-9]` / non-cifra `[^0-9]` |
| `\s` / `\S` | Spaziatura `[ \t\n\r\f\v]` / non-spaziatura |
| `\w` / `\W` | Carattere alfanumerico più underscore `[a-zA-Z0-9_]` / complemento |
| `.` | Qualunque carattere tranne `\n` (tutti con `re.DOTALL`) |
| `\b` | **Word boundary** (stringa vuota tra `\w` e `\W`, o tra `\w` e inizio/fine stringa). `\b\w+\b` individua esattamente le parole |
| `^` / `$` | Inizio / fine stringa (o riga con `re.MULTILINE`) |
| `\numero` | **Backreference:** collima esattamente con il testo già catturato dal gruppo `numero` (es. `r'(.+)_\1'` collima con `'the_the'`) |

> [!TIP] Attenzione ai Gruppi con `re.findall`
> Se un pattern contiene gruppi `(...)`, `re.findall` restituisce **solo il contenuto dei gruppi** e non l'intera corrispondenza. Per esempio, con `regex1 = r'^(\w).*?\1'`, `findall` restituisce solo il primo carattere; per ottenere l'intero testo occorre usare `re.finditer` (leggendo `m.group()`) oppure racchiudere opportunamente le parti in gruppi.

---

## Applicazioni Svolte in Lezione

### Ricerca di Ripetizioni con Backreference
Trovare nell'elenco due persone con lo stesso numero di telefono usando `\3` (terzo gruppo):

```python
elenco = 'Luca Rossi 2345234 - Mario Bianchi 82342342 - Marco Verdi 342342342 - Gemma Neri 82342342'
pattern = r'([A-Z][a-z]*) ([A-Z][a-z]*) ([0-9]*) .* ([A-Z][a-z]*) ([A-Z][a-z]*) \3 ?'
m = re.search(pattern, elenco)
```

### Sostituzioni con `re.sub`: Conversione `print` da Python 2 a Python 3
Per gestire correttamente anche l'ultima riga di un file priva di `\n` finale, si cattura il newline opzionale in un secondo gruppo `(\n?)`:

```python
pattern = 'print (.*)(\n?)'
repl = r'print(\1)\2'
nuova = re.sub(pattern, repl, riga)
```

### Pattern Avanzati su Testi e Formati Strutturati
- **Due parole consecutive con stessa iniziale:** `r'\b(\w)\w*\b\W*\b\1\w*\b'` con `re.IGNORECASE`.
- **Sequenza di $n$ parole consecutive che iniziano per `c`:** costruzione dinamica del pattern:
  `pattern = r'\b' + c + (r'\w*\b\W*\b' + c) * (n - 1) + r'\w*\b'`
- **Righe che iniziano e finiscono con lo stesso carattere (con punto opzionale):** `r'^(\w).*\1\.?$'`.
- **Due parole consecutive con almeno 2 lettere comuni nello stesso ordine:** `r'\b\w*(\w)\w*(\w)\w*\b\W*\b\w*\1\w*\2\w*\b'`.
- **Date flessibili (`g/m/aa` o `gg/mm/aaaa`):** `r'[0-9]?[0-9]/[0-9]?[0-9]/([0-9][0-9])?[0-9][0-9]'`.
- **Conversione data europea → americana (`mm/dd/yy`):** `re.sub(r'(\d?\d)/(\d?\d)/(\d\d)?(\d\d)', r'\2/\1/\4', s)`.
- **Estrazione e separazione Codici Fiscali uomini/donne (`trovaCF`):** pattern `r'[A-Z]{3} ?[A-Z]{3} ?[0-9]{2}([A-Z])([0-9]{2}) ?[A-Z][0-9]{3}[A-Z]'`, controllando il mese in `'ABCDEHLMPRST'` e il giorno (`1..31` uomini, `41..71` donne).
- **Conversione completa date e ore in formato inglese (`inglesizza`):** combina `re.finditer` con funzioni ausiliarie `month(s)`, `day(s)` (suffissi `st`, `nd`, `rd`, `th` con eccezioni `11`, `12`, `13`) e `oreAmericane(s)` (conversione 24h → 12h `am`/`pm` gestendo `00:xx` → `12:xxam` e `12:xx` → `12:xxpm`).

---

## Esercizi Finali (con Soluzioni)

### Esercizio 1: Parole con Almeno 3 Doppie (`trovaParole`)
**Testo:** Dato il nome di un file, restituire la lista (ordinata alfabeticamente, senza ripetizioni, case-insensitive) delle parole che contengono almeno 3 coppie di lettere uguali consecutive (es. `'arrabbattarsi'`).

```python
import re

def trovaParole(file):
    with open(file, encoding='UTF-8') as f:
        testo = f.read()
    pattern = r'\b\w*(?:([a-zA-Z])\1\w*){3}\b'
    ris = sorted({m.group().lower() for m in re.finditer(pattern, testo)})
    return ris
```

### Esercizio 2: Parole con Almeno `n` Doppie (`trovaParole2`)
**Testo:** Generalizzare l'esercizio precedente ricevendo `n` come parametro.

```python
import re

def trovaParole2(file, n):
    with open(file, encoding='UTF-8') as f:
        testo = f.read()
    pattern = r'\b\w*(?:([a-zA-Z])\1\w*){' + str(n) + r',}\b'
    ris = sorted({m.group().lower() for m in re.finditer(pattern, testo)})
    return ris
```

### Esercizio 3: Tre Parole Consecutive con Stessa Iniziale e Stessa Finale (`conta`)
**Testo:** Contare le sequenze non sovrapposte di 3 parole consecutive (di almeno 2 lettere ciascuna) che cominciano tutte con la stessa lettera e finiscono tutte con la stessa lettera.

```python
import re

def conta(file):
    with open(file, encoding='UTF-8') as f:
        testo = f.read()
    pattern = r'\b(\w)\w*(\w)\b\W+\b\1\w*\2\b\W+\b\1\w*\2\b'
    return len(re.findall(pattern, testo, re.IGNORECASE))
```

### Esercizio 4: Validazione Precisa dei Codici Fiscali (`trovaCF2`)
**Testo:** Estendere `trovaCF` verificando che il giorno di nascita sia coerente con la durata del mese (30 giorni per aprile `D`, giugno `H`, settembre `P`, novembre `S`; 28 o 29 per febbraio `B` assumendo anno bisestile se multiplo di 4) e restituire `(l_u, l_d)` ordinate alfabeticamente.

```python
import re

def trovaCF2(file):
    pattern = r'[A-Z]{3} ?[A-Z]{3} ?([0-9]{2})([A-Z])([0-9]{2}) ?[A-Z][0-9]{3}[A-Z]'
    with open(file, encoding='UTF-8') as f:
        s = f.read()
    giorni_mese = {
        'A': 31, 'B': 28, 'C': 31, 'D': 30, 'E': 31, 'H': 30,
        'L': 31, 'M': 31, 'P': 30, 'R': 31, 'S': 30, 'T': 31
    }
    l_u, l_d = [], []
    for m in re.finditer(pattern, s):
        cf = m.group(0)
        anno = int(m.group(1))
        mese = m.group(2)
        giorno = int(m.group(3))
        if mese not in giorni_mese:
            continue
        max_g = 29 if (mese == 'B' and anno % 4 == 0) else giorni_mese[mese]
        if 1 <= giorno <= max_g:
            l_u.append(cf)
        elif 41 <= giorno <= 40 + max_g:
            l_d.append(cf)
    l_u.sort()
    l_d.sort()
    return l_u, l_d
```
