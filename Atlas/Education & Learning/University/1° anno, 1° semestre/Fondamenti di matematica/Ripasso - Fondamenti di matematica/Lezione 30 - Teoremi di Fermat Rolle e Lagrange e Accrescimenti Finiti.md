---
status: permanent
type: lecture
area: education
related: ["[[Lezione 29 - La Derivata II Regole di Derivazione e Derivate Elementari II]]", "[[Lezione 31 - Conseguenze del Teorema di Lagrange Monotonia Estremi Locali e Criterio di Derivabilita]]", "[[Dimostrazioni]]", "[[Assiomi, proposizioni ecc...]]", "[[University]]"]
aliases: ["Lezione 30", "Fondamenti di Matematica Lezione 30", "Teoremi di Fermat Rolle e Lagrange", "Lezione 30 - Teoremi di Fermat Rolle e Lagrange e Accrescimenti Finiti"]
source: "Lezione 30.pdf"
title: "Lezione 30 - Teoremi di Fermat, Rolle e Lagrange e Accrescimenti Finiti"
date: '2026-11-19'
updated: '2026-11-24T09:45'
tags: [education/university, education/matematica, education/lecture]
summary: "Derivate laterali, classificazione di punti angolosi e cuspidi, topologia elementare su R (punti interni, esterni e di frontiera), nozioni di estremo locale e punto critico, e dimostrazione della catena dei teoremi fondamentali del calcolo differenziale: Fermat, Rolle, Lagrange, teorema degli accrescimenti finiti (funzioni Lipschitziane) e caratterizzazione delle funzioni costanti."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 30 - Teoremi di Fermat Rolle e Lagrange e Accrescimenti Finiti]]

# Lezione 30 - Teoremi di Fermat, Rolle e Lagrange e Accrescimenti Finiti

## Sintesi Esecutiva
Questa trentesima lezione (Sapienza Università di Roma — a cura del prof. S. Salzo, 19 Novembre 2026) getta il ponte tra il comportamento locale della derivata e le proprietà globali di una funzione su un intervallo. Si definiscono innanzitutto la <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>derivata sinistra e destra</b></font></mark>, classificando i punti di non derivabilità con continuità (<mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>punti angolosi</b></font></mark> e <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>cuspidi</b></font></mark>) e provando che la derivabilità laterale implica la continuità laterale. Introdotte le nozioni di <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>estremo locale</b></font></mark>, <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>punto critico</b></font></mark> e la partizione topologica in punti interni ($\mathring{A}$), esterni e di frontiera, la lezione sviluppa l'intera architettura deduttiva dei grandi teoremi del calcolo differenziale: la <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>Regola di Fermat</b></font></mark>, il <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>Teorema di Rolle</b></font></mark> e il <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>Teorema di Lagrange (del valor medio)</b></font></mark>. Infine si avviano le conseguenze di Lagrange dimostrando il <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>Teorema degli accrescimenti finiti</b></font></mark> (equivalenza tra lipschitzianità e limitatezza della derivata) e il corollario sulla caratterizzazione delle <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>funzioni costanti su un intervallo</b></font></mark>.

---

## 1. Derivate Laterali, Punti Angolosi e Cuspidi

> [!IMPORTANT] Definizione 1.1 (Derivata Sinistra e Destra)
> Sia $A \subset \mathbb{R}$, $x_0 \in A$ punto di accumulazione a sinistra (risp. a destra) per $A$, e $f: A \to \mathbb{R}$. Se esiste finito il limite:
> $$\lim_{x \to x_0^-} \frac{f(x) - f(x_0)}{x - x_0} \qquad \left(\text{risp. } \lim_{x \to x_0^+} \frac{f(x) - f(x_0)}{x - x_0}\right)$$
> allora $f$ si dice **derivabile a sinistra** (risp. **a destra**) in $x_0$ e tale limite si denota $f'_-(x_0)$ (risp. $f'_+(x_0)$).

Se $x_0$ è di accumulazione bilatero, $f$ è derivabile in $x_0$ se e solo se esistono finite $f'_-(x_0)$ e $f'_+(x_0)$ e coincidono. Inoltre (Proposizione 1.6), la derivabilità a sinistra (risp. a destra) implica la continuità a sinistra (risp. a destra).

> [!IMPORTANT] Definizione 1.4 (Punto Angoloso e Punto di Cuspide)
> Sia $x_0 \in A$ di accumulazione bilatero e supponiamo che $f$ sia continua in $x_0$ e che esistano (finite o infinite) $f'_-(x_0)$ e $f'_+(x_0)$:
> - **Punto angoloso:** $f'_-(x_0) \neq f'_+(x_0)$ e le due derivate **non sono entrambe infinite** (es. $f(x) = |x|$ in $0$, dove $f'_-(0) = -1 \neq 1 = f'_+(0)$).
> - **Punto di cuspide:** $f'_-(x_0) = +\infty$ e $f'_+(x_0) = -\infty$, oppure $f'_-(x_0) = -\infty$ e $f'_+(x_0) = +\infty$.

---

## 2. Estremi Locali e Topologia di Base

> [!IMPORTANT] Definizione 2.1 (Estremi Locali e Punti Critici)
> Sia $f: A \to \mathbb{R}$ e $x_0 \in A$ punto di accumulazione per $A$:
> 1. **Minimo locale (relativo):** esiste un intorno $U$ di $x_0$ tale che $f(x_0) \le f(x)$ per ogni $x \in U \cap A_{x_0}$ (*proprio* se vale $<$).
> 2. **Massimo locale (relativo):** esiste un intorno $U$ di $x_0$ tale che $f(x) \le f(x_0)$ per ogni $x \in U \cap A_{x_0}$ (*proprio* se vale $<$).
> 3. **Punto critico (stazionario):** $f$ è derivabile in $x_0$ e $f'(x_0) = 0$.

> [!IMPORTANT] Definizione 2.3 (Punti Interni, Esterni e di Frontiera)
> Dato $A \subset \mathbb{R}$ e $x_0 \in \mathbb{R}$:
> - **Interno ad $A$ ($x_0 \in \mathring{A}$):** esiste un intorno $U$ di $x_0$ tale che $U \subset A$. Ogni punto interno è automaticamente di accumulazione bilatero per $A$.
> - **Esterno ad $A$:** esiste un intorno $U$ di $x_0$ tale che $U \subset \complement A$ ($U \cap A = \emptyset$).
> - **Di frontiera di $A$:** né interno né esterno, ossia per ogni intorno $U$ di $x_0$ si ha $U \cap A \neq \emptyset$ e $U \cap \complement A \neq \emptyset$. In generale la frontiera coincide con $\overline{A} \setminus \mathring{A}$.

---

## 3. Catena Deduttiva: Fermat, Rolle e Lagrange

```mermaid
flowchart TD
    Weier["Teorema di Weierstrass (su [a, b])"] --> Rolle["Teorema di Rolle: f(a)=f(b) => esiste c in ]a,b[ con f'(c)=0"]
    Fermat["Teorema 2.6 (Regola di Fermat): estremo locale interno derivabile => f'(x0)=0"] --> Rolle
    Rolle ==> Lagrange["Teorema 2.10 (Lagrange): esiste c in ]a,b[ con f'(c) = (f(b)-f(a))/(b-a)"]
    Lagrange --> Lip["Teorema 3.1 (Accrescimenti Finiti): f L-Lipschitziana <=> |f'(x)| <= L"]
    Lip --> Cost["Corollario 3.4: f costante su intervallo I <=> f'(x) = 0 su interno(I)"]
```

> [!IMPORTANT] Teorema 2.6 (Regola di Fermat)
> Sia $f: A \to \mathbb{R}$ derivabile in un punto $x_0$ **interno** ad $A$. Allora:
> $$x_0 \text{ è punto di minimo o massimo locale per } f \implies f'(x_0) = 0$$

> [!NOTE] Osservazione 2.7 (Limiti e Strategia di Ottimizzazione Globale)
> - **Non vale il viceversa:** $f(x) = x^3$ ha $f'(0) = 0$, ma $0$ non è estremo locale.
> - **L'ipotesi $x_0 \in \mathring{A}$ è essenziale:** $f(x) = x$ su $[0, 1]$ ha estremi globali in $0$ e $1$ con derivata sempre $1 \neq 0$.
> - **Ricerca di estremi globali:** per individuare massimi e minimi globali su $A$ occorre confrontare i valori di $f$ su tre categorie di punti candidati:
>   1. punti interni critici ($f'(x) = 0$);
>   2. punti interni in cui $f$ non è derivabile;
>   3. punti di frontiera di $A$.

> [!IMPORTANT] Teorema 2.8 (Teorema di Rolle)
> Sia $f: [a, b] \to \mathbb{R}$ continua su $[a, b]$ e derivabile su $]a, b[$. Se $f(a) = f(b)$, allora esiste $c \in ]a, b[$ tale che:
> $$f'(c) = 0$$

*Controesempio (Esempio 2.9):* Se cade la derivabilità anche in un solo punto interno, il teorema fallisce: $f(x) = |x|$ su $[-1, 1]$ soddisfa $f(-1) = f(1) = 1$, ma $f'(x) = \pm 1 \neq 0$ ovunque esista.

> [!IMPORTANT] Teorema 2.10 (Teorema di Lagrange o del Valor Medio)
> Sia $f: [a, b] \to \mathbb{R}$ continua su $[a, b]$ e derivabile su $]a, b[$. Allora esiste $c \in ]a, b[$ tale che:
> $$\frac{f(b) - f(a)}{b - a} = f'(c)$$

Geometricamente, esiste almeno un punto interno in cui la retta tangente al grafico di $f$ è parallela alla retta secante passante per $(a, f(a))$ e $(b, f(b))$.

---

## 4. Conseguenze del Teorema di Lagrange (Parte I)

> [!IMPORTANT] Teorema 3.1 (Teorema degli Accrescimenti Finiti)
> Sia $I \subset \mathbb{R}$ un intervallo, $f: I \to \mathbb{R}$ continua su $I$ e derivabile in $\mathring{I}$, e sia $L \in \mathbb{R}_+$. Sono equivalenti:
> - **(i)** $f$ è **Lipschitziana** su $I$ con costante $L$: $\forall x, y \in I, \; |f(x) - f(y)| \le L |x - y|$;
> - **(ii)** $\forall x \in \mathring{I}, \; |f'(x)| \le L$.

In particolare (Osservazione 3.2), $f$ è Lipschitziana su $I$ se e solo se $f'$ è limitata su $\mathring{I}$ (es. $\sin x$ è $1$-Lipschitziana su $\mathbb{R}$ perché $|\cos x| \le 1$).

> [!IMPORTANT] Corollario 3.4 (Caratterizzazione delle Funzioni Costanti)
> Sia $f: I \to \mathbb{R}$ continua in un **intervallo** $I$ e derivabile in $\mathring{I}$. Allora:
> $$f \text{ è costante su } I \iff \forall x \in \mathring{I} : f'(x) = 0$$

> [!TIP] Attenzione all'Ipotesi di Intervallo (Esempio 3.5)
> Se il dominio non è un singolo intervallo, una funzione con derivata nulla può assumere costanti **diverse** su componenti connesse distinte. Per $f(x) = \arctan x + \arctan\left(\frac{1}{x}\right)$ su $\mathbb{R}^* = ]-\infty, 0[ \cup ]0, +\infty[$, si ha $f'(x) = 0$ ovunque in $\mathbb{R}^*$, ma:
> $$\arctan x + \arctan\frac{1}{x} = \begin{cases} \dfrac{\pi}{2} & \text{se } x > 0 \\[6pt] -\dfrac{\pi}{2} & \text{se } x < 0 \end{cases}$$
