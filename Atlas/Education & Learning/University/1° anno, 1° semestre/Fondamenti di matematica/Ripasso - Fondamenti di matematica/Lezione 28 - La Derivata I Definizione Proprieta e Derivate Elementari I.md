---
status: permanent
type: lecture
area: education
related: ["[[Lezione 27 - Serie Numeriche IV Criterio di Leibniz Convergenza Assoluta e Serie Esponenziale]]", "[[Lezione 29 - La Derivata II Regole di Derivazione e Derivate Elementari II]]", "[[Dimostrazioni]]", "[[Assiomi, proposizioni ecc...]]", "[[University]]"]
aliases: ["Lezione 28", "Fondamenti di Matematica Lezione 28", "La Derivata parte I", "Lezione 28 - La Derivata I Definizione Proprieta e Derivate Elementari I"]
source: "Lezione 28.pdf"
title: "Lezione 28 - La Derivata (Parte I): Definizione, Proprietà e Derivate Elementari I"
date: '2026-11-10'
updated: '2026-11-24T09:45'
tags: [education/university, education/matematica, education/lecture]
summary: "Introduzione storico-fisica al concetto di derivata (metodo di Fermat, principio di minor tempo, legge di riflessione di Erone e legge di rifrazione di Snell), definizione formale di rapporto incrementale e derivata, interpretazione cinematica e geometrica (retta tangente), legame derivabilità-continuità con controesempi classici e calcolo diretto delle derivate delle prime funzioni elementari."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 28 - La Derivata I Definizione Proprieta e Derivate Elementari I]]

# Lezione 28 - La Derivata (Parte I): Definizione, Proprietà e Derivate Elementari I

## Sintesi Esecutiva
Questa ventottesima lezione (Sapienza Università di Roma — a cura del prof. S. Salzo, 10 Novembre 2026) inaugura il calcolo differenziale introducendo il concetto di <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>derivata di una funzione reale</b></font></mark>. Si parte dalle radici storiche e fisiche del problema delle tangenti e dell'ottimizzazione: il <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>metodo di Fermat (1638)</b></font></mark> per il problema isoperimetrico del rettangolo e il <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>principio di Fermat di minor tempo</b></font></mark>, da cui discendono la legge di riflessione (Erone) e la legge di rifrazione di Snell. Viene quindi formalizzata la definizione di <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>rapporto incrementale</b></font></mark> e di <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>funzione derivabile</b></font></mark> (nelle notazioni di Lagrange, Eulero, Leibniz e Newton), illustrandone l'interpretazione cinematica (velocità istantanea) e geometrica (<mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>retta tangente</b></font></mark>). Si dimostra il risultato strutturale fondamentale secondo cui <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>derivabilità implica continuità</b></font></mark>, esibendo controesempi classici dell'implicazione inversa ($|x|$, $\sqrt{x}$, $\sqrt[3]{x}$, $x\sin(1/x)$, funzione di Weierstrass). La lezione si conclude con il calcolo rigoroso tramite definizione delle prime sei derivate elementari: potenze $x^n$ e $x^\alpha$, $\sin x$, $\cos x$, $a^x$ ($e^x$) e $\log x$.

---

## 1. Origini Storiche e Motivazioni Fisiche

### Il Problema Isoperimetrico di Fermat (1638)
Il concetto di derivata nasce storicamente da due grandi problemi: il calcolo della retta tangente a una curva piana e la ricerca dei massimi e minimi di una funzione.
Fermat affrontò il problema di determinare il rettangolo di area massima dato il semiperimetro $p > 0$. Indicando con $x \in ]0, p[$ la lunghezza di un lato, l'area è:
$$f(x) = x(p - x) = px - x^2$$
Considerando un incremento infinitesimo $h$, Fermat osservò che in prossimità di un massimo la funzione varia molto lentamente, ossia $f(x + h) \approx f(x)$:
$$px - x^2 + ph - 2xh - h^2 \approx px - x^2 \iff ph \approx 2xh + h^2 \iff p \approx 2x + h \xrightarrow{h \to 0} x = \frac{p}{2}$$
dimostrando che il rettangolo di area massima è il quadrato.

### Principio di Fermat di Minor Tempo: Riflessione e Rifrazione
Secondo il <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>principio di Fermat</b></font></mark>, tra tutti i cammini possibili tra due punti $A$ e $B$, un raggio di luce segue quello che minimizza il tempo di percorrenza.

1. **Legge di riflessione (Erone di Alessandria, I sec. d.C.):** In un mezzo omogeneo la velocità della luce è costante, quindi minimizzare il tempo equivale a minimizzare la lunghezza $\ell(x) = \sqrt{x^2 + a^2} + \sqrt{(c - x)^2 + b^2}$. Imponendo $\ell'(x) = 0$ si ottiene:
$$\frac{x}{\sqrt{x^2 + a^2}} = \frac{c - x}{\sqrt{(c - x)^2 + b^2}} \iff \frac{a}{x} = \frac{b}{c - x} \iff \theta_i = \theta_r$$
ovvero l'uguaglianza tra angolo di incidenza e angolo di riflessione rispetto alla normale allo specchio.

2. **Legge di rifrazione (Snell, 1621):** Se il raggio passa da un mezzo con velocità $v_1$ a uno con velocità $v_2$, il tempo totale è:
$$T(x) = \frac{\sqrt{x^2 + a^2}}{v_1} + \frac{\sqrt{(c - x)^2 + b^2}}{v_2}$$
Annullando la derivata $T'(x) = 0$ si ricava la <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>legge di Snell</b></font></mark>:
$$\frac{\sin \theta_i}{v_1} = \frac{\sin \theta_r}{v_2} \iff \frac{\sin \theta_i}{\sin \theta_r} = \frac{v_1}{v_2}$$
Poiché $f(x) = \frac{\sin \theta_i}{\sin \theta_r}$ è continua e strettamente crescente su $[0, c[$ con $f(0) = 0$ e $\lim_{x \to c^-} f(x) = +\infty$, per il teorema dei valori intermedi esiste un'unica soluzione $x \in ]0, c[$.

---

## 2. Definizione Formale di Derivata e Interpretazioni

Posto $A_{x_0} = A \setminus \{x_0\}$ per $A \subset \mathbb{R}$ e $x_0 \in A$:

> [!IMPORTANT] Definizione 2.1 (Rapporto Incrementale e Derivata)
> Sia $A \subset \mathbb{R}$, $f: A \to \mathbb{R}$ e $x_0 \in A$ un punto di accumulazione per $A$. La funzione:
> $$A_{x_0} \to \mathbb{R} : x \mapsto \frac{f(x) - f(x_0)}{x - x_0}$$
> si chiama **rapporto incrementale** di $f$ relativo al punto $x_0$.
> La funzione $f$ si dice **derivabile in $x_0$** se esiste finito $\ell \in \mathbb{R}$ tale che:
> $$\lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0} = \ell \iff \lim_{h \to 0} \frac{f(x_0 + h) - f(x_0)}{h} = \ell$$
> Tale limite $\ell$ si chiama **derivata di $f$ in $x_0$** e si indica con:
> $$f'(x_0) \text{ (Lagrange)}, \quad Df(x_0) \text{ (Eulero)}, \quad \frac{df}{dx}(x_0) \text{ (Leibniz)}, \quad \dot{f}(x_0) \text{ (Newton)}$$
> Se $A' = \{x \in A \mid x \text{ è di accumulazione per } A \text{ e } f \text{ è derivabile in } x\} \neq \emptyset$, la funzione $x \in A' \mapsto f'(x)$ si chiama **funzione derivata** di $f$.

Se il limite del rapporto incrementale esiste ma è infinito ($\pm \infty$), $f$ **non è derivabile** in $x_0$, ma si dice che $f$ è *dotata di derivata* in $x_0$ (scrivendo con abuso di notazione $f'(x_0) = \pm \infty$).

### Interpretazione Cinematica e Geometrica
- **Interpretazione cinematica (Osservazione 2.3):** Se $s(t)$ rappresenta la posizione lungo una retta all'istante $t$, il rapporto incrementale $\frac{s(t) - s(t_0)}{t - t_0}$ è la *velocità media* su $[t_0, t]$, mentre $s'(t_0)$ è la <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>velocità istantanea</b></font></mark> all'istante $t_0$.
- **Significato geometrico (Osservazione 2.4):** Il rapporto incrementale $\frac{f(x_0 + h) - f(x_0)}{h} = \tan \alpha_h$ è il coefficiente angolare della retta secante $r_h$ passante per $P_0 = (x_0, f(x_0))$ e $Q_h = (x_0 + h, f(x_0 + h))$. Per $h \to 0$, se $f$ è derivabile in $x_0$, le secanti tendono alla <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>retta tangente</b></font></mark> di pendenza $f'(x_0) = \tan \alpha$ ed equazione:
$$y = f(x_0) + f'(x_0)(x - x_0)$$

### Primi Esempi Diretti (Esempio 2.5)
- **Costante:** $Dc = 0$.
- **Funzione affine:** $D(ax + b) = a$.
- **Quadratica:** $Dx^2 = 2x$.
- **Reciproco:** $D\left(\frac{1}{x}\right) = -\frac{1}{x^2}$ per $x \neq 0$.
- **Funzione segno $\operatorname{sgn}(x)$:** derivabile con derivata $0$ per $x \neq 0$, ma non derivabile in $0$ dove il rapporto incrementale è $\frac{1}{|x|} \to +\infty$ (esempio di funzione non continua ma dotata di derivata $+\infty$).

---

## 3. Legame tra Derivabilità e Continuità

```mermaid
flowchart LR
    Der["f derivabile in x0 (limite finito)"] ==> Cont["f continua in x0"]
    Cont -. "Non vale il viceversa" .-> Ex["Controesempi: |x|, sqrt(x), x*sin(1/x), Weierstrass"]
    Inf["f'(x0) = +-infinito"] -. "Non implica continuità" .-> Sgn["Controesempio: sgn(x) in 0"]
```

> [!IMPORTANT] Proposizione 2.6 (Derivabilità Implica Continuità)
> Sia $A \subset \mathbb{R}$, $f: A \to \mathbb{R}$ e $x_0 \in A$ punto di accumulazione di $A$. Allora:
> $$f \text{ è derivabile in } x_0 \implies f \text{ è continua in } x_0$$

*Idea della prova:* si scrive $f(x) = f(x_0) + \frac{f(x) - f(x_0)}{x - x_0}(x - x_0)$ e si passa al limite per $x \to x_0$, ottenendo $f(x_0) + f'(x_0) \cdot 0 = f(x_0)$.

### Controesempi: Funzioni Continue ma Non Derivabili (Esempio 2.8)
Il viceversa della Proposizione 2.6 è falso: la derivabilità è una proprietà strettamente più forte della continuità.
1. $f(x) = |x|$: continua in $\mathbb{R}$, non derivabile in $0$ perché $\frac{|x|}{x} = \operatorname{sgn}(x)$ non ha limite per $x \to 0$. Per $x_0 \neq 0$, $f'(x_0) = \operatorname{sgn}(x_0)$.
2. $f(x) = \sqrt{x}$ su $\mathbb{R}_+$: continua in $0$, ma $\lim_{x \to 0^+} \frac{\sqrt{x}}{x} = +\infty$.
3. $f(x) = \sqrt[3]{x}$ su $\mathbb{R}$: continua in $0$, ma $\lim_{x \to 0} \frac{\sqrt[3]{x}}{x} = \lim_{x \to 0} \frac{1}{\sqrt[3]{x^2}} = +\infty$.
4. $f(x) = x \sin(1/x)$ (prolungata con $f(0) = 0$): continua in $0$, ma il rapporto incrementale è $\sin(1/x)$ che non ammette limite per $x \to 0$.
5. **Funzione di Weierstrass:** $f(x) = \sum_{n=0}^{+\infty} a^n \cos(b^n \pi x)$ con $0 < a < 1$ e $ab > 1 + \frac{3\pi}{2}$. È continua in ogni punto di $\mathbb{R}$ ma **non derivabile in alcun punto** di $\mathbb{R}$.

---

## 4. Derivate delle Funzioni Elementari (Parte I)

Calcolate direttamente dalla definizione di limite del rapporto incrementale e dai limiti notevoli (con dimostrazioni complete in [[Dimostrazioni]]):

| # | Funzione $f(x)$ | Derivata $f'(x)$ | Dominio di Derivabilità | Strumento Principale |
| :---: | :---: | :---: | :---: | :--- |
| **1** | $x^n$ ($n \in \mathbb{N}, n \ge 1$) | $n x^{n-1}$ | $\mathbb{R}$ | Binomio di Newton |
| **2** | $x^\alpha$ ($\alpha \in \mathbb{R}$) | $\alpha x^{\alpha - 1}$ | $\mathbb{R}_+^*$ (e $0$ se $\alpha \ge 1$) | $\lim_{y \to 0} \frac{(1+y)^\alpha - 1}{y} = \alpha$ |
| **3** | $\sin x$ | $\cos x$ | $\mathbb{R}$ | Formule di addizione e limiti notevoli $\sin, \cos$ |
| **4** | $\cos x$ | $-\sin x$ | $\mathbb{R}$ | Formule di addizione e limiti notevoli $\sin, \cos$ |
| **5** | $a^x$ ($a > 0$) | $a^x \log a$ | $\mathbb{R}$ | $\lim_{h \to 0} \frac{a^h - 1}{h} = \log a$ |
| **5 bis** | $e^x$ | $e^x$ | $\mathbb{R}$ | Caso particolare $a = e$ |
| **6** | $\log x$ | $\frac{1}{x}$ | $\mathbb{R}_+^*$ | $\lim_{y \to 0} \frac{\log(1+y)}{y} = 1$ |

> [!NOTE] Osservazione 3.1 (Primo Problema di Cauchy)
> La funzione esponenziale naturale $f(x) = e^x$ soddisfa il sistema:
> $$\begin{cases} f'(x) = f(x) \\ f(0) = 1 \end{cases}$$
> che costituisce il primo esempio di <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>equazione differenziale con condizione iniziale (problema di Cauchy)</b></font></mark>.
