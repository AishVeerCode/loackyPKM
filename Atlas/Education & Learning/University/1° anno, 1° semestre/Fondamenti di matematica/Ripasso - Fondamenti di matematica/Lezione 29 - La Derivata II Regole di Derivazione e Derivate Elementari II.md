---
status: permanent
type: lecture
area: education
related: ["[[Lezione 28 - La Derivata I Definizione Proprieta e Derivate Elementari I]]", "[[Lezione 30 - Teoremi di Fermat Rolle e Lagrange e Accrescimenti Finiti]]", "[[Dimostrazioni]]", "[[Assiomi, proposizioni ecc...]]", "[[University]]"]
aliases: ["Lezione 29", "Fondamenti di Matematica Lezione 29", "La Derivata parte II", "Lezione 29 - La Derivata II Regole di Derivazione e Derivate Elementari II"]
source: "Lezione 29.pdf"
title: "Lezione 29 - La Derivata (Parte II): Regole di Derivazione e Derivate Elementari II"
date: '2026-11-18'
updated: '2026-11-24T09:45'
tags: [education/university, education/matematica, education/lecture]
summary: "Algebra delle derivate (linearità, regola di Leibniz del prodotto, derivata del quoziente), regola della catena per funzioni composte, teorema e corollario di derivazione delle funzioni inverse, e completamento della tabella delle derivate elementari (tangente, cotangente, funzioni iperboliche, radice n-esima e funzioni trigonometriche inverse)."
---
[[Home MOC|Home]] / [[Education & Learning]] / [[University]] / [[Lezione 29 - La Derivata II Regole di Derivazione e Derivate Elementari II]]

# Lezione 29 - La Derivata (Parte II): Regole di Derivazione e Derivate Elementari II

## Sintesi Esecutiva
Questa ventinovesima lezione (Sapienza Università di Roma — a cura del prof. S. Salzo, 18 Novembre 2026) sviluppa il calcolo operativo delle derivate attraverso i teoremi fondamentali sulle operazioni tra funzioni. Viene dimostrato il teorema sull'<mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>algebra delle derivate</b></font></mark> (linearità dell'operatore derivata, regola del prodotto e del quoziente), evidenziando come l'insieme $\mathcal{D}(I)$ delle funzioni derivabili su un intervallo formi uno <mark style="background:rgba(181, 113, 255, 0.36)"><font color="#9a54c1"><b>spazio vettoriale</b></font></mark>. Seguono i due pilastri del calcolo differenziale operativo: il <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>teorema di derivazione delle funzioni composte (regola della catena)</b></font></mark>, provato tramite il prolungamento continuo del rapporto incrementale, e il <mark style="background:rgba(255, 193, 69, 0.32)"><font color="#cc8800"><b>teorema di derivazione delle funzioni inverse</b></font></mark> con il relativo corollario su intervalli. Nella seconda parte, applicando queste regole, si completa il repertorio delle derivate elementari: $\tan x$, $\cot x$, funzioni iperboliche ($\sinh x$, $\cosh x$, $\tanh x$), radice $n$-esima $\sqrt[n]{x}$ e funzioni trigonometriche inverse ($\arcsin x$, $\arccos x$, $\arctan x$).

---

## 1. Algebra delle Derivate

> [!IMPORTANT] Teorema 1.1 (Algebra delle Derivate)
> Sia $A \subset \mathbb{R}$, $x_0 \in A$ punto di accumulazione per $A$, e siano $f, g: A \to \mathbb{R}$ derivabili in $x_0$. Allora:
> - **(i) Linearità:** per ogni $\alpha, \beta \in \mathbb{R}$, $\alpha f + \beta g$ è derivabile in $x_0$ e:
> $$(\alpha f + \beta g)'(x_0) = \alpha f'(x_0) + \beta g'(x_0)$$
> - **(ii) Prodotto:** $fg$ è derivabile in $x_0$ e:
> $$(fg)'(x_0) = f'(x_0)g(x_0) + f(x_0)g'(x_0)$$
> - **(iii) Quoziente:** se $g(x) \neq 0$ per ogni $x \in A$, allora $f/g$ è derivabile in $x_0$ e:
> $$\left(\frac{f}{g}\right)'(x_0) = \frac{f'(x_0)g(x_0) - f(x_0)g'(x_0)}{[g(x_0)]^2}$$

### Struttura Algebrica e Applicazioni
- **Struttura di spazio vettoriale (Osservazione 1.2):** Indicato con $\mathcal{D}(I)$ l'insieme delle funzioni derivabili su un intervallo $I$, $\mathcal{D}(I)$ è uno spazio vettoriale reale e l'operatore $D: \mathcal{D}(I) \to \mathbb{R}^I$ è un'applicazione lineare: $D(\alpha f + \beta g) = \alpha Df + \beta Dg$.
- **Estensione delle potenze (Esempio 1.3):** La regola del prodotto permette una prova induttiva immediata di $Dx^n = n x^{n-1}$ per $n \in \mathbb{N}^*$, mentre la regola del quoziente (con $f \equiv 1$) estende la formula agli esponenti interi negativi: $Dx^{-n} = (-n)x^{-n-1}$.

---

## 2. Derivazione delle Funzioni Composte (Regola della Catena)

> [!IMPORTANT] Teorema 1.4 (Derivazione delle Funzioni Composte)
> Siano $f: A \to \mathbb{R}$ e $g: B \to \mathbb{R}$ tali che $f(A) \subset B$. Supponiamo che:
> - $x_0 \in A$ sia di accumulazione per $A$ e $f$ sia derivabile in $x_0$;
> - $f(x_0)$ sia di accumulazione per $B$ e $g$ sia derivabile in $f(x_0)$.
>
> Allora la funzione composta $g \circ f: A \to \mathbb{R}$ è derivabile in $x_0$ e risulta:
> $$(g \circ f)'(x_0) = g'(f(x_0)) f'(x_0)$$

### Notazioni Operative (Osservazione 1.5)
- **Lettura concettuale:** derivata della funzione esterna valutata nella funzione interna, moltiplicata per la derivata della funzione interna.
- **Notazione di Eulero:** $D\big[g(y)\big|_{y = f(x)}\big] = [Dg(y)]\big|_{y = f(x)} Df(x)$.
- **Notazione di Leibniz:** posto $y = f(x)$ e $w = g(y)$, la formula assume la forma mnemonica:
$$\frac{dw}{dx} = \frac{dw}{dy} \frac{dy}{dx}$$

*Esempi notevoli (Esempio 1.6):*
- $D(\sin^2 x) = 2 \sin x \cos x$.
- $D(a^{\cos x}) = -(\log a)\, a^{\cos x} \sin x$.
- $D\big(e^{x^2}\big) = 2x e^{x^2}$.

---

## 3. Derivazione delle Funzioni Inverse

```mermaid
flowchart TD
    F["f: I -> R continua e iniettiva su intervallo I"] --> Inv["g = f^(-1) automaticamente continua su f(I)"]
    F --> DerF["f derivabile in x0 con f'(x0) != 0"]
    Inv & DerF ==> Cor["Corollario 1.8: g derivabile in y0 = f(x0)"]
    Cor --> Form["g'(y0) = 1 / f'(x0) = 1 / f'(g(y0))"]
```

> [!IMPORTANT] Teorema 1.7 (Derivazione delle Funzioni Inverse)
> Sia $f: A \to \mathbb{R}$ iniettiva, $x_0 \in A$ punto di accumulazione per $A$, e $g = f^{-1}: f(A) \to \mathbb{R}$ la sua inversa. Supponiamo che:
> - $f$ sia derivabile in $x_0$ e $f'(x_0) \neq 0$;
> - $g$ sia continua in $y_0 = f(x_0)$.
>
> Allora $g$ è derivabile in $y_0$ e risulta:
> $$g'(y_0) = \frac{1}{f'(x_0)} = \frac{1}{f'(g(y_0))}$$

> [!IMPORTANT] Corollario 1.8 (Funzioni Inverse su Intervalli)
> Sia $I \subset \mathbb{R}$ un intervallo e $f: I \to \mathbb{R}$ continua e iniettiva su $I$. Se $f$ è derivabile in $x_0 \in I$ con $f'(x_0) \neq 0$, allora $g = f^{-1}: f(I) \to \mathbb{R}$ è derivabile in $y_0 = f(x_0)$ e:
> $$g'(y_0) = \frac{1}{f'(x_0)}$$

In notazione di Leibniz, posto $y = f(x)$ e $x = g(y)$, la formula si esprime come $\frac{dx}{dy} = \frac{1}{dy/dx}$.

> [!TIP] Applicazione Senza Espressione Esplicita dell'Inversa (Esempio 1.10)
> Per $f(x) = x^3 + e^x$, non è possibile scrivere $g = f^{-1}$ in forma elementare chiusa, ma poiché $f$ è strettamente crescente su $\mathbb{R}$ con immagine $\mathbb{R}$ e $f'(x) = 3x^2 + e^x > 0$, il Corollario 1.8 garantisce che $g$ è derivabile ovunque. Ad esempio, da $f(1) = 1 + e$ segue $g(1 + e) = 1$ e quindi:
> $$g'(1 + e) = \frac{1}{f'(1)} = \frac{1}{3 + e}$$

---

## 4. Derivate delle Funzioni Elementari (Parte II)

Applicando quoziente, regola della catena e derivata della funzione inversa si completa il quadro delle derivate fondamentali (tutte dimostrate in [[Dimostrazioni]]):

| # | Funzione $f(x)$ | Derivata $f'(x)$ | Dominio di Derivabilità | Regola Utilizzata |
| :---: | :---: | :---: | :---: | :--- |
| **7a** | $\tan x$ | $\frac{1}{\cos^2 x} = 1 + \tan^2 x$ | $\mathbb{R} \setminus \left\{\frac{\pi}{2} + k\pi \mid k \in \mathbb{Z}\right\}$ | Quoziente $\frac{\sin x}{\cos x}$ |
| **7b** | $\cot x$ | $-\frac{1}{\sin^2 x}$ | $\mathbb{R} \setminus \{k\pi \mid k \in \mathbb{Z}\}$ | Quoziente $\frac{\cos x}{\sin x}$ |
| **8a** | $\sinh x$ | $\cosh x$ | $\mathbb{R}$ | Linearità + catena su $\frac{e^x - e^{-x}}{2}$ |
| **8b** | $\cosh x$ | $\sinh x$ | $\mathbb{R}$ | Linearità + catena su $\frac{e^x + e^{-x}}{2}$ |
| **9** | $\tanh x$ | $\frac{1}{\cosh^2 x} = 1 - \tanh^2 x$ | $\mathbb{R}$ | Quoziente + $\cosh^2 x - \sinh^2 x = 1$ |
| **10** | $\sqrt[n]{x}$ ($n \in \mathbb{N}^*$) | $\frac{1}{n \sqrt[n]{x^{n-1}}} = \frac{1}{n} x^{\frac{1}{n} - 1}$ | $\mathbb{R}_+^*$ | Inversa di $p_n(t) = t^n$ |
| **11a** | $\arcsin x$ | $\frac{1}{\sqrt{1 - x^2}}$ | $]-1, 1[$ | Inversa di $\sin\big|_{[-\pi/2, \pi/2]}$ |
| **11b** | $\arccos x$ | $-\frac{1}{\sqrt{1 - x^2}}$ | $]-1, 1[$ | Inversa di $\cos\big|_{[0, \pi]}$ |
| **11c** | $\arctan x$ | $\frac{1}{1 + x^2}$ | $\mathbb{R}$ | Inversa di $\tan\big|_{]-\pi/2, \pi/2[}$ |

*Esempio combinato (Esempio 2.1):* Per $f(x) = \tan(\sqrt{x})$, nei punti $x > 0$ del dominio si ha $f'(x) = \frac{1}{2\sqrt{x}\cos^2(\sqrt{x})}$.
