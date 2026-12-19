---
status: permanent
type: lecture
area: education
related: ["[[Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re]]", "[[Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione]]", "[[Comandi]]", "[[University]]"]
aliases: ["Lezione 14.3", "Caratteri Speciali Regex", "Metacaratteri Espressioni Regolari", "Quantificatori Greedy e Non-Greedy"]
source: "Lezione 14.3 - CaratteriSpeciali.ipynb"
title: "Lezione 14.3 - Caratteri Speciali Quantificatori e Sequenze di Escape"
date: '2026-12-19'
updated: '2026-12-19T22:50'
tags: [education/university, education/programming, education/python, education/lecture]
summary: "Prontuario sistematico dei caratteri speciali nelle espressioni regolari Python: ancore, quantificatori greedy e non-greedy, classi di caratteri, backslash e stringhe raw, alternativa | e gruppi (...)."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 14.3 - Caratteri Speciali Quantificatori e Sequenze di Escape]]

# Lezione 14.3 - Caratteri Speciali Quantificatori e Sequenze di Escape

## Sintesi Esecutiva
Questa terza scheda della quattordicesima lezione (Sapienza Università di Roma, DIAG — a cura dei proff. D. Lembo, A. Poggi, G. Santucci e M. Schaerf) funge da riferimento sistematico ai <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>caratteri speciali (metacaratteri)</b></font></mark> delle espressioni regolari in Python, a supporto di [[Lezione 14.1 - Espressioni Regolari Pattern Matching e Modulo re]] e [[Lezione 14.2 - Espressioni Regolari Versione Essenziale ed Esercitazione]]. Vengono precisati il comportamento delle ancore con i flag `DOTALL` e `MULTILINE`, la semantica completa dei <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>quantificatori ingordi (greedy) e minimali (non-greedy)</b></font></mark> inclusi `{m}`, `{m,n}` e `{m,n}?`, la gestione del <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>doppio livello di escape del backslash `\`</b></font></mark> (e il conseguente vantaggio delle stringhe raw `r'...'`), le regole interne alle classi `[...]`, il comportamento non-ingordo dell'alternativa `|` e la definizione dei gruppi `(...)`.

---

## Ancore e Carattere Jolly

| Simbolo | Comportamento Predefinito | Con Flag Specifico |
| :--- | :--- | :--- |
| `.` *(dot)* | Qualunque carattere **eccetto** `\n` | Con `re.DOTALL`: qualunque carattere, **`\n` compreso** |
| `^` *(caret)* | Inizio della stringa | Con `re.MULTILINE`: inizio della stringa **e** subito dopo ogni `\n` (inizio di ogni riga) |
| `$` | Fine della stringa o immediatamente prima del `\n` finale | Con `re.MULTILINE`: prima di ogni `\n` (fine di ogni riga). Es. `foo.$` su `'foo1\nfoo2\n'` trova solo `'foo2'` normalmente, ma trova anche `'foo1'` con `MULTILINE` |

---

## Quantificatori: Ingordi (Greedy) vs Minimali (Non-Greedy)

| Quantificatore | Semantica | Comportamento ed Esempi |
| :--- | :--- | :--- |
| `*` | `0` o più ripetizioni (greedy) | `ab*` → `'a'`, `'ab'`, `'abbb...'` |
| `+` | `1` o più ripetizioni (greedy) | `ab+` → `'ab'`, `'abb...'` (non `'a'`) |
| `?` | `0` o `1` ripetizione (greedy) | `ab?` → `'a'` oppure `'ab'` |
| `*?`, `+?`, `??` | Versioni **non-ingorde (minimali)** | Su `<H1>title</H1>`: `<.*>` cattura l'intera stringa (*longest match*), mentre `<.*?>` trova due match separati: `<H1>` e `</H1>` |
| `{m}` | Esattamente `m` ripetizioni | `a{6}` collima con 6 `'a'`, non con 5 |
| `{m,n}` | Da `m` a `n` ripetizioni (greedy) | `a{3,5}` cerca il maggior numero possibile tra 3 e 5. Omettendo `m` il limite inferiore è `0`; omettendo `n` il limite superiore è infinito (es. `a{4,}b`). La virgola è obbligatoria |
| `{m,n}?` | Da `m` a `n` ripetizioni (minimale) | Su `'aaaaaa'` (6 caratteri): `a{3,5}` cattura 5 `'a'`, mentre `a{3,5}?` ne cattura 3 (producendo due match distinti) |

---

## Il Backslash `\` e il Doppio Escape

Il carattere `\` svolge un doppio ruolo nelle espressioni regolari:
1. **Escape di metacaratteri:** toglie il significato speciale a caratteri come `*`, `?`, `.`, `(`, `|` per cercarli letteralmente.
2. **Sequenze speciali e backreference:** introduce classi predefinite (`\d`, `\w`, `\s`) o riferimenti a gruppi (`\1`, `\2`).

Poiché anche le normali stringhe Python usano `\` come carattere di escape, cercare un backslash letterale (es. `\section`) richiede **quattro** backslash in una stringa normale (`'\\\\section'`), ma solo **due** in una <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>stringa raw</b></font></mark> (`r'\\section'`).

```python
import re

# Non collima: \s viene interpretato dalla regex come carattere di spaziatura
m = re.search(r'\section', '\section')   # None

# Collima (stringa normale: doppio livello di escape)
m = re.search('\\\\section', '\section')

# Collima (stringa raw: forma raccomandata)
m = re.search(r'\\section', '\section')
```

---

## Classi di Caratteri `[...]`, Alternativa `|` e Gruppi `(...)`

### Classi di Caratteri `[...]`
Indicano un insieme di caratteri da cui effettuare **una sola corrispondenza**:
- **Intervalli:** `[a-z]`, `[a-zA-Z0-9]`. Sono ammesse anche classi predefinite come `\w` o `\S`.
- **Disattivazione dei metacaratteri:** dentro `[...]` i caratteri speciali perdono il loro significato speciale (es. `[akm$]` collima con `'a'`, `'k'`, `'m'` o `'$'`).
- **Includere `]` o `-` letteralmente:** precederli con `\` oppure posizionare `]` come primo carattere (es. `[]]`) e `-` come primo o ultimo carattere dell'insieme.
- **Negazione:** `^` come **primo** carattere dopo `[` nega l'insieme (`[^5]` = ogni carattere diverso da `'5'`; `[^^]` = ogni carattere diverso da `'^'`). In qualunque altra posizione `^` è un carattere letterale.

### Alternativa `|`
`A|B` crea un'espressione regolare che collima con `A` oppure con `B` (estendibile a più rami, anche dentro gruppi).

> [!IMPORTANT] L'Operatore `|` Non è Mai Ingordo
> I rami vengono valutati **da sinistra a destra**: appena `A` collima completamente, `B` **non viene neppure testata**, anche se produrrebbe una corrispondenza più lunga. Per cercare il carattere letterale `|` si usa `\|` oppure `[|]`.

### Gruppi `(...)`
Racchiudono un'espressione regolare arbitraria definendo inizio e fine di un **gruppo di cattura**: il contenuto può essere estratto dall'oggetto `Match` dopo la ricerca e richiamato all'interno del pattern con `\numero`. Per cercare le parentesi letterali si usano `\(` e `\)` oppure `[(]` e `[)]`.
