---
status: permanent
type: lecture
area: education
related: ["[[Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re]]", "[[Lezione 14.3 - Caratteri Speciali Quantificatori e Sequenze di Escape]]", "[[Lezione 3 - Stringhe Metodi e Slicing]]", "[[Comandi]]", "[[University]]"]
aliases: ["Lezione 14.2", "Espressioni Regolari Light", "Regex Essenziale", "re.fullmatch e re.split"]
source: "Lezione 14.2 - EspressioniRegolariLight.ipynb"
title: "Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione"
date: '2026-12-19'
updated: '2026-12-19T22:50'
tags: [education/university, education/programming, education/python, education/lecture]
summary: "Guida essenziale e pratica alle espressioni regolari in Python: ricerca e validazione (re.search, re.fullmatch), estrazione e trasformazione (gruppi, re.findall, re.sub, re.split), confronto regex vs cicli e 9 esercizi."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione]]

# Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione

## Sintesi Esecutiva
Questa seconda unità della quattordicesima lezione (Sapienza Università di Roma, DIAG — a cura dei proff. D. Lembo, A. Poggi, G. Santucci e M. Schaerf) condensa il sottoinsieme essenziale del modulo `re` sufficiente per la grande maggioranza delle attività di elaborazione testuale. Rispetto a [[Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re]], introduce esplicitamente <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>`re.fullmatch`</b></font></mark> per la validazione integrale di stringhe (come matricole e codici fiscali) e <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>`re.split`</b></font></mark> per la suddivisione su separatori variabili. Il percorso è articolato in tre parti: **cercare e validare**, **estrarre e trasformare** (gruppi, alternativa `|`, confine `\b`, backreference `\1`, trappola dei quantificatori <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>ingordi</b></font></mark>, `re.findall`, `re.sub`) ed **esercitazione pratica**, con un confronto critico tra <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>espressioni regolari e cicli tradizionali</b></font></mark> e 9 esercizi guidati.

---

## Parte 1: Cercare e Validare

### Ricerca con `re.search` e Stringhe Raw
`re.search(pattern, testo)` individua la **prima** sottostringa che collima con `pattern` e restituisce un oggetto `Match` (altrimenti `None`, utilizzabile direttamente in un `if`). I metodi principali di `Match` sono `m.group()`, `m.start()` e `m.end()` (estremo superiore escluso come nello slicing di [[Lezione 3 - Stringhe Metodi e Slicing]]).

**Regola pratica:** scrivere sempre i pattern come **stringhe raw** `r'...'`, così ogni backslash `\` rappresenta se stesso senza essere interpretato da Python come sequenza di escape (`r'\n'` ha lunghezza 2, mentre `'\n'` ha lunghezza 1).

### Classi di Caratteri e Quantificatori Essenziali
Ogni classe collima con **un singolo carattere**:

| Notazione | Collima con | Esempio |
| :--- | :--- | :--- |
| `.` | Un carattere Unicode qualsiasi (tranne `\n`) | `c.sa` → `'casa'`, `'cosa'`, `'c😊sa'` |
| `[abc]` / `[a-z]` | Un carattere elencato o nell'intervallo | `[A-Z][a-z]` → `'Ma'`, `'Ro'` |
| `[^abc]` | Un carattere **non** elencato | `[^0-9]` → tutto tranne le cifre |
| `\d`, `\w`, `\s` | Cifra `[0-9]`, carattere di parola (lettera/cifra/`_`), spazio/tab/newline | `\d+`, `\w+` |
| `\D`, `\W`, `\S` | Complemento di `\d`, `\w`, `\s` | `[^0-9]`, ecc. |
| `\.`, `\*`, `\(` | Il carattere speciale preso letteralmente | `r'3\.14'` non collima con `'3514'` |

I quantificatori applicati al carattere/classe/gruppo precedente sono `*` (0 o più), `+` (1 o più), `?` (0 o 1), `{n}` (esattamente `n`), `{n,m}` (da `n` a `m`), `{n,}` (almeno `n`).

### Ancore e Validazione Integrale con `re.fullmatch`
Le ancore `^` (inizio stringa) e `$` (fine stringa) non consumano caratteri ma vincolano la posizione. Per verificare che **l'intera stringa** rispetti un formato, si preferisce <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>`re.fullmatch(pattern, s)`</b></font></mark>, equivalente a `re.search(r'^...$', s)` ma più leggibile e meno soggetto a errori.

```python
import re

def matricola_valida(m):
    return re.fullmatch(r'\d{7}', m) is not None

# Validazione di un codice fiscale
re.fullmatch(r"[A-Z]{6}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]", "SNNLRA68B08H501T")
```

> [!WARNING] Non Confondere `^` e `[^...]`
> Fuori dalle parentesi quadre `^` indica l'**inizio della stringa**; subito dopo `[` (come in `[^0-9]`) indica la **negazione della classe di caratteri**.

---

## Parte 2: Estrarre e Trasformare

### Gruppi, Alternativa `|`, Confine `\b` e Backreference
- **Raggruppare ed estrarre `(...)`:** consente di applicare quantificatori a sequenze (`(ab)+`) e di estrarre sotto-componenti tramite `m.group(1)`, `m.group(2)`, ... (`m.group()` è l'intero match).
- **Alternativa `|`:** `gatt(o|i)|can(e|i)` collima con `'gatto'`, `'gatti'`, `'cane'`, `'cani'`.
- **Confine di parola `\b`:** evita falsi positivi parziali; ad esempio `r'\b\d{7}\b'` trova solo numeri di esattamente 7 cifre ignorando prefissi di numeri più lunghi come `'123456789'`.
- **Riferimenti a gruppi `\1`:** `r'\b(\w)\w*\1\b'` trova parole che iniziano e finiscono con la stessa lettera (es. `'sasso'`, `'osso'`).

### `re.findall` e Attenzione ai Gruppi
`re.findall(pattern, testo)` restituisce tutte le corrispondenze non sovrapposte come lista.
- **Senza gruppi:** lista di stringhe.
- **Con 1 gruppo:** lista delle sole stringhe catturate dal gruppo.
- **Con 2+ gruppi:** lista di tuple di stringhe.

L'opzione `re.IGNORECASE` può essere passata come argomento aggiuntivo a `search`, `fullmatch`, `findall`, `sub` e `split`.

### Quantificatori Ingordi (Greedy)
`*`, `+` e `{n,m}` catturano il massimo numero di caratteri possibile. Su `html = '<b>grassetto</b> e <i>corsivo</i>'`:
- `re.findall(r'<.+>', html)` restituisce un'unica stringa (`['<b>grassetto</b> e <i>corsivo</i>']`).
- **Soluzione 1 (più leggibile):** restringere la classe di caratteri con negazione → `re.findall(r'<[^>]+>', html)`.
- **Soluzione 2 (non-greedy):** usare `+ ?` → `re.findall(r'<.+?>', html)`.

### Trasformazioni con `re.sub` e `re.split`
- **`re.sub(pattern, rimpiazzo, testo)`:** restituisce una nuova stringa sostituendo ogni occorrenza. Nel rimpiazzo (scritto in formato raw `r'...'`) si possono riordinare i gruppi tramite `\1`, `\2`, `\3`.
- **`re.split(pattern, testo)`:** estende `str.split()` accettando separatori variabili e spazi facoltativi.

```python
import re

# Normalizzare spazi multipli
re.sub(r'\s+', ' ', 'troppi     spazi   in    questa  frase')

# Convertire data gg/mm/aaaa -> aaaa-mm-gg
re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\3-\2-\1', 'esame il 24/11/2026')

# Dividere su virgola o punto e virgola eliminando spazi circostanti
re.split(r'\s*[,;]\s*', 'mele, pere;banane ,  kiwi')
# -> ['mele', 'pere', 'banane', 'kiwi']
```

---

## Parte 3: Espressione Regolare o Ciclo?

Le espressioni regolari non vanno usate ovunque:
- Per ricerche di sottostringhe fisse o separatori costanti, i metodi standard (`'Mario' in elenco`, `elenco.split(' - ')`) sono più chiari e diretti.
- Quando la forma è variabile, la regex è più concisa, ma bisogna prestare attenzione ai casi limite. Nel conteggio delle parole maiuscole in `I_Malavoglia_50.txt`:
  - `for parola in testo.split(): if parola[0].isupper()` manca le parole precedute da punteggiatura/virgolette (es. `"Padron`), ma riconosce lettere accentate come `È`.
  - `re.findall(r'\b[A-Z]\w*\b', testo)` gestisce bene punteggiatura e trattini grazie a `\b`, ma `[A-Z]` comprende solo le maiuscole ASCII e non `È`, `À`, `Ò`.

---

## Esercizi Finali (con Soluzioni)

### Esercizio 1: Validare una Data (`valida_data`)
```python
import re

def valida_data(s):
    return re.fullmatch(r'\d{2}/\d{2}/\d{4}', s) is not None
```

### Esercizio 2: Estrarre i Numeri Interi (`estrai_numeri`)
```python
import re

def estrai_numeri(s):
    return [int(x) for x in re.findall(r'\d+', s)]
```

### Esercizio 3: Parole con Iniziale Maiuscola (`parole_maiuscole`)
```python
import re

def parole_maiuscole(s):
    return re.findall(r'\b[A-Z]\w*\b', s)
```

### Esercizio 4: Anonimizzare le Matricole (`anonimizza`)
```python
import re

def anonimizza(s):
    return re.sub(r'\b\d{7}\b', '*******', s)
```

### Esercizio 5: Codice Fiscale Ben Formato (`cf_valido`)
```python
import re

def cf_valido(s):
    return re.fullmatch(r'[A-Z]{6}\d{2}[A-Z]\d{2}[A-Z]\d{3}[A-Z]', s) is not None
```

### Esercizio 6: Dividere con Separatori Diversi (`separa`)
```python
import re

def separa(s):
    return re.split(r'\s*[,;]\s*', s.strip())
```

### Esercizio 7: Date in Formato Americano (`date_americane`)
```python
import re

def date_americane(s):
    return re.sub(r'(\d{2})/(\d{2})/(\d{4})', r'\2/\1/\3', s)
```

### Esercizio 8: Parole Lunghe in un File (`parole_lunghe`)
```python
import re

def parole_lunghe(file, n):
    with open(file, encoding='UTF-8') as f:
        testo = f.read()
    parole = re.findall(r'\b\w{' + str(n) + r',}\b', testo)
    return sorted({p.lower() for p in parole})
```

### Esercizio 9: Lettura Mentale di `re.fullmatch`

| Espressione | Stringhe che Collimano (`True`) | Stringhe che Non Collimano (`False`) |
| :--- | :--- | :--- |
| `r'a.c'` | `'abc'`, `'a.c'` | `'ac'`, `'abbc'` |
| `r'a\.c'` | `'a.c'` | `'abc'` |
| `r'[0-9]+[a-z]?'` | `'42'`, `'42b'` | `'b42'`, `'42bc'` |
| `r'(ab)+'` | `'ab'`, `'abab'` | `'aba'`, `''` |
| `r'gatt[oi]\|can[ei]'` | `'gatto'`, `'cani'`, `'cane'` | `'gatta'` |
