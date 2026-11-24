---
status: permanent
type: lecture
area: education
related: ["[[Lezione 30 - Teoremi di Fermat Rolle e Lagrange e Accrescimenti Finiti]]", "[[Dimostrazioni]]", "[[Assiomi, proposizioni ecc...]]", "[[University]]"]
aliases: ["Lezione 31", "Fondamenti di Matematica Lezione 31", "Conseguenze del Teorema di Lagrange", "Lezione 31 - Conseguenze del Teorema di Lagrange Monotonia Estremi Locali e Criterio di Derivabilita"]
source: "Lezione 31.pdf"
title: "Lezione 31 - Conseguenze del Teorema di Lagrange: Monotonia, Estremi Locali e Criterio di Derivabilità"
date: '2026-11-20'
updated: '2026-11-24T09:45'
tags: [education/university, education/matematica, education/lecture]
summary: "Criteri di monotonia e caratterizzazione completa della stretta monotonia tramite l'insieme degli zeri della derivata, criterio del segno della derivata prima per gli estremi locali (anche in punti non derivabili), problema isoperimetrico del cilindro, criterio di derivabilità tramite limite della derivata (teorema di Darboux-Lagrange) e classificazione delle discontinuità della derivata."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 31 - Conseguenze del Teorema di Lagrange Monotonia Estremi Locali e Criterio di Derivabilita]]

# Lezione 31 - Conseguenze del Teorema di Lagrange: Monotonia, Estremi Locali e Criterio di Derivabilità

## Sintesi Esecutiva
Questa trentunesima lezione (Sapienza Università di Roma — a cura del prof. S. Salzo, 20 Novembre 2026) completa lo studio delle conseguenze dirette del Teorema di Lagrange fornendo gli strumenti operativi essenziali per lo studio di funzione. Vengono dimostrati dapprima i <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>criteri di monotonia</b></font></mark> sul segno della derivata prima e successivamente la <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>caratterizzazione completa della stretta monotonia</b></font></mark> (consentendo a $f'$ di annullarsi su un insieme privo di intervalli propri). Viene poi stabilito il <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>criterio del segno della derivata prima per gli estremi locali</b></font></mark>, valido anche quando la funzione è continua ma non derivabile in $x_0$, illustrato con controesempi patologici ($2x^2 \sin^2(1/x)$) e con il problema isoperimetrico del cilindro di superficie minima. Infine si dimostra il <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>criterio di derivabilità</b></font></mark> (che collega i limiti laterali di $f'$ alle derivate laterali in $x_0$), da cui discende la celebre proprietà che la derivata <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>può presentare solo discontinuità di seconda specie</b></font></mark>.

---

## 1. Criteri di Monotonia e Stretta Monotonia

> [!IMPORTANT] Teorema 1.1 (Criteri di Monotonia)
> Sia $f: I \to \mathbb{R}$ continua su un intervallo $I$ e derivabile in $\mathring{I}$. Valgono:
> - **(i)** $\forall x \in \mathring{I} : f'(x) \ge 0 \iff f$ è crescente in $I$;
> - **(ii)** $\forall x \in \mathring{I} : f'(x) \le 0 \iff f$ è decrescente in $I$;
> - **(iii)** $\forall x \in \mathring{I} : f'(x) > 0 \implies f$ è strettamente crescente in $I$;
> - **(iv)** $\forall x \in \mathring{I} : f'(x) < 0 \implies f$ è strettamente decrescente in $I$.

> [!NOTE] Attenzione al Dominio (Esempio 1.2)
> I criteri di monotonia valgono **su ciascun singolo intervallo** del dominio, non globalmente su unioni disgiunte: $f(x) = 1/x$ ha $f'(x) = -1/x^2 < 0$ su $\mathbb{R}^*$, quindi è strettamente decrescente separatamente su $]-\infty, 0[$ e su $]0, +\infty[$, ma non è decrescente su tutto $\mathbb{R}^*$ ($-1 < 1$ ma $f(-1) = -1 < 1 = f(1)$).

### Caratterizzazione della Stretta Monotonia
Le condizioni (iii) e (iv) sono solo sufficienti, non necessarie (es. $f(x) = x^3$ è strettamente crescente su $\mathbb{R}$ pur avendo $f'(0) = 0$). Ricordando che un insieme $A \subset \mathbb{R}$ ha interno vuoto se e solo se non contiene <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>intervalli propri</b></font></mark> (intervalli con estremi distinti, Osservazione 1.3), vale la caratterizzazione esatta:

> [!IMPORTANT] Teorema 1.4 (Caratterizzazione della Stretta Monotonia)
> Sia $I \subset \mathbb{R}$ un intervallo e $f: I \to \mathbb{R}$ continua in $I$ e derivabile in $\mathring{I}$. Allora $f$ è strettamente crescente (risp. decrescente) in $I$ se e solo se valgono entrambe le condizioni:
> - **a)** $\forall x \in \mathring{I} : f'(x) \ge 0$ (risp. $f'(x) \le 0$);
> - **b)** l'insieme $\{x \in \mathring{I} \mid f'(x) = 0\}$ non contiene intervalli propri (ha interno vuoto).

In particolare (Osservazione 1.5), se $f'(x) > 0$ ovunque tranne al più in un numero finito di punti dove si annulla, $f$ è strettamente crescente (es. $f(x) = \frac{x^5}{5} - x^4 + \frac{4}{3}x^3$, con $f'(x) = x^2(x - 2)^2 \ge 0$ che si annulla solo in $0$ e $2$).

---

## 2. Criterio per Estremi Locali e Ottimizzazione

> [!IMPORTANT] Teorema 1.7 (Criterio del Segno della Derivata Prima per Estremi Locali)
> Sia $f: A \to \mathbb{R}$ continua e $x_0 \in \mathring{A}$. Supponiamo che esista un intorno $U \subset A$ di $x_0$ tale che $f$ sia derivabile in $U_{x_0} = U \setminus \{x_0\}$ e che:
> $$\forall x \in U_{x_0} : \begin{cases} x < x_0 \implies f'(x) > 0 & (\text{risp. } f'(x) < 0) \\ x > x_0 \implies f'(x) < 0 & (\text{risp. } f'(x) > 0) \end{cases}$$
> Allora $x_0$ è punto di **massimo** (risp. **minimo**) **locale proprio** per $f$.

### Osservazioni e Applicazioni Chiave
- **Non è richiesta la derivabilità in $x_0$ (Esempio 1.9(ii)):** Il criterio richiede solo la *continuità* in $x_0$ e la derivabilità in un intorno bucato $U_{x_0}$. Per $f(x) = |x| - x^2$, $f$ non è derivabile in $0$ ($f'_-(0) = -1$, $f'_+(0) = 1$), ma poiché $f'(x) < 0$ su $]-1/2, 0[$ e $f'(x) > 0$ su $]0, 1/2[$, il Teorema 1.7 certifica che $0$ è punto di minimo locale proprio.
- **Condizione sufficiente ma non necessaria (Osservazione 1.8):** La funzione $f(x) = 2x^2 \sin^2(1/x)$ (con $f(0) = 0$) è derivabile in $0$ con $f'(0) = 0$ e ha un minimo assoluto in $0$, ma oscilla infinite volte in ogni intorno di $0$, senza essere monotona né a sinistra né a destra di $0$.
- **Problema isoperimetrico del cilindro (Esempio 1.10):** Dato il volume $V = \pi r^2 h$, la superficie totale è $S(r) = 2\left(\frac{V}{r} + \pi r^2\right)$. Dallo studio del segno di $S'(r) = 2\left(-\frac{V}{r^2} + 2\pi r\right)$ si trova un unico minimo assoluto per:
$$r_0 = \sqrt[3]{\frac{V}{2\pi}}, \qquad h_0 = 2r_0$$
cioè il cilindro ottimale ha altezza uguale al diametro di base.

---

## 3. Criterio di Derivabilità e Discontinuità della Derivata

```mermaid
flowchart TD
    Hyp["f continua su intervallo I e derivabile in I \\ {x0}"] --> Lim["Esiste lim_{x -> x0} f'(x) = l (finito)"]
    Lim ==> Conc["Teorema 1.11: f è derivabile in x0 e f'(x0) = l"]
    Hyp --> Lat["lim_{x -> x0-} f'(x) = l1, lim_{x -> x0+} f'(x) = l2 (anche +-inf)"]
    Lat ==> LatConc["f'_-(x0) = l1 e f'_+(x0) = l2"]
    Conc --> Disc["Osservazione 1.12: f' può avere SOLO discontinuità di seconda specie"]
```

> [!IMPORTANT] Teorema 1.11 (Criterio di Derivabilità)
> Sia $I \subset \mathbb{R}$ un intervallo di estremi $a, b \in \overline{\mathbb{R}}$ ($a < b$), $x_0 \in I$, e $f: I \to \mathbb{R}$ continua in $I$ e derivabile in $I_{x_0} = I \setminus \{x_0\}$. Allora:
> - **(i)** se $x_0 > a$ e $\lim_{x \to x_0^-} f'(x) = \ell \in \overline{\mathbb{R}}$, allora $f'_-(x_0) = \ell$;
> - **(ii)** se $x_0 < b$ e $\lim_{x \to x_0^+} f'(x) = \ell \in \overline{\mathbb{R}}$, allora $f'_+(x_0) = \ell$.
>
> In particolare, se $\lim_{x \to x_0} f'(x) = \ell \in \mathbb{R}$, allora $f$ è derivabile in $x_0$ e risulta $f'(x_0) = \ell$.

> [!WARNING] Ipotesi Cruciale di Continuità
> Prima di applicare il Teorema 1.11 (ad esempio su funzioni definite a tratti come nell'Esercizio 1.14), è indispensabile verificare preliminarmente che $f$ sia **continua in $x_0$**.

### Discontinuità della Derivata (Osservazione 1.12 ed Esempio 1.13)
Dal Teorema 1.11 segue che se $f$ è derivabile in $x_0$ ed esistono i limiti sinistro e destro di $f'$ in $x_0$, essi coincidono necessariamente con $f'(x_0)$. Pertanto la funzione derivata $f'$ **non può avere discontinuità eliminabili né di prima specie (a salto)**: le sue uniche discontinuità possibili sono di <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>seconda specie</b></font></mark>.
Un esempio concreto è fornito da $f(x) = 2x^2 \sin^2(1/x)$ (con $f(0) = 0$), la cui derivata per $x \neq 0$ è:
$$f'(x) = 4x \sin^2\left(\frac{1}{x}\right) - 2\sin\left(\frac{2}{x}\right)$$
che non ammette limite né destro né sinistro per $x \to 0$, pur essendo $f'(0) = 0$.

### Sintesi Operativa: Ricerca di Estremi Assoluti (Esercizio 1.15)
Per $f(x) = 3x + |x^3 - 8|$ su $[-2, 3]$:
1. $f$ è continua sul compatto $[-2, 3]$, quindi per Weierstrass ammette massimo e minimo assoluti.
2. Si separa la legge a tratti attorno a $x = 2$: tramite il Teorema 1.11 si verifica $f'_-(2) = -9 \neq 15 = f'_+(2)$ (punto angoloso).
3. Si raccolgono i candidati: punti critici interni $\{-1, 1\}$, punti interni di non derivabilità $\{2\}$, frontiera $\{-2, 3\}$.
4. Valutando $f(-1) = 6$, $f(1) = 10$, $f(2) = 6$, $f(-2) = 10$, $f(3) = 28$, si conclude che $-1$ e $2$ sono punti di minimo assoluto e $3$ è punto di massimo assoluto.
