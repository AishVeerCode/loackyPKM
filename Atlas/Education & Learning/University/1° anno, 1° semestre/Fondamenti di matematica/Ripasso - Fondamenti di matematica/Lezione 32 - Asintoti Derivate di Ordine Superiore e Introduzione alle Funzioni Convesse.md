---
status: permanent
type: lecture
area: education
related: ["[[Lezione 31 - Conseguenze del Teorema di Lagrange Monotonia Estremi Locali e Criterio di Derivabilita]]", "[[Dimostrazioni]]", "[[Assiomi, proposizioni ecc...]]", "[[University]]"]
aliases: ["Lezione 32", "Fondamenti di Matematica Lezione 32", "Asintoti e Derivate di Ordine Superiore", "Lezione 32 - Asintoti Derivate di Ordine Superiore e Introduzione alle Funzioni Convesse"]
source: "Lezione 32.pdf"
title: "Lezione 32 - Asintoti, Derivate di Ordine Superiore e Introduzione alle Funzioni Convesse"
date: '2026-11-23'
updated: '2026-12-09T13:25'
tags: [education/university, education/matematica, education/lecture]
summary: "Definizione e caratterizzazione di asintoti orizzontali, obliqui e verticali con significato geometrico tramite la distanza punto-retta; derivate di ordine superiore, regola di Leibniz e algebra C^n(A); introduzione alle funzioni convesse dalla disuguaglianza geometrico-aritmetica (G-A) di Cauchy alla disuguaglianza di Jensen per medie aritmetiche e pesate."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 32 - Asintoti Derivate di Ordine Superiore e Introduzione alle Funzioni Convesse]]

# Lezione 32 - Asintoti, Derivate di Ordine Superiore e Introduzione alle Funzioni Convesse

## Sintesi Esecutiva
Questa trentaduesima lezione (Sapienza Università di Roma — a cura del prof. S. Salzo, 23 Novembre 2026) sviluppa tre blocchi fondamentali per completare lo studio qualitativo delle funzioni reali, proseguendo il percorso iniziato in [[Lezione 31 - Conseguenze del Teorema di Lagrange Monotonia Estremi Locali e Criterio di Derivabilita]]. Nella prima parte vengono formalizzati gli <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>asintoti orizzontali, obliqui e verticali</b></font></mark>, chiarendone il significato geometrico tramite la distanza punto-retta e dimostrandone la caratterizzazione operativa. Nella seconda parte si introducono per ricorrenza le <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>derivate di ordine superiore</b></font></mark>, la <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>regola di Leibniz</b></font></mark> per la derivata $n$-esima di un prodotto e l'algebra $\mathscr{C}^n(A)$. Nella terza parte si gettano le basi delle <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>funzioni convesse</b></font></mark> partendo dalla media geometrica e dalla <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>disuguaglianza geometrico-aritmetica (G-A)</b></font></mark> di Cauchy fino alla <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>disuguaglianza di Jensen</b></font></mark> per $n$ termini e per medie pesate. Infine, i complementi offrono due dimostrazioni complete (geometrica e analitica) della formula della distanza punto-retta nel piano euclideo.

---

## 1. Asintoti del Grafico di una Funzione

```mermaid
flowchart TD
    Def["Asintoti di f: A -> R"] --> Inf["A illimitato sup./inf. (x -> +-inf)"]
    Def --> Fin["x0 di accumulazione laterale per A"]
    Inf --> Cond["lim [f(x) - (mx + q)] = 0"]
    Cond --> Orizz["m = 0: Asintoto Orizzontale (y = q)"]
    Cond --> Obl["m != 0: Asintoto Obliquo (y = mx + q)"]
    Fin --> Vert["lim_{x -> x0+-} f(x) = +-inf: Asintoto Verticale (x = x0)"]
```

> [!IMPORTANT] Definizione 1.1 (Asintoto a Destra, a Sinistra e Verticale)
> Sia $f: A \to \mathbb{R}$ una funzione.
> - Se $A$ è illimitato superiormente (risp. inferiormente), la retta $y = mx + q$ ($m, q \in \mathbb{R}$) è un **asintoto a destra** (risp. **a sinistra**) per il grafico di $f$ se:
> $$\lim_{x \to +\infty} \bigl(f(x) - (mx + q)\bigr) = 0 \qquad \left(\text{risp. } \lim_{x \to -\infty} \bigl(f(x) - (mx + q)\bigr) = 0\right)$$
>   Se $m \neq 0$ l'asintoto si dice **obliquo**, altrimenti ($m = 0$) si dice **orizzontale**.
> - Se $x_0 \in \mathbb{R}$ è di accumulazione a sinistra (oppure a destra) per $A$ e vale $\lim_{x \to x_0^-} f(x) = \pm\infty$ (oppure $\lim_{x \to x_0^+} f(x) = \pm\infty$), la retta $x = x_0$ è un **asintoto verticale** per il grafico di $f$.

### Significato Geometrico e Riscrittura Asintotica (Osservazione 1.2)
1. **Distanza punto-retta:** Dalla geometria euclidea, la distanza del punto $P_x = (x, f(x))$ del grafico di $f$ dalla retta $r: y = mx + q$ (cioè $mx - y + q = 0$) è:
$$\delta(x) = \operatorname{dist}(P_x, r) = \frac{|f(x) - (mx + q)|}{\sqrt{m^2 + 1}}$$
   Pertanto la condizione $\lim_{x \to \pm\infty} [f(x) - (mx + q)] = 0$ equivale esattamente a $\lim_{x \to \pm\infty} \delta(x) = 0$: il grafico di $f$ si avvicina indefinitamente alla retta al tendere di $x$ all'infinito.
2. **Decomposizione esplicita:** Se $f$ si può riscrivere nella forma $f(x) = mx + q + \omega(x)$ con $\omega(x) \to 0$ per $x \to \pm\infty$, allora $y = mx + q$ è immediatamente asintoto per $f$.
   - *Esempio:* per $f(x) = \log(e^{2x} - 1) + 1$ su $\mathbb{R}_+^*$, raccogliendo $e^{2x}$ si ottiene $f(x) = 2x + 1 + \log(1 - e^{-2x})$; poiché $\log(1 - e^{-2x}) \to 0$ per $x \to +\infty$, la retta $y = 2x + 1$ è asintoto obliquo a destra.

> [!IMPORTANT] Proposizione 1.3 (Caratterizzazione Operativa degli Asintoti)
> Sia $f: A \to \mathbb{R}$ definita in un insieme $A$ non limitato superiormente (risp. inferiormente). La retta $y = mx + q$ è un asintoto a destra (risp. a sinistra) per il grafico di $f$ se e solo se:
> $$\lim_{x \to +\infty} \frac{f(x)}{x} = m \qquad \text{e} \qquad \lim_{x \to +\infty} \bigl(f(x) - mx\bigr) = q$$
> (risp. con $x \to -\infty$).

### Conseguenze ed Esempi Notevoli
- **Asintoto orizzontale vs obliquo (Osservazione 1.4):** L'esistenza di un asintoto orizzontale $y = q$ equivale a $\lim_{x \to \pm\infty} f(x) = q \in \mathbb{R}$. Se invece esiste un asintoto obliquo ($m \neq 0$), allora:
$$f(x) = \frac{f(x)}{x} \cdot x \to \begin{cases} (\operatorname{sgn} m)\infty & \text{se } x \to +\infty \\ -(\operatorname{sgn} m)\infty & \text{se } x \to -\infty \end{cases}$$
  quindi la funzione è necessariamente infinita per $x \to \pm\infty$ (e non può avere contemporaneamente asintoto orizzontale e obliquo allo stesso estremo).
- **Esempio 1.5:** Per $f(x) = \sqrt{x^2 + 1}$ si ottiene $\lim_{x \to \pm\infty} \frac{\sqrt{x^2 + 1}}{x} = \lim_{x \to \pm\infty} \frac{|x|}{x}\sqrt{1 + 1/x^2} = \pm 1$ e, razionalizzando, $\lim_{x \to \pm\infty} (\sqrt{x^2 + 1} - |x|) = \lim_{x \to \pm\infty} \frac{1}{\sqrt{x^2 + 1} + |x|} = 0$. Dunque $y = x$ è asintoto obliquo a destra e $y = -x$ è asintoto obliquo a sinistra.

---

## 2. Derivate di Ordine Superiore

> [!IMPORTANT] Definizione 2.1 e 2.4 (Derivata Seconda e Derivata di Ordine $n + 1$)
> Sia $A \subset \mathbb{R}$ tale che $A \subset \operatorname{Dr}(A)$ (ogni punto di $A$ è di accumulazione per $A$, condizione verificata se $A$ è un'unione di intervalli) e $f: A \to \mathbb{R}$.
> - Se $f$ è derivabile su tutto $A$ e $f': A \to \mathbb{R}$ è derivabile in $x_0 \in A$, $f$ si dice **derivabile due volte in $x_0$** e la derivata di $f'$ in $x_0$ è la **derivata seconda**:
> $$f''(x_0) = \lim_{x \to x_0} \frac{f'(x) - f'(x_0)}{x - x_0} = \lim_{h \to 0} \frac{f'(x_0 + h) - f'(x_0)}{h} \in \mathbb{R}$$
>   indicata anche con $f^{(2)}(x_0), D^2 f(x_0), \frac{d^2 f}{dx^2}(x_0), \ddot{f}(x_0)$.
> - **Per ricorrenza ($n \in \mathbb{N}^*$):** se $f$ è derivabile $n$ volte su tutto $A$ con derivata $f^{(n)}: A \to \mathbb{R}$ e $f^{(n)}$ è derivabile in $x_0 \in A$, allora $f$ è **derivabile $n + 1$ volte in $x_0$** con derivata $(n + 1)$-esima $f^{(n+1)}(x_0) = D^{n+1} f(x_0) = \frac{d^{n+1} f}{dx^{n+1}}(x_0)$.

### Esempi e Regole Algebriche (Esempio 2.3 e Osservazione 2.5)
- **Potenze intere ($n \in \mathbb{N}^*$):** per $p_n(x) = x^n$ si ha $p'_n(x) = n x^{n-1}$ e $p''_n(x) = n(n - 1) x^{n-2}$ (con $p''_1(x) = 0$).
- **Funzioni trigonometriche:** $D^2 \sin x = -\sin x$ e $D^2 \cos x = -\cos x$.
- **Linearità e <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>Regola di Leibniz</b></font></mark>:** per induzione su $n \in \mathbb{N}^*$, se $f, g: A \to \mathbb{R}$ sono $n$ volte derivabili in $A$ e $\alpha, \beta \in \mathbb{R}$, anche $\alpha f + \beta g$ e $f \cdot g$ sono $n$ volte derivabili in $A$ con:
$$(\alpha f + \beta g)^{(n)}(x) = \alpha f^{(n)}(x) + \beta g^{(n)}(x)$$
$$(f \cdot g)^{(n)}(x) = \sum_{k=0}^n \binom{n}{k} f^{(n-k)}(x) \cdot g^{(k)}(x)$$
  dove per convenzione $f^{(0)} = f$ e $g^{(0)} = g$.
- **Spazio $\mathscr{C}^n(A)$:** l'insieme delle funzioni definite su $A$, derivabili $n$ volte in $A$ e con derivata $n$-esima continua in $A$, indicato con <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>$\mathscr{C}^n(A)$</b></font></mark>, forma un'**algebra di funzioni**:
$$\forall f, g \in \mathscr{C}^n(A), \; \forall \lambda \in \mathbb{R} : \quad f + g, \; \lambda f, \; f \cdot g \in \mathscr{C}^n(A)$$

---

## 3. Introduzione alle Funzioni Convesse: da Cauchy a Jensen

### Media Geometrica e Disuguaglianza Geometrico-Aritmetica (G-A)
Il percorso storico verso la convessità nasce dal confronto tra medie, illustrato dal **Problema 3.1 (Interesse composto)**: con un tasso del $10\%$ il primo anno ($q_1 = 0.1$) e del $40\%$ il secondo anno ($q_2 = 0.4$), il tasso annuo medio equivalente $q$ soddisfa $(1 + q)^2 = (1 + q_1)(1 + q_2)$, da cui $1 + q = \sqrt{1.1 \cdot 1.4} \approx 1.24$ e quindi $q \approx 0.24 < 0.25 = \frac{q_1 + q_2}{2}$.

In generale, la <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>media geometrica</b></font></mark> di $n$ numeri positivi $a_1, \dots, a_n > 0$ è $\sqrt[n]{a_1 \cdot a_2 \cdots a_n}$. Nel suo *Cours d'Analyse* (1821), Cauchy dimostra la celebre <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>disuguaglianza geometrico-aritmetica (G-A)</b></font></mark>:
$$\sqrt[n]{a_1 \cdot a_2 \cdots a_n} \le \frac{a_1 + \cdots + a_n}{n}$$
dove l'uguaglianza vale se e solo se $a_1 = a_2 = \cdots = a_n$.

| Prospettiva | Risultato e Applicazione |
| :--- | :--- |
| **Caso $n = 2$ (Algebrico)** | $0 \le (\sqrt{a_1} - \sqrt{a_2})^2 = a_1 + a_2 - 2\sqrt{a_1 a_2} \implies \sqrt{a_1 a_2} \le \frac{a_1 + a_2}{2}$ (uguaglianza sse $a_1 = a_2$). |
| **Caso $n = 2$ (Geometrico, Es. 3.2)** | In una semicirconferenza di diametro $a + b$, l'altezza $c$ soddisfa $a : c = c : b$ (**medio proporzionale**), quindi $c = \sqrt{ab} \le r = \frac{a + b}{2}$. |
| **Ottimizzazione senza derivate (Es. 3.3)** | Per il cilindro di volume $V = \pi r^2 h$ e superficie $S = \pi r h + \pi r h + 2\pi r^2$, la (G-A) con $n = 3$ dà $\sqrt[3]{2\pi V^2} \le \frac{S}{3}$, con minimo esatto quando $\pi r h = 2\pi r^2 \iff h = 2r$ (stesso risultato ottenuto col calcolo differenziale nella Lezione 31). |

### La Generalizzazione di Jensen (1906)
Prendendo il logaritmo con segno opposto nella (G-A) per $n = 2$, si ottiene per $f(x) = -\log x$:
$$-\log\left(\frac{a_1 + a_2}{2}\right) \le -\frac{1}{2}\log a_1 - \frac{1}{2}\log a_2$$
Nel 1906 Johan Jensen astrasse questa proprietà definendo <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>convesse</b></font></mark> le funzioni $f: I \to \mathbb{R}$ che verificano la disuguaglianza al punto medio:
$$f\left(\frac{a_1 + a_2}{2}\right) \le \frac{1}{2}f(a_1) + \frac{1}{2}f(a_2) \qquad \forall a_1, a_2 \in I$$

Con la stessa tecnica di <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>induzione in avanti e all'indietro</b></font></mark> di Cauchy (prima per $n = 2^k$, poi scendendo da $m = 2^k > n$ a un qualunque $n \in \mathbb{N}^*$ completando la sequenza con $m - n$ copie della media), Jensen dimostrò la generalizzazione a $n$ punti:
$$f\left(\frac{a_1 + \cdots + a_n}{n}\right) \le \frac{f(a_1) + \cdots + f(a_n)}{n}$$

Infine, **assumendo $f$ continua su $I$**, la disuguaglianza si estende dalle medie razionali ($r_1 = \frac{m_1}{n}, r_2 = \frac{m_2}{n}$ con $m_1 + m_2 = n$) a tutte le **medie pesate reali** tramite la densità di $\mathbb{Q}$ in $\mathbb{R}$ e il teorema di prolungamento delle disuguaglianze:
$$\forall t_1, t_2 \in [0, 1] \text{ con } t_1 + t_2 = 1 : \qquad f(t_1 a_1 + t_2 a_2) \le t_1 f(a_1) + t_2 f(a_2)$$
Geometricamente, il segmento (corda) che congiunge due punti qualsiasi $(a_1, f(a_1))$ e $(a_2, f(a_2))$ sta sempre al di sopra del grafico di $f$.

---

## 4. Complementi: Distanza Punto-Retta nel Piano Euclideo

Per giustificare rigorosamente la formula dell'Osservazione 1.2(i), la lezione presenta due dimostrazioni indipendenti della formula della distanza tra un punto $P_0 = (x_0, y_0)$ e una retta $r: ax + by + c = 0$:
$$\operatorname{dist}(P_0, r) = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}$$

- **Via geometrica:** esclusi i casi immediati $P_0 \in r$, $a = 0$ e $b = 0$, si sfrutta la relazione del triangolo rettangolo tra i cateti $\ell_1, \ell_2$ e l'altezza $h$ relativa all'ipotenusa:
$$\frac{1}{h} = \sqrt{\frac{1}{\ell_1^2} + \frac{1}{\ell_2^2}}$$
  Intersecando $r$ con le parallele agli assi per $P_0$, si trovano i segmenti $\ell_1 = \frac{|ax_0 + by_0 + c|}{|a|}$ e $\ell_2 = \frac{|ax_0 + by_0 + c|}{|b|}$, la cui sostituzione restituisce immediatamente la formula.
- **Via analitica:** si interseca $r$ con la perpendicolare $s: b(x - x_0) - a(y - y_0) = 0$ riscrivendo $r$ come $a(x - x_0) + b(y - y_0) = -(ax_0 + by_0 + c)$; elevando al quadrato entrambe le equazioni e sommandole membro a membro i doppi prodotti si cancellano, ottenendo $(a^2 + b^2)[(x - x_0)^2 + (y - y_0)^2] = (ax_0 + by_0 + c)^2$.

Tutte le dimostrazioni formali (Proposizione 1.3, G-A, induzione di Cauchy-Jensen, medie pesate e distanza punto-retta) sono raccolte integralmente in [[Dimostrazioni]], mentre l'elenco sistematico degli enunciati è consolidato in [[Assiomi, proposizioni ecc...]].
