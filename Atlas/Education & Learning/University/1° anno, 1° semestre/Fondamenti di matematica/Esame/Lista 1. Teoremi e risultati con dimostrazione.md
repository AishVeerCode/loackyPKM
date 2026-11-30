---
corso: Fondamenti di Matematica (Canale I, Ingegneria Informatica e Automatica, Sapienza)
tipo: Lista 1 — Teoremi e risultati con dimostrazione
fonte: FdM Lessons 2025 (Prof. Saverio Salzo), Lista argomenti esame, Appelli e Risposte Appelli 2023-2026
tags:
  - analisi-matematica
  - fondamenti-di-matematica
  - esame
  - dimostrazioni
  - lista-1
---

# Lista 1. Teoremi e risultati con dimostrazione

> [!info] Nota metodologica
> Tutti gli enunciati e le dimostrazioni seguenti seguono fedelmente le convenzioni, la notazione e i metodi dimostrativi di `FdM Lessons 2025.pdf` (Prof. Saverio Salzo) e lo standard di rigore delle soluzioni ufficiali in `Risposte Appelli/`. Ogni richiamo a definizioni o altri teoremi è collegato tramite wikilink.

---

## 1. Sommatorie: $\sum_{k=0}^{n} q^k$ e $\sum_{k=1}^{n} k$

> [!abstract] Enunciato
> **Riferimento:** Lezione 9, Proposizioni 1.2 e 1.3 (`FdM Lessons 2025.pdf`, pp. 76–77).
>
> **A) Somma della successione geometrica (Proposizione 1.2, Lez. 9)**
> - **Ipotesi:** Siano $q \in \mathbb{R}$ e $n \in \mathbb{N}$.
> - **Tesi:**
> $$
> \sum_{k=0}^{n} q^k = \begin{cases}
> n + 1 & \text{se } q = 1, \\[6pt]
> \displaystyle \frac{1 - q^{n+1}}{1 - q} & \text{se } q \neq 1.
> \end{cases}
> $$
>
> **B) Somma dei primi $n$ numeri naturali (Proposizione 1.3, Lez. 9)**
> - **Ipotesi:** Sia $n \in \mathbb{N}^*$ (cioè $n \in \mathbb{N}$ con $n \ge 1$).
> - **Tesi:**
> $$
> \sum_{k=1}^{n} k = \frac{n(n + 1)}{2}.
> $$

### Dimostrazione

#### Parte A — Somma della successione geometrica $\sum_{k=0}^{n} q^k$

Distinguiamo i due casi $q = 1$ e $q \neq 1$:

1. **Caso $q = 1$:** tutti gli $n + 1$ addendi della sommatoria (per $k = 0, 1, \dots, n$) valgono $1^k = 1$, quindi:
$$
\sum_{k=0}^{n} 1^k = \underbrace{1 + 1 + \dots + 1}_{n+1 \text{ termini}} = n + 1.
$$

2. **Caso $q \neq 1$:** utilizzando le proprietà di linearità, traslazione d'indici e scomposizione delle sommatorie (Proposizione 1.1, Lez. 9), moltiplichiamo la somma per $q$:
$$
q \sum_{k=0}^{n} q^k = \sum_{k=0}^{n} q^{k+1} = \sum_{k=1}^{n+1} q^k = \sum_{k=1}^{n} q^k + q^{n+1} = \left(\sum_{k=0}^{n} q^k - 1\right) + q^{n+1}.
$$
Portando $\sum_{k=0}^{n} q^k$ al primo membro e raccogliendo a fattor comune otteniamo:
$$
(1 - q) \sum_{k=0}^{n} q^k = 1 - q^{n+1}.
$$
Poiché per ipotesi $q \neq 1$, si ha $1 - q \neq 0$, dunque è lecito dividere entrambi i membri per $1 - q$:
$$
\sum_{k=0}^{n} q^k = \frac{1 - q^{n+1}}{1 - q}.
$$

*(Formulazione equivalente di Gauss, Lez. 9, p. 76):* posto $s_n := \sum_{k=0}^{n} q^k = 1 + q + q^2 + \dots + q^n$, si scrive $q s_n = q + q^2 + \dots + q^n + q^{n+1}$; sottraendo membro a membro la seconda equazione dalla prima si cancellano tutti i termini intermedi da $q$ a $q^n$, ottenendo $(1 - q) s_n = 1 - q^{n+1}$, da cui, per $q \neq 1$, $s_n = \frac{1 - q^{n+1}}{1 - q}$.

#### Parte B — Somma dei primi $n$ numeri naturali $\sum_{k=1}^{n} k$

Seguendo il metodo di Gauss (Proposizione 1.3, Lez. 9), scriviamo la sommatoria $S := \sum_{k=1}^{n} k$ due volte, prima in ordine crescente e poi in ordine decrescente (per la proprietà di riflessione degli indici):
$$
\begin{aligned}
\sum_{k=1}^{n} k &= 1 + 2 + \dots + (n - 1) + n, \\
\sum_{k=1}^{n} k &= n + (n - 1) + \dots + 2 + 1.
\end{aligned}
$$
Sommando membro a membro e raggruppando per colonne (ogni colonna ha somma $k + (n + 1 - k) = n + 1$, e vi sono esattamente $n$ colonne), otteniamo:
$$
2 \sum_{k=1}^{n} k = \underbrace{(n + 1) + (n + 1) + \dots + (n + 1)}_{n \text{ volte}} = n(n + 1).
$$
Dividendo entrambi i membri per $2$ si ottiene la tesi:
$$
\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> - **Errore classico da evitare nella Parte A:** non dimenticare di **distinguere esplicitamente** il caso $q = 1$ prima di dividere per $1 - q$ (altrimenti si divide per zero!). Inoltre, ricordare che la somma parte da $k = 0$ e ha **$n + 1$ termini** (non $n$), quindi per $q = 1$ vale $n + 1$ (mentre per $k = 0$ e $q = 0$ vale la convenzione $0^0 = 1$, per cui $\sum_{k=0}^n 0^k = 1 = \frac{1 - 0^{n+1}}{1 - 0}$).
> - **Collegamento d'esame diretto:** la dimostrazione della Parte A è esattamente la **Domanda (a)** degli appelli sulla serie geometrica (cfr. [[Lista 1. Teoremi e risultati con dimostrazione#10. Carattere e somma della serie geometrica $\sum_{n=0}^{+\infty} q^n$ al variare di $q$|Teorema 10]]).
> - **Corollario utile (Corollario 1.5, Lez. 9):** dalla Parte B e dalla linearità segue immediatamente la somma dei primi $n$ numeri dispari: $\sum_{k=1}^{n} (2k - 1) = 2\frac{n(n+1)}{2} - n = n^2$.

---

## 2. Ogni successione numerica convergente è limitata

> [!abstract] Enunciato
> **Riferimento:** Lezione 15, Proposizione 2.2 (`FdM Lessons 2025.pdf`, pp. 143–144).
>
> - **Ipotesi:** Sia $(a_n)_{n \in \mathbb{N}}$ una successione di numeri reali **convergente**, ossia esista $\ell \in \mathbb{R}$ tale che $\displaystyle \lim_{n \to +\infty} a_n = \ell$ (cfr. [[Definizioni, concetti e risultati (senza dimostrazione)#13. Limite di una successione reale: $\ell \in \mathbb{R}$ e $\ell = \pm\infty$. Sottosuccessioni e limiti di sottosuccessioni|definizione di successione convergente]]).
> - **Tesi:** La successione $(a_n)_{n \in \mathbb{N}}$ è **limitata**, ossia esiste $C > 0$ (o $C \in \mathbb{R}_+$) tale che:
> $$
> \forall n \in \mathbb{N} : |a_n| \le C.
> $$

### Dimostrazione

Per ipotesi $\lim_{n \to +\infty} a_n = \ell \in \mathbb{R}$. Dalla definizione di limite finito di successione:
$$
\forall \varepsilon > 0,\ \exists \nu \in \mathbb{N} \text{ tale che } \forall n \in \mathbb{N},\ n > \nu \implies |a_n - \ell| < \varepsilon.
$$
Applichiamo tale definizione scegliendo il valore particolare $\varepsilon = 1 > 0$: esiste dunque un indice $\nu \in \mathbb{N}$ tale che:
$$
\forall n \in \mathbb{N},\ n > \nu : |a_n - \ell| < 1.
$$
Aggiungendo e sottraendo $\ell$ all'interno del valore assoluto e applicando la disuguaglianza triangolare ($|x + y| \le |x| + |y|$), per ogni intero $n > \nu$ otteniamo:
$$
|a_n| = |(a_n - \ell) + \ell| \le |a_n - \ell| + |\ell| < 1 + |\ell|.
$$
Abbiamo così controllato tutti gli infiniti termini della successione con indice $n > \nu$. I termini restanti ($|a_0|, |a_1|, \dots, |a_\nu|$) sono in **numero finito** ($\nu + 1$ termini), dunque l'insieme finito:
$$
\big\{|a_0|, |a_1|, \dots, |a_\nu|, 1 + |\ell|\big\} \subset \mathbb{R}_+
$$
ammette certamente massimo. Poniamo allora:
$$
C := \max\big\{|a_0|, |a_1|, \dots, |a_\nu|, 1 + |\ell|\big\} \in \mathbb{R}_+^*.
$$
Verifichiamo che $|a_n| \le C$ per ogni $n \in \mathbb{N}$, distinguendo i due casi possibili:
- se $n \le \nu$, allora $|a_n|$ è uno degli elementi dell'insieme di cui $C$ è il massimo, quindi $|a_n| \le C$;
- se $n > \nu$, allora per la stima ricavata sopra vale $|a_n| < 1 + |\ell| \le C$.

In entrambi i casi si ha $\forall n \in \mathbb{N} : |a_n| \le C$, dunque la successione $(a_n)_{n \in \mathbb{N}}$ è limitata. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> È una delle domande **più frequenti** negli appelli (`Domanda 1.1` / `3.2`, 3+9+2 punti: Appelli 07.02.2023 A, 22.01.2024 B, 04.11.2024, 13.02.2025, 03.06.2025, 19.01.2026).
> - **Dettaglio fondamentale da non saltare:** non dimenticare i primi $\nu + 1$ termini $|a_0|, \dots, |a_\nu|$! Scrivere solo $|a_n| < 1 + |\ell|$ vale solo per $n > \nu$, non per ogni $n \in \mathbb{N}$: il passaggio $C = \max\{|a_0|, \dots, |a_\nu|, 1 + |\ell|\}$ è il cuore della prova.
> - **Domande opzionali ricorrenti negli appelli:**
>   1. *Vale il viceversa?* **No!** Controesempio standard (Appello 04.11.2024): $a_n = (-1)^n$ è limitata ($|(-1)^n| = 1 \le 1$), ma **non è convergente** (è irregolare/oscillante); tuttavia ammette estratte convergenti (per il [[Definizioni, concetti e risultati (senza dimostrazione)#20. Insiemi compatti. Teorema di Bolzano-Weierstrass sulle successioni limitate e teorema di Heine-Borel|Teorema di Bolzano-Weierstrass]]), ad esempio $a_{2k} = 1 \to 1$ e $a_{2k+1} = -1 \to -1$.
>   2. *Se una successione diverge a $+\infty$, si può estrarre una sottosuccessione limitata?* (Appello 19.01.2026): **No!** Perché ogni estratta di una successione divergente a $+\infty$ diverge anch'essa a $+\infty$ ([[Definizioni, concetti e risultati (senza dimostrazione)#13. Limite di una successione reale: $\ell \in \mathbb{R}$ e $\ell = \pm\infty$. Sottosuccessioni e limiti di sottosuccessioni|Proposizione 3.3, Lez. 15]]), e una successione divergente a $+\infty$ non è limitata superiormente (Proposizione 2.3, Lez. 15).

---

## 3. Teorema della permanenza delle disuguaglianze

> [!abstract] Enunciato
> **Riferimento:** Lezione 16, Teorema 3.1 (`FdM Lessons 2025.pdf`, p. 155).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $x_0 \in \overline{\mathbb{R}}$ un [[Definizioni, concetti e risultati (senza dimostrazione)#11. Punti di aderenza e punti di accumulazione. Chiusura di un insieme e insiemi chiusi|punto di accumulazione]] per $A$ in $\overline{\mathbb{R}}$, e $f, g : A \to \mathbb{R}$ due funzioni tali che esistano (in $\overline{\mathbb{R}}$):
> $$
> \lim_{x \to x_0} f(x) = \ell \in \overline{\mathbb{R}}, \qquad \lim_{x \to x_0} g(x) = m \in \overline{\mathbb{R}},
> $$
>   con la disuguaglianza stretta $\ell > m$.
> - **Tesi:** Esiste un intorno $U$ di $x_0$ in $\overline{\mathbb{R}}$ tale che:
> $$
> \forall x \in A \cap U_{x_0} : f(x) > g(x) \qquad \big(\text{cioè } f(x) > g(x) \text{ in un intorno di } x_0\big).
> $$

### Dimostrazione

Poiché $\ell, m \in \overline{\mathbb{R}}$ soddisfano la disuguaglianza stretta $\ell > m$, possiamo scegliere due intorni $V_1$ di $\ell$ e $V_2$ di $m$ in $\overline{\mathbb{R}}$ che siano **disgiunti e separati** nel senso $V_1 \ge V_2$ (anzi strettamente separati), cioè tali che:
$$
V_1 \cap V_2 = \emptyset \qquad \text{e} \qquad \forall y_1 \in V_1,\ \forall y_2 \in V_2 : y_1 > y_2.
$$
*(Esplicitamente: se $\ell, m \in \mathbb{R}$, posto $c = \frac{\ell + m}{2}$ si scelgono $V_1 = ]c, +\infty[$ e $V_2 = ]-\infty, c[$ oppure $V_1 = ]\ell - r, \ell + r[$ e $V_2 = ]m - r, m + r[$ con $r = \frac{\ell - m}{2} > 0$; se $\ell = +\infty$ e $m \in \mathbb{R}$, $V_1 = ]m + 1, +\infty]$ e $V_2 = ]m - 1, m + 1[$; se $\ell \in \mathbb{R}$ e $m = -\infty$, $V_1 = ]\ell - 1, \ell + 1[$ e $V_2 = [-\infty, \ell - 1[$; se $\ell = +\infty$ e $m = -\infty$, $V_1 = ]0, +\infty]$ e $V_2 = [-\infty, 0[$.)*

Ora, dall'ipotesi $\lim_{x \to x_0} f(x) = \ell$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#12. Definizione di limite: generale (con intorni) e particolare per i vari casi che $x_0$ e $\ell$ siano finiti o $\pm\infty$. Limite di una restrizione di una funzione e criterio per provare che un limite non esiste. Limite destro e limite sinistro|definizione generale di limite]], esiste un intorno $U_1$ di $x_0$ in $\overline{\mathbb{R}}$ tale che:
$$
\forall x \in A \cap (U_1)_{x_0} : f(x) \in V_1.
$$
Dall'ipotesi $\lim_{x \to x_0} g(x) = m$, per la stessa definizione generale di limite esiste un intorno $U_2$ di $x_0$ in $\overline{\mathbb{R}}$ tale che:
$$
\forall x \in A \cap (U_2)_{x_0} : g(x) \in V_2.
$$
Consideriamo l'intersezione $U := U_1 \cap U_2$, che è anch'essa un intorno di $x_0$ in $\overline{\mathbb{R}}$. Per ogni $x \in A \cap U_{x_0}$ valgono **simultaneamente** $f(x) \in V_1$ e $g(x) \in V_2$. Per la scelta fatta degli intorni $V_1$ e $V_2$, ne discende:
$$
\forall x \in A \cap U_{x_0} : f(x) > g(x),
$$
cioè $f(x) > g(x)$ in un intorno di $x_0$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Ipotesi critica:** la disuguaglianza tra i limiti deve essere **stretta** ($\ell > m$)! Per l'Osservazione 3.2 (Lez. 16), $\ell \ge m \not\Rightarrow f(x) \ge g(x)$ in un intorno di $x_0$ (controesempio del corso: $f(x) = x$, $g(x) = -x$, $x_0 = 0$, dove $\ell = m = 0$ ma $f(x) - g(x) = 2x$ cambia segno in ogni intorno di $0$).
> - **Corollari immediati (Lez. 16):**
>   - *Corollario 3.3 ($g \equiv \lambda \in \mathbb{R}$):* $\ell > \lambda$ (risp. $\ell < \lambda$) $\implies f(x) > \lambda$ (risp. $f(x) < \lambda$) in un intorno di $x_0$.
>   - *Corollario 3.4 (Teorema della permanenza del segno, $\lambda = 0$):* $\ell > 0$ (risp. $\ell < 0$) $\implies f(x) > 0$ (risp. $f(x) < 0$) in un intorno di $x_0$.
> - **Versione per successioni (Appello 02.09.2025, `Domanda 1.2a`):** se $a_n \to \ell$, $b_n \to m$ con $\ell > m$, allora $\exists \nu \in \mathbb{N}$ tale che $\forall n > \nu : a_n > b_n$. È il passo chiave nelle dimostrazioni dei criteri della radice e del rapporto per le serie (Lista 2, Teorema 11)!

---

## 4. Teorema del prolungamento delle disuguaglianze

> [!abstract] Enunciato
> **Riferimento:** Lezione 16, Corollario 3.5 (`FdM Lessons 2025.pdf`, p. 156).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $x_0 \in \overline{\mathbb{R}}$ un [[Definizioni, concetti e risultati (senza dimostrazione)#11. Punti di aderenza e punti di accumulazione. Chiusura di un insieme e insiemi chiusi|punto di accumulazione]] per $A$ in $\overline{\mathbb{R}}$, e $f, g : A \to \mathbb{R}$ due funzioni tali che:
>   1. esistano i limiti $\displaystyle \lim_{x \to x_0} f(x) = \ell \in \overline{\mathbb{R}}$ e $\displaystyle \lim_{x \to x_0} g(x) = m \in \overline{\mathbb{R}}$;
>   2. $f(x) \le g(x)$ in un intorno di $x_0$ (cioè esista un intorno $U_1$ di $x_0$ tale che $\forall x \in A \cap (U_1)_{x_0} : f(x) \le g(x)$).
> - **Tesi:**
> $$
> \ell \le m.
> $$

### Dimostrazione

Procediamo **per assurdo**. Supponiamo che la tesi sia falsa, ossia che valga $\ell > m$.

Allora, per il [[Lista 1. Teoremi e risultati con dimostrazione#3. Teorema della permanenza delle disuguaglianze|Teorema della permanenza delle disuguaglianze]] (Teorema 3.1, Lez. 16), esiste un intorno $U_2$ di $x_0$ in $\overline{\mathbb{R}}$ tale che:
$$
\forall x \in A \cap (U_2)_{x_0} : f(x) > g(x).
$$
D'altra parte, per l'ipotesi (2), esiste un intorno $U_1$ di $x_0$ tale che:
$$
\forall x \in A \cap (U_1)_{x_0} : f(x) \le g(x).
$$
Consideriamo l'intersezione $U := U_1 \cap U_2$, che è ancora un intorno di $x_0$ in $\overline{\mathbb{R}}$. Poiché $x_0$ è punto di accumulazione per $A$, l'insieme $A \cap U_{x_0}$ è **non vuoto**; preso un qualunque punto $x \in A \cap U_{x_0}$, si dovrebbero verificare simultaneamente:
$$
f(x) \le g(x) \qquad \text{e} \qquad f(x) > g(x).
$$
Ciò è una contraddizione, poiché nessun numero reale può essere simultaneamente minore o uguale e strettamente maggiore di un altro numero reale. Pertanto l'ipotesi $\ell > m$ è assurda e si conclude che $\ell \le m$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Trabocchetto classico (Osservazione 3.6, Lez. 16):** si prolunga al limite la disuguaglianza larga $\le$, **NON** la disuguaglianza stretta $<$! Anche se $f(x) < g(x)$ in un intorno di $x_0$, al limite si può ottenere l'uguaglianza $\ell = m$. Controesempio del corso: per ogni $x \in ]-1, 1[ \setminus \{0\}$ si ha $x^2 < |x|$, ma $\lim_{x \to 0} x^2 = 0 = \lim_{x \to 0} |x|$ (oppure per successioni: $0 < 1/n$ ma $\lim 1/n = 0$).
> - **Ruolo strategico in Lista 1:** questo corollario viene richiamato direttamente nelle dimostrazioni del [[Lista 1. Teoremi e risultati con dimostrazione#6. Teorema degli zeri di Bolzano e necessità delle ipotesi del teorema|Teorema degli zeri di Bolzano]] ($f(a_n)f(b_n) < 0 \implies f(x_0)^2 \le 0$) e del [[Lista 1. Teoremi e risultati con dimostrazione#13. Teorema sulla regola di Fermat|Teorema di Fermat]] ($f'_-(x_0) \le 0$ e $f'_+(x_0) \ge 0$).

---

## 5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)

> [!abstract] Enunciato
> **Riferimento:** Lezione 16, Teorema 3.7 (`FdM Lessons 2025.pdf`, p. 157).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $x_0 \in \overline{\mathbb{R}}$ un [[Definizioni, concetti e risultati (senza dimostrazione)#11. Punti di aderenza e punti di accumulazione. Chiusura di un insieme e insiemi chiusi|punto di accumulazione]] per $A$ in $\overline{\mathbb{R}}$, e $f, g, h : A \to \mathbb{R}$ tre funzioni tali che:
>   1. $f(x) \le g(x) \le h(x)$ in un intorno di $x_0$ (cioè esiste un intorno $U_0$ di $x_0$ tale che $\forall x \in A \cap (U_0)_{x_0} : f(x) \le g(x) \le h(x)$);
>   2. $\displaystyle \lim_{x \to x_0} f(x) = \ell$ e $\displaystyle \lim_{x \to x_0} h(x) = \ell$, con $\ell \in \overline{\mathbb{R}}$.
> - **Tesi:** Esiste il limite di $g(x)$ per $x \to x_0$ e vale:
> $$
> \lim_{x \to x_0} g(x) = \ell.
> $$

### Dimostrazione

Per provare che $\lim_{x \to x_0} g(x) = \ell$ secondo la [[Definizioni, concetti e risultati (senza dimostrazione)#12. Definizione di limite: generale (con intorni) e particolare per i vari casi che $x_0$ e $\ell$ siano finiti o $\pm\infty$. Limite di una restrizione di una funzione e criterio per provare che un limite non esiste. Limite destro e limite sinistro|definizione generale di limite]], fissiamo un arbitrario intorno $V$ di $\ell$ in $\overline{\mathbb{R}}$: dobbiamo dimostrare che esiste un intorno $U$ di $x_0$ tale che $\forall x \in A \cap U_{x_0} : g(x) \in V$.

Osserviamo preliminarmente che ogni intorno $V$ di $\ell$ in $\overline{\mathbb{R}}$ (della forma $]\ell - \varepsilon, \ell + \varepsilon[$ se $\ell \in \mathbb{R}$, $]\beta, +\infty]$ se $\ell = +\infty$, $[-\infty, \alpha[$ se $\ell = -\infty$) è un **intervallo** di $\overline{\mathbb{R}}$, e pertanto gode della proprietà di convessità:
$$
\forall y_1, y_2 \in V \text{ con } y_1 \le y_2 \implies [y_1, y_2] \subset V. \tag{$\star$}
$$

Sfruttiamo ora le ipotesi:
- Dall'ipotesi (2), poiché $\lim_{x \to x_0} f(x) = \ell$, esiste un intorno $U_1$ di $x_0$ tale che $\forall x \in A \cap (U_1)_{x_0} : f(x) \in V$.
- Sempre dall'ipotesi (2), poiché $\lim_{x \to x_0} h(x) = \ell$, esiste un intorno $U_2$ di $x_0$ tale che $\forall x \in A \cap (U_2)_{x_0} : h(x) \in V$.
- Dall'ipotesi (1), esiste un intorno $U_0$ di $x_0$ tale che $\forall x \in A \cap (U_0)_{x_0} : f(x) \le g(x) \le h(x)$.

Definiamo $U := U_0 \cap U_1 \cap U_2$, che è ancora un intorno di $x_0$ in $\overline{\mathbb{R}}$. Per ogni $x \in A \cap U_{x_0}$ valgono **simultaneamente** tutte e tre le condizioni:
$$
\begin{cases}
f(x) \in V, \\
h(x) \in V, \\
f(x) \le g(x) \le h(x).
\end{cases}
$$
Dalla proprietà $(\star)$ segue immediatamente che $g(x) \in [f(x), h(x)] \subset V$ per ogni $x \in A \cap U_{x_0}$. Data l'arbitrarietà dell'intorno $V$ di $\ell$, resta dimostrato che $\lim_{x \to x_0} g(x) = \ell$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> Chiesto negli Appelli **07.02.2023 B (`Domanda 1.1`)** e **01.09.2023 (`Domanda 1.1`)**!
> - **Punto di forza della dimostrazione con intorni:** la dimostrazione sopra vale **simultaneamente** per tutti i casi ($x_0$ finito o $\pm\infty$, $\ell$ finito o $\pm\infty$), senza dover riscrivere la prova con $\varepsilon, \delta$ caso per caso!
> - **Casi speciali (Osservazione 3.8 e Corollario 3.9, Lez. 16):**
>   - Se $\ell = +\infty$, basta un solo carabiniere dal basso: $f(x) \le g(x)$ in un intorno di $x_0$ e $f(x) \to +\infty \implies g(x) \to +\infty$.
>   - Se $\ell = -\infty$, basta un solo carabiniere dall'alto: $g(x) \le h(x)$ in un intorno di $x_0$ e $h(x) \to -\infty \implies g(x) \to -\infty$.
>   - Se $|f(x)| \le g(x)$ in un intorno di $x_0$ e $g(x) \to 0$, allora $-g(x) \le f(x) \le g(x) \implies f(x) \to 0$.
> - **Domanda opzionale d'esame (Appello 07.02.2023 B, 3 punti):** *Usando il Teorema dei carabinieri, dimostrare che $\lim_{x \to 0} \operatorname{sen} x = 0$.* Dalla geometria della circonferenza goniometrica vale $|\operatorname{sen} x| \le |x|$ per ogni $x \in \mathbb{R}$, cioè $-|x| \le \operatorname{sen} x \le |x|$. Poiché $\lim_{x \to 0} (-|x|) = 0 = \lim_{x \to 0} |x|$, per il Teorema dei carabinieri si conclude $\lim_{x \to 0} \operatorname{sen} x = 0$.

---

## 6. Teorema degli zeri di Bolzano e necessità delle ipotesi del teorema

> [!abstract] Enunciato
> **Riferimento:** Lezione 21, Teorema 3.1 e Osservazione 3.3 (`FdM Lessons 2025.pdf`, pp. 216–219).
>
> - **Ipotesi:** Siano $I \subset \mathbb{R}$ un **intervallo**, $f : I \to \mathbb{R}$ una funzione **continua** su $I$, e $a, b \in I$ con $a < b$ tali che:
> $$
> f(a)\,f(b) < 0 \qquad \big(\text{cioè } f(a) \text{ e } f(b) \text{ hanno segni discordi}\big).
> $$
> - **Tesi:** Esiste almeno un punto $x_0 \in ]a, b[$ tale che:
> $$
> f(x_0) = 0.
> $$

### Dimostrazione

Utilizziamo il **metodo di bisezione** per costruire iterativamente una successione di intervalli chiusi e limitati $(I_n)_{n \in \mathbb{N}}$, ciascuno contenuto nel precedente e di ampiezza dimezzata a ogni passo.

Poniamo al passo $0$:
$$
I_0 := [a_0, b_0] \qquad \text{con } a_0 := a,\ b_0 := b.
$$
Per ipotesi si ha $f(a_0)\,f(b_0) < 0$. Consideriamo il punto medio $c_0 := \frac{a_0 + b_0}{2} \in ]a_0, b_0[$:
- se $f(c_0) = 0$, abbiamo terminato (ponendo $x_0 = c_0 \in ]a, b[$);
- se $f(c_0) \neq 0$, poiché $f(a_0)$ e $f(b_0)$ hanno segni opposti, $f(c_0)$ avrà segno opposto esattamente a uno dei due. Scegliamo come $I_1 = [a_1, b_1]$ la metà di $I_0$ agli estremi della quale $f$ assume valori discordi:
$$
I_1 = [a_1, b_1] := \begin{cases}
[a_0, c_0] & \text{se } f(a_0)\,f(c_0) < 0, \\
[c_0, b_0] & \text{se } f(c_0)\,f(b_0) < 0.
\end{cases}
$$

Procedendo induttivamente, al passo $n$-esimo, dato $I_n = [a_n, b_n] \subset [a, b]$ con $f(a_n)\,f(b_n) < 0$, consideriamo il punto medio $c_n := \frac{a_n + b_n}{2}$:
- se $f(c_n) = 0$, il procedimento si arresta e $x_0 := c_n \in ]a, b[$ è lo zero cercato;
- se $f(c_n) \neq 0$, definiamo:
$$
I_{n+1} = [a_{n+1}, b_{n+1}] := \begin{cases}
[a_n, c_n] & \text{se } f(a_n)\,f(c_n) < 0, \\
[c_n, b_n] & \text{se } f(c_n)\,f(b_n) < 0.
\end{cases}
$$

Se il procedimento si arresta in un numero finito di passi, la tesi è già dimostrata. Supponiamo quindi che continui indefinitamente: otteniamo così una successione di intervalli $I_n = [a_n, b_n]$ tali che, per ogni $n \in \mathbb{N}$:
$$
\begin{cases}
a = a_0 \le a_n \le a_{n+1} \le b_{n+1} \le b_n \le b_0 = b & \text{(intervalli inscatolati)}, \\[4pt]
b_{n+1} - a_{n+1} = \dfrac{b_n - a_n}{2} & \text{(ampiezza dimezzata)}, \\[6pt]
f(a_n)\,f(b_n) < 0 & \text{(segni discordi agli estremi)}.
\end{cases}
$$

1. **Convergenza di $(a_n)$ e $(b_n)$:** dalla prima proprietà segue che $(a_n)_{n \in \mathbb{N}}$ è **crescente** e limitata superiormente (da $b$), mentre $(b_n)_{n \in \mathbb{N}}$ è **decrescente** e limitata inferiormente (da $a$). Per il [[Definizioni, concetti e risultati (senza dimostrazione)#15. Limiti di funzioni e successioni monotone e numero di Nepero|teorema sui limiti delle successioni monotone]] (che si fonda sull'[[Definizioni, concetti e risultati (senza dimostrazione)#4. Forme equivalenti dell'assioma di completezza di $\mathbb{R}$ e proprietà di Archimede|assioma di completezza di $\mathbb{R}$]]), entrambe le successioni convergono a limiti finiti in $[a, b]$:
$$
\lim_{n \to +\infty} a_n = x_0 := \sup_{n \in \mathbb{N}} a_n \in [a, b], \qquad \lim_{n \to +\infty} b_n = x_1 := \inf_{n \in \mathbb{N}} b_n \in [a, b].
$$
2. **Coincidenza dei due limiti:** iterando la seconda relazione si ottiene per ogni $n \in \mathbb{N}$:
$$
b_n - a_n = \frac{b_{n-1} - a_{n-1}}{2} = \dots = \frac{b - a}{2^n} \xrightarrow[n \to +\infty]{} 0.
$$
   D'altra parte, per la linearità del limite di successioni, $b_n - a_n \to x_1 - x_0$. Per l'unicità del limite si deduce $x_1 - x_0 = 0$, cioè $x_0 = x_1$: entrambe le successioni convergono allo **stesso** punto $x_0 \in [a, b]$ (e vale $a_n \le x_0 \le b_n$ per ogni $n \in \mathbb{N}$).
3. **Passaggio al limite tramite continuità:** poiché $x_0 \in [a, b] \subset I$ e $f$ è continua in $x_0$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#18. Proprietà topologiche per successioni: caratterizzazione dei limiti, della continuità di funzioni e della chiusura di un insieme mediante successioni|caratterizzazione della continuità mediante successioni]] (teorema ponte) si ha:
$$
\lim_{n \to +\infty} f(a_n) = f(x_0) \qquad \text{e} \qquad \lim_{n \to +\infty} f(b_n) = f(x_0).
$$
   Per il limite del prodotto di successioni segue:
$$
\lim_{n \to +\infty} f(a_n)\,f(b_n) = f(x_0)^2.
$$
   Poiché $f(a_n)\,f(b_n) < 0$ per ogni $n \in \mathbb{N}$, applicando il [[Lista 1. Teoremi e risultati con dimostrazione#4. Teorema del prolungamento delle disuguaglianze|Teorema del prolungamento delle disuguaglianze]] si ricava:
$$
f(x_0)^2 \le 0.
$$
   Essendo $f(x_0)^2 \ge 0$ in quanto quadrato di un numero reale, l'unica possibilità è $f(x_0)^2 = 0$, ossia $f(x_0) = 0$.
4. **Esclusione degli estremi:** poiché $f(a)\,f(b) < 0$, risulta necessariamente $f(a) \neq 0$ e $f(b) \neq 0$, quindi $x_0 \neq a$ e $x_0 \neq b$; pertanto $x_0 \in ]a, b[$. $\blacksquare$

### Necessità delle ipotesi del teorema (Osservazione 3.3, Lez. 21)

Tutte le ipotesi del Teorema degli zeri sono **essenziali**; se cade anche una sola di esse, la tesi può risultare falsa:

1. **Necessità della continuità di $f$:** la funzione $f : [-1, 1] \to \mathbb{R}$ definita da
$$
f(x) = \operatorname{sgn}(x) + \frac{1}{2} = \begin{cases}
-\frac{1}{2} & \text{se } x \in [-1, 0[, \\
\frac{1}{2} & \text{se } x = 0, \\
\frac{3}{2} & \text{se } x \in ]0, 1],
\end{cases}
$$
   è definita sull'intervallo $[-1, 1]$ e verifica $f(-1) = -\frac{1}{2} < 0 < \frac{3}{2} = f(1)$, ma è discontinua in $0$ e non si annulla in alcun punto di $[-1, 1]$.
2. **Necessità che il dominio $I$ sia un intervallo:** la funzione $f : [-1, -0.1] \cup [0.1, 1] \to \mathbb{R}$, $f(x) = x^3$ (o $f(x) = x$), è continua sul proprio dominio e soddisfa $f(-1) = -1 < 0 < 1 = f(1)$, ma non si annulla in alcun punto del dominio perché manca lo $0$ (il dominio non è un intervallo).
3. **Necessità della completezza di $\mathbb{R}$ (fallimento in $\mathbb{Q}$):** la funzione $f : [0, 2] \cap \mathbb{Q} \to \mathbb{Q}$ definita da $f(x) = x^2 - 2$ è continua e verifica $f(0) = -2 < 0 < 2 = f(2)$, ma non si annulla in alcun punto di $[0, 2] \cap \mathbb{Q}$ poiché $\sqrt{2} \notin \mathbb{Q}$.

> [!warning] Attenzione / Focus Appelli
> **Chiesto frequentissimamente** (Appelli 18.01.2023 A/B, 03.11.2023, 12.06.2024, 17.07.2025, 29.10.2025)!
> - **I 3 controesempi** della sezione *Necessità delle ipotesi* sono richiesti esplicitamente come parte integrante della `Domanda 1.1b` (es. Appello 17.07.2025): riportarli **tutti e tre** (continuità, intervallo, completezza di $\mathbb{R}$)!
> - **Domanda opzionale sul numero di bisezioni (Osservazione 3.2, Lez. 21; Appello 17.07.2025):** al passo $n$-esimo l'errore di approssimazione di $a_n$ e $b_n$ soddisfa $|x_0 - a_n|, |b_n - x_0| \le \frac{b - a}{2^n}$. Per garantire un errore $< \varepsilon$ su $[a, b]$, occorre risolvere $\frac{b - a}{2^n} < \varepsilon \iff n > \log_2\!\left(\frac{b - a}{\varepsilon}\right)$. Ad esempio, su $[0, 1]$ con $\varepsilon = 8^{-6} = 2^{-18}$ si impone $2^{-n} < 2^{-18} \iff n > 18$, quindi servono **$n = 19$** suddivisioni (con il punto medio $c_n$ l'errore è $\le \frac{b - a}{2^{n+1}}$, quindi $n = 18$ se si usa $c_n$ dopo 18 bisezioni).
> - **Applicazione a equazioni (`Domanda 1.1b`):** per trovare in quale intervallo ha soluzione $x \log x - 1 = 0$ (Appello 12.06.2024) o $e^x + x = 1/2$, si valuta il segno di $f$ agli estremi degli intervalli proposti e si applica Bolzano (controllando sempre che $f$ sia **definita e continua** sull'intero intervallo!).

---

## 7. Teorema dei valori intermedi di Bolzano (1ª e 2ª forma)

> [!abstract] Enunciato
> **Riferimento:** Lezione 21, Teoremi 3.6 e 3.8 (`FdM Lessons 2025.pdf`, pp. 220–221).
>
> **1ª Forma (Teorema 3.6, Lez. 21)**
> - **Ipotesi:** Siano $I \subset \mathbb{R}$ un intervallo qualunque (chiuso, aperto, semiaperto, limitato o illimitato) e $f : I \to \mathbb{R}$ una funzione **continua** su $I$. Posti $m := \inf_I f \in [-\infty, +\infty[$ e $M := \sup_I f \in ]-\infty, +\infty]$:
> - **Tesi:**
>   1. Se $a, b \in I$ con $f(a) < f(b)$, allora $[f(a), f(b)] \subset f(I)$ (cioè per ogni $y \in [f(a), f(b)]$ esiste $x \in I$ tale che $f(x) = y$).
>   2. Inoltre vale $]m, M[ \subset f(I)$ (cioè per ogni $y \in \mathbb{R}$ con $m < y < M$, esiste $x \in I$ tale che $f(x) = y$).
>
> **2ª Forma (Teorema 3.8, Lez. 21)**
> - **Ipotesi:** Siano $I \subset \mathbb{R}$ un intervallo qualunque e $f : I \to \mathbb{R}$ una funzione **continua** su $I$.
> - **Tesi:** L'immagine $f(I)$ è un **intervallo** di $\mathbb{R}$ (di estremi $\inf_I f$ e $\sup_I f$).

### Dimostrazione

#### Dimostrazione della 1ª Forma (Teorema 3.6)

**Parte (1):** Siano $a, b \in I$ con $f(a) < f(b)$ e sia $y \in [f(a), f(b)]$.
- Se $y = f(a)$ oppure $y = f(b)$, allora $y \in f(I)$ banalmente (basta scegliere $x = a$ oppure $x = b$).
- Supponiamo quindi $y \in ]f(a), f(b)[$, cioè $f(a) < y < f(b)$. Definiamo la funzione ausiliaria $g : I \to \mathbb{R}$ ponendo:
$$
g(x) := f(x) - y \qquad \forall x \in I.
$$
  Poiché $f$ è continua su $I$ e la funzione costante $y$ è continua, $g$ è **continua** sull'intervallo $I$ (per le operazioni con le funzioni continue, [[Definizioni, concetti e risultati (senza dimostrazione)#17. Funzioni continue e operazioni con le funzioni continue. Funzioni Lipschitziane. Prolungamento di funzioni continue. Composizione di funzioni continue. Punti di discontinuità eliminabili, di prima e di seconda specie. Continuità delle funzioni monotone|Lez. 19]]). Agli estremi $a$ e $b$ si ha:
$$
g(a) = f(a) - y < 0, \qquad g(b) = f(b) - y > 0,
$$
  dunque $g(a)\,g(b) < 0$ (in particolare $a \neq b$). Applichiamo il [[Lista 1. Teoremi e risultati con dimostrazione#6. Teorema degli zeri di Bolzano e necessità delle ipotesi del teorema|Teorema degli zeri di Bolzano]] alla funzione $g$:
  - se $a < b$, esiste $x \in ]a, b[ \subset I$ tale che $g(x) = 0$;
  - se $b < a$, esiste $x \in ]b, a[ \subset I$ tale che $g(x) = 0$.

  In entrambi i casi esiste $x \in I$ (anzi $x \in \mathring{I}$) tale che $f(x) - y = g(x) = 0$, ossia $f(x) = y$. Dunque $y \in f(I)$, e per l'arbitrarietà di $y$ si conclude $[f(a), f(b)] \subset f(I)$.

**Parte (2):** Sia $y \in ]m, M[$, cioè $y \in \mathbb{R}$ tale che $\inf_I f = m < y < M = \sup_I f$.
- Poiché $y > m = \inf_I f$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#7. Funzioni reali limitate. Massimo e minimo (assoluti) di funzioni. Estremo superiore e inferiore di funzioni con le due proprietà caratteristiche|seconda proprietà caratteristica dell'estremo inferiore]], esiste $a \in I$ tale che $m \le f(a) < y$.
- Poiché $y < M = \sup_I f$, per la seconda proprietà caratteristica dell'estremo superiore, esiste $b \in I$ tale che $y < f(b) \le M$.

Ne segue che $f(a) < y < f(b)$, cioè $y \in [f(a), f(b)]$. Per la Parte (1) appena dimostrata, esiste $x \in I$ tale che $f(x) = y$, ossia $y \in f(I)$. Pertanto $]m, M[ \subset f(I)$.

#### Dimostrazione della 2ª Forma (Teorema 3.8)

Posti $m = \inf_I f$ e $M = \sup_I f$:
- per definizione di estremo inferiore e superiore, ogni valore assunto da $f$ soddisfa $m \le f(x) \le M$, quindi $f(I) \subset [m, M] \cap \mathbb{R}$;
- d'altra parte, per la Parte (2) del Teorema 3.6 appena dimostrata, vale $]m, M[ \subset f(I)$.

Combinando le due inclusioni:
$$
]m, M[ \subset f(I) \subset [m, M] \cap \mathbb{R}.
$$
Pertanto $f(I)$ coincide con uno dei quattro intervalli di estremi $m$ e $M$ (a seconda che $m$ e/o $M$ siano assunti o meno come minimo/massimo di $f$ su $I$): $]m, M[$, $[m, M[$, $]m, M]$ oppure $[m, M]$ (nel caso $m = M$, $f$ è costante e $f(I) = \{m\}$ è un intervallo degenere). In ogni caso, $f(I)$ è un intervallo di $\mathbb{R}$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Conseguenza chiave in combinazione con Weierstrass (Osservazione 2.8, Lez. 22):** se $f : [a, b] \to \mathbb{R}$ è continua su un intervallo **compatto**, allora per [[Lista 1. Teoremi e risultati con dimostrazione#8. Teorema di Weierstrass e necessità delle ipotesi del teorema|Weierstrass]] $m = \min_{[a,b]} f$ e $M = \max_{[a,b]} f$ appartengono entrambi a $f([a, b])$, quindi per Bolzano $f([a, b]) = [m, M]$.
> - **Trabocchetto d'esame (Appelli 18.01.2023 A/B, 19.02.2026):** su un intervallo **non compatto** come $I = [0, +\infty[$, la 1ª Forma garantisce che siano assunti tutti i valori in $]\inf_I f, \sup_I f[$ (strettamente compresi tra $\inf$ e $\sup$), **NON** necessariamente gli estremi $\inf_I f$ e $\sup_I f$!
> - **Corollario 3.9 (Lez. 21) — Esistenza della radice $n$-esima:** la 1ª Forma dimostra in 3 righe che $\forall y \in \mathbb{R}_+,\ \forall n \in \mathbb{N}^*,\ \exists! x \in \mathbb{R}_+ : x^n = y$ (applicando Bolzano a $f(x) = x^n$ su $[0, b]$ con $b > \max\{1, y\}$).


---

## 8. Teorema di Weierstrass e necessità delle ipotesi del teorema

> [!abstract] Enunciato
> **Riferimento:** Lezione 22, Teorema 2.5 e Osservazione 2.7 (`FdM Lessons 2025.pdf`, pp. 227–229).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$ un insieme **compatto** non vuoto (ossia, per il [[Definizioni, concetti e risultati (senza dimostrazione)#20. Insiemi compatti. Teorema di Bolzano-Weierstrass sulle successioni limitate e teorema di Heine-Borel|Teorema di Heine-Borel]], chiuso e limitato) e $f : A \to \mathbb{R}$ una funzione **continua** su $A$.
> - **Tesi:** La funzione $f$ ammette **minimo** e **massimo** (assoluti) su $A$, cioè esistono $x_1, x_2 \in A$ tali che:
> $$
> \forall x \in A : f(x_1) \le f(x) \le f(x_2).
> $$
>   In particolare, $f$ è **limitata** su $A$.

### Dimostrazione

Dimostriamo anzitutto l'esistenza del **massimo** (seguendo i 3 passi di `FdM Lessons 2025.pdf`, pp. 227–228) e poi esplicitiamo gli stessi passi per il **minimo**.

#### Esistenza del massimo

Poniamo:
$$
M := \sup_{x \in A} f(x) \in ]-\infty, +\infty],
$$
che esiste sempre in $\overline{\mathbb{R}}$ poiché $A \neq \emptyset$ (senza sapere ancora a priori se $M < +\infty$ oppure $M = +\infty$).

1. **Costruzione di una successione $(b_n)_{n \in \mathbb{N}}$ in $\mathbb{R}$ tale che $b_n < M$ e $b_n \to M$:** definiamo:
$$
b_n := \begin{cases}
\displaystyle M - \frac{1}{n + 1} & \text{se } M < +\infty, \\[8pt]
n & \text{se } M = +\infty,
\end{cases}
\qquad \forall n \in \mathbb{N}.
$$
   In entrambi i casi risulta $b_n \in \mathbb{R}$, $b_n < M$ per ogni $n \in \mathbb{N}$, e $\displaystyle \lim_{n \to +\infty} b_n = M$.
2. **Costruzione di una successione massimizzante $(a_n)_{n \in \mathbb{N}}$ in $A$ tale che $f(a_n) \to M$:** per ogni $n \in \mathbb{N}$, poiché $b_n < M = \sup_A f$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#7. Funzioni reali limitate. Massimo e minimo (assoluti) di funzioni. Estremo superiore e inferiore di funzioni con le due proprietà caratteristiche|seconda proprietà caratteristica dell'estremo superiore]] esiste almeno un elemento $a_n \in A$ tale che:
$$
b_n < f(a_n) \le M.
$$
   Poiché $b_n \to M$ e la successione costante $M$ tende a $M$, per il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema dei carabinieri]] (nel caso $M = +\infty$ basta il solo carabiniere dal basso $b_n < f(a_n)$) si ottiene:
$$
\lim_{n \to +\infty} f(a_n) = M.
$$
3. **Estrazione per compattezza e passaggio al limite:** poiché $(a_n)_{n \in \mathbb{N}}$ è una successione a valori nell'insieme compatto $A$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#20. Insiemi compatti. Teorema di Bolzano-Weierstrass sulle successioni limitate e teorema di Heine-Borel|definizione di insieme compatto]] (compatto per successioni) esiste una sottosuccessione $(a_{n_k})_{k \in \mathbb{N}}$ convergente a un elemento $x_2 \in A$:
$$
\lim_{k \to +\infty} a_{n_k} = x_2 \in A.
$$
   - Poiché $f$ è continua in $x_2 \in A$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#18. Proprietà topologiche per successioni: caratterizzazione dei limiti, della continuità di funzioni e della chiusura di un insieme mediante successioni|caratterizzazione della continuità mediante successioni]] si ha:
$$
\lim_{k \to +\infty} f(a_{n_k}) = f(x_2) \in \mathbb{R}.
$$
   - D'altra parte, $(f(a_{n_k}))_{k \in \mathbb{N}}$ è una sottosuccessione della successione $(f(a_n))_{n \in \mathbb{N}}$ che ha limite $M$, dunque (per la [[Definizioni, concetti e risultati (senza dimostrazione)#13. Limite di una successione reale: $\ell \in \mathbb{R}$ e $\ell = \pm\infty$. Sottosuccessioni e limiti di sottosuccessioni|Proposizione 3.3, Lez. 15]] sul limite delle sottosuccessioni):
$$
\lim_{k \to +\infty} f(a_{n_k}) = M.
$$

   Per il **teorema di unicità del limite** (Teorema 2.4, Lez. 13) si conclude:
$$
M = f(x_2) \in \mathbb{R}.
$$
   Quindi l'estremo superiore $M$ è finito ed è assunto da $f$ in $x_2 \in A$, ossia $M = \max_{x \in A} f(x) = f(x_2)$.

#### Esistenza del minimo

Poniamo $m := \inf_{x \in A} f(x) \in [-\infty, +\infty[$ (oppure applichiamo la parte appena dimostrata alla funzione continua $-f : A \to \mathbb{R}$):
1. Definiamo $(d_n)_{n \in \mathbb{N}}$ in $\mathbb{R}$ ponendo $d_n := m + \frac{1}{n+1}$ se $m > -\infty$, oppure $d_n := -n$ se $m = -\infty$; si ha $d_n > m$ e $d_n \to m$.
2. Per la seconda proprietà caratteristica dell'estremo inferiore, per ogni $n \in \mathbb{N}$ esiste $c_n \in A$ tale che $m \le f(c_n) < d_n$; per il Teorema dei carabinieri risulta $f(c_n) \to m$.
3. Per compattezza di $A$, esiste una sottosuccessione $(c_{n_k})_{k \in \mathbb{N}}$ convergente a $x_1 \in A$. Per continuità di $f$ in $x_1$ si ha $f(c_{n_k}) \to f(x_1) \in \mathbb{R}$, mentre come sottosuccessione di $(f(c_n))$ si ha $f(c_{n_k}) \to m$. Per unicità del limite, $m = f(x_1) \in \mathbb{R}$, cioè $m = \min_{x \in A} f(x) = f(x_1)$.

In particolare, $\forall x \in A : f(x_1) \le f(x) \le f(x_2)$, dunque $f$ è limitata su $A$. $\blacksquare$

### Necessità delle ipotesi del teorema (Osservazione 2.7, Lez. 22)

Tutte e tre le ipotesi ($A$ **chiuso**, $A$ **limitato**, $f$ **continua**) sono essenziali:

1. **Caso $A$ non chiuso:** $f : ]0, 1] \to \mathbb{R}$, $f(x) = x^2$ è continua su un insieme limitato ma non chiuso; ha $\inf f = 0$ ma **non ammette minimo** (poiché $0 \notin ]0, 1]$).
2. **Caso $f$ non continua:** $f : [0, 1] \to \mathbb{R}$ definita da
$$
f(x) = \begin{cases}
x^2 & \text{se } x \in ]0, 1], \\
1 & \text{se } x = 0,
\end{cases}
$$
   è definita su un insieme compatto $[0, 1]$, è discontinua nel solo punto $0$, ha $\inf f = 0$ ma **non ammette minimo**.
3. **Caso $A$ non limitato:** $f : [0, +\infty[ \to \mathbb{R}$, $f(x) = e^{-x}$ è continua su un insieme chiuso ma non limitato; ha $\inf f = 0$ ma **non ammette minimo** (poiché $e^{-x} > 0$ per ogni $x \in \mathbb{R}$).

> [!warning] Attenzione / Focus Appelli
> **Domanda ricorrentissima** (`Domanda 1.1` / `3.1`, 12+ punti: Appelli 06.04.2023, 12.06.2023, 22.01.2024 A/B, 13.09.2024, 19.01.2026).
> - **Errore frequente da evitare:** non assumere all'inizio che $M = \sup_A f$ sia finito! La costruzione a due casi ($b_n = M - \frac{1}{n+1}$ se $M < +\infty$, $b_n = n$ se $M = +\infty$) dimostra **simultaneamente** sia che $f$ è limitata sia che il massimo è assunto!
> - **Domande opzionali celebri negli appelli:**
>   1. *Esempio di insieme compatto che non sia un intervallo* (Appello 13.09.2024): un insieme finito $\{0, 1, 2\}$, un'unione finita di intervalli chiusi e limitati $[0, 1] \cup [2, 3]$, oppure $\{0\} \cup \{1/n \mid n \in \mathbb{N}^*\}$ (Osservazione 2.6(ii), Lez. 22).
>   2. *Funzione continua e coerciva $f : \mathbb{R} \to \mathbb{R}$ con $\lim_{x \to \pm\infty} f(x) = +\infty$ ammette minimo globale* (Appello 19.01.2026, 4 punti): fissato $f(0) \in \mathbb{R}$, dalla definizione di limite $+\infty$ per $x \to +\infty$ e $x \to -\infty$ esiste $R > 0$ tale che $\forall x \in \mathbb{R},\ |x| > R \implies f(x) > f(0)$. Sul compatto $[-R, R]$, per Weierstrass $f$ ammette un punto di minimo $x_0 \in [-R, R]$. Poiché $0 \in [-R, R]$, si ha $f(x_0) \le f(0) < f(x)$ per ogni $|x| > R$, e $f(x_0) \le f(x)$ per ogni $x \in [-R, R]$: dunque $x_0$ è punto di **minimo globale su tutto $\mathbb{R}$**.
>   3. *Esistenza del minimo su $]0, 1]$ per $f(x) = (x - 1)e^{-1/x}$ o $f(x) = x \log x$ senza derivate* (Appelli 22.01.2024 A/B): poiché $\lim_{x \to 0^+} f(x) = 0$, la funzione si prolunga per continuità su $[0, 1]$ ponendo $\tilde{f}(0) = 0$. Per Weierstrass $\tilde{f}$ ha minimo su $[0, 1]$; essendo $\tilde{f}(0) = 0$ e $\tilde{f}(1/2) < 0$, il minimo è strettamente negativo e non può essere assunto in $0$, dunque è assunto in un punto di $]0, 1]$ ed è il minimo assoluto di $f$ su $]0, 1]$.

---

## 9. Somma della serie di Mengoli e delle serie telescopiche

> [!abstract] Enunciato
> **Riferimento:** Lezione 24, Esempio 2.5(ii) (`FdM Lessons 2025.pdf`, pp. 244–245).
>
> **A) Serie telescopiche**
> - **Ipotesi:** Sia $(b_n)_{n \in \mathbb{N}}$ una successione di numeri reali e sia $\displaystyle \sum_{n=0}^{+\infty} a_n$ la serie **telescopica** di termine generale $a_n := b_n - b_{n+1}$.
> - **Tesi:** La successione delle somme parziali è:
> $$
> \forall n \in \mathbb{N} : s_n = \sum_{k=0}^{n} (b_k - b_{k+1}) = b_0 - b_{n+1}.
> $$
>   Pertanto il carattere della serie $\sum_{n=0}^{+\infty} (b_n - b_{n+1})$ dipende unicamente dal comportamento della successione $(b_n)_{n \in \mathbb{N}}$; in particolare, se esiste $\displaystyle \lim_{n \to +\infty} b_n = \ell \in \overline{\mathbb{R}}$, allora la serie è regolare e vale:
> $$
> \sum_{n=0}^{+\infty} (b_n - b_{n+1}) = b_0 - \lim_{n \to +\infty} b_n.
> $$
>
> **B) Serie di Mengoli**
> - **Ipotesi:** Si consideri la serie $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n(n + 1)}$.
> - **Tesi:** La serie di Mengoli è **convergente** e la sua somma vale:
> $$
> \sum_{n=1}^{+\infty} \frac{1}{n(n + 1)} = 1.
> $$

### Dimostrazione

#### Parte A — Serie telescopica generale $\sum_{n=0}^{+\infty} (b_n - b_{n+1})$

Per definizione di [[Definizioni, concetti e risultati (senza dimostrazione)#23. Convergenza, divergenza e regolarità di serie numeriche. Condizione necessaria per la convergenza di una serie e controesempi. Serie resto di ordine $m$, stabilità del carattere di una serie, proprietà associativa delle serie regolari|somma parziale $n$-esima di una serie]], per ogni $n \in \mathbb{N}$ calcoliamo $s_n$ sviluppando i termini e osservando la cancellazione a catena ("telescopica") di tutti i termini intermedi:
$$
\begin{aligned}
s_n &= \sum_{k=0}^{n} (b_k - b_{k+1}) \\
&= (b_0 - b_1) + (b_1 - b_2) + (b_2 - b_3) + \dots + (b_{n-1} - b_n) + (b_n - b_{n+1}) \\
&= b_0 - b_{n+1}.
\end{aligned}
$$
*(Formalmente, mediante linearità e traslazione degli indici: $\sum_{k=0}^n b_k - \sum_{k=0}^n b_{k+1} = b_0 + \sum_{k=1}^n b_k - \left(\sum_{k=1}^n b_k + b_{n+1}\right) = b_0 - b_{n+1}$.)*

Poiché la successione $(b_{n+1})_{n \in \mathbb{N}}$ ha lo stesso comportamento al limite della successione $(b_n)_{n \in \mathbb{N}}$:
- se $\lim_{n \to +\infty} b_n = \ell \in \mathbb{R}$, allora $\lim_{n \to +\infty} s_n = b_0 - \ell \in \mathbb{R}$, quindi la serie **converge** con somma $b_0 - \ell$;
- se $\lim_{n \to +\infty} b_n = -\infty$ (risp. $+\infty$), allora $\lim_{n \to +\infty} s_n = +\infty$ (risp. $-\infty$), quindi la serie **diverge positivamente** (risp. **negativamente**);
- se $\lim_{n \to +\infty} b_n$ **non esiste**, allora $\lim_{n \to +\infty} s_n$ non esiste, quindi la serie è **indeterminata (irregolare)**.

#### Parte B — Serie di Mengoli $\sum_{n=1}^{+\infty} \frac{1}{n(n+1)}$

Osserviamo anzitutto l'identità algebrica valida per ogni $k \in \mathbb{N}^*$:
$$
\frac{1}{k(k + 1)} = \frac{(k + 1) - k}{k(k + 1)} = \frac{1}{k} - \frac{1}{k + 1}.
$$
La serie di Mengoli è quindi una serie telescopica con $b_k = \frac{1}{k}$ (a partire da $k = 1$). Per ogni $n \in \mathbb{N}^*$, la somma parziale $n$-esima vale:
$$
\begin{aligned}
s_n &= \sum_{k=1}^{n} \frac{1}{k(k + 1)} = \sum_{k=1}^{n} \left(\frac{1}{k} - \frac{1}{k + 1}\right) \\
&= \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \dots + \left(\frac{1}{n} - \frac{1}{n + 1}\right) \\
&= 1 - \frac{1}{n + 1}.
\end{aligned}
$$
Passando al limite per $n \to +\infty$:
$$
\lim_{n \to +\infty} s_n = \lim_{n \to +\infty} \left(1 - \frac{1}{n + 1}\right) = 1 - 0 = 1 \in \mathbb{R}.
$$
Pertanto la serie di Mengoli converge e la sua somma vale $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n(n + 1)} = 1$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Domanda d'esame (Appello 07.02.2023 A, `Domanda 1.2`, 8+4 punti):**
>   - *(a)* Studiare carattere e somma della serie telescopica $\sum_{n=0}^{+\infty} (b_n - b_{n+1})$: riportare tutti e tre i casi di comportamento di $(b_n)$ (convergente, divergente a $\pm\infty$, irregolare)!
>   - *(b)* *Stabilire il carattere della serie $\sum_{n=0}^{+\infty} (\cos n - \cos(n+1))$:* è una serie telescopica con $b_n = \cos n$, quindi $s_n = \cos 0 - \cos(n+1) = 1 - \cos(n+1)$. Poiché $\lim_{n \to +\infty} \cos(n+1)$ **non esiste**, la serie è **indeterminata (irregolare)**!
> - **Attenzione all'indice iniziale:** se la serie telescopica parte da $n = n_0$ invece che da $0$, allora $s_n = b_{n_0} - b_{n+1}$ (non $b_0 - b_{n+1}$!). Per esempio, per Mengoli $n_0 = 1$, quindi $b_1 = 1$.

---

## 10. Carattere e somma della serie geometrica $\sum_{n=0}^{+\infty} q^n$ al variare di $q$

> [!abstract] Enunciato
> **Riferimento:** Lezione 24, Esempio 2.6 (`FdM Lessons 2025.pdf`, pp. 245–246) e Lezione 9, Proposizione 1.2 (`FdM Lessons 2025.pdf`, p. 76).
>
> - **Ipotesi:** Sia $q \in \mathbb{R}$ (detta **ragione** della serie geometrica $\displaystyle \sum_{n=0}^{+\infty} q^n$).
> - **Tesi:** Il carattere e la somma della serie geometrica al variare di $q \in \mathbb{R}$ sono dati da:
> $$
> \sum_{n=0}^{+\infty} q^n = \begin{cases}
> \displaystyle \frac{1}{1 - q} & \text{se } |q| < 1 \quad (\text{convergente}), \\[8pt]
> +\infty & \text{se } q \ge 1 \quad (\text{divergente positivamente}), \\[4pt]
> \text{indeterminata} & \text{se } q \le -1 \quad (\text{irregolare}).
> \end{cases}
> $$

### Dimostrazione

Per la [[Lista 1. Teoremi e risultati con dimostrazione#1. Sommatorie: $\sum_{k=0}^{n} q^k$ e $\sum_{k=1}^{n} k$|Proposizione 1.2 della Lez. 9]], per ogni $n \in \mathbb{N}$ la somma parziale $n$-esima $s_n = \sum_{k=0}^{n} q^k$ vale:
$$
s_n = \begin{cases}
n + 1 & \text{se } q = 1, \\[6pt]
\displaystyle \frac{1 - q^{n+1}}{1 - q} & \text{se } q \neq 1.
\end{cases}
$$
Studiamo il limite $\displaystyle \lim_{n \to +\infty} s_n$ distinguendo tutti i casi per $q \in \mathbb{R}$, ricordando il limite notevole della successione potenza $q^n$ (Lezione 15–17):

1. **Caso $q = 1$:** $s_n = n + 1 \xrightarrow[n \to +\infty]{} +\infty$, quindi la serie **diverge positivamente** ($\sum_{n=0}^{+\infty} 1^n = +\infty$).
2. **Caso $|q| < 1$ (cioè $-1 < q < 1$):** poiché $q \neq 1$ e $\displaystyle \lim_{n \to +\infty} q^{n+1} = 0$, si ottiene:
$$
\lim_{n \to +\infty} s_n = \lim_{n \to +\infty} \frac{1 - q^{n+1}}{1 - q} = \frac{1 - 0}{1 - q} = \frac{1}{1 - q} \in \mathbb{R}.
$$
   Dunque la serie è **convergente** e ha somma $\displaystyle \frac{1}{1 - q}$.
3. **Caso $q > 1$:** poiché $q \neq 1$, $1 - q < 0$ e $\displaystyle \lim_{n \to +\infty} q^{n+1} = +\infty$, si ha:
$$
\lim_{n \to +\infty} s_n = \lim_{n \to +\infty} \frac{1 - q^{n+1}}{1 - q} = \lim_{n \to +\infty} \frac{q^{n+1} - 1}{q - 1} = +\infty.
$$
   Dunque la serie **diverge positivamente** (riunendo i casi 1 e 3: diverge a $+\infty$ per ogni $q \ge 1$).
4. **Caso $q \le -1$:** la successione $(q^{n+1})_{n \in \mathbb{N}}$ è **irregolare** (non ammette limite in $\overline{\mathbb{R}}$, perché cambia segno a ogni passo con $|q^{n+1}| = |q|^{n+1} \ge 1$: la sottosuccessione di indici dispari $q^{2k+2} = |q|^{2k+2} \ge 1$ è positiva, mentre quella di indici pari $q^{2k+1} = -|q|^{2k+1} \le -1$ è negativa; in particolare per $q = -1$, $s_n = 1$ per $n$ pari e $s_n = 0$ per $n$ dispari). Poiché $s_n = \frac{1}{1-q} - \frac{1}{1-q} q^{n+1}$ con $\frac{1}{1-q} \neq 0$, anche $(s_n)_{n \in \mathbb{N}}$ non ammette limite, dunque la serie è **indeterminata (irregolare)**. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Domanda ricorrente** (`Domanda 1.2` / `5.2`, 7+5 punti: Appelli 01.09.2023, 22.01.2024 A, 19.04.2024, 08.04.2025)!
> - **Struttura tipica d'esame:** (a) *Calcolare le somme parziali* (dimostrare esplicitamente $s_n = \frac{1 - q^{n+1}}{1 - q}$ per $q \neq 1$ e $s_n = n + 1$ per $q = 1$, cfr. [[Lista 1. Teoremi e risultati con dimostrazione#1. Sommatorie: $\sum_{k=0}^{n} q^k$ e $\sum_{k=1}^{n} k$|Teorema 1]]!) e (b) *Studiare carattere e somma al variare di $q$*.
> - **Errore frequente sui casi di $q$:** non dimenticare il caso **$q = -1$** (che rientra in $q \le -1$, **indeterminata**, non divergente!) e non scrivere "per $q > 1$ si ha $\frac{1 - (+\infty)}{1 - q} = -\infty$" dimenticando che il denominatore $1 - q$ è **negativo**, quindi $(-\infty) / (\text{negativo}) = +\infty$!
> - **Se la serie parte da $n = m \ge 1$:** per $|q| < 1$, raccogliendo $q^m$ si ottiene $\displaystyle \sum_{n=m}^{+\infty} q^n = q^m \sum_{k=0}^{+\infty} q^k = \frac{q^m}{1 - q}$.

---

## 11. Teorema sulla condizione necessaria per la convergenza di una serie e controesempio

> [!abstract] Enunciato
> **Riferimento:** Lezione 24, Teorema 2.8 e Osservazione 2.10 (`FdM Lessons 2025.pdf`, pp. 246–247; nella lista d'esame citata come "Osservazione 2.8") e Lezione 25, Esempio 2.4 (`FdM Lessons 2025.pdf`, p. 251).
>
> - **Ipotesi:** Sia $\displaystyle \sum_{n=0}^{+\infty} a_n$ una serie numerica **convergente** (cioè esiste $s \in \mathbb{R}$ tale che $\displaystyle \lim_{n \to +\infty} s_n = s$, dove $s_n = \sum_{k=0}^{n} a_k$).
> - **Tesi:** La successione dei termini della serie è infinitesima:
> $$
> \lim_{n \to +\infty} a_n = 0.
> $$
>   *(Non vale il viceversa: esistono serie con $a_n \to 0$ che non convergono.)*

### Dimostrazione

Indichiamo con $(s_n)_{n \in \mathbb{N}}$ la successione delle somme parziali della serie $\sum_{n=0}^{+\infty} a_n$, cioè $s_n := \sum_{k=0}^{n} a_k$. Per definizione ricorsiva delle somme parziali, per ogni intero $n \in \mathbb{N}^*$ ($n \ge 1$) si ha:
$$
s_n = \sum_{k=0}^{n} a_k = \sum_{k=0}^{n-1} a_k + a_n = s_{n-1} + a_n,
$$
da cui si ricava:
$$
\forall n \in \mathbb{N}^* : a_n = s_n - s_{n-1}.
$$
Poiché per ipotesi la serie è convergente, esiste un numero reale **finito** $s \in \mathbb{R}$ tale che:
$$
\lim_{n \to +\infty} s_n = s.
$$
Ne consegue che anche la successione traslata $(s_{n-1})_{n \ge 1}$ converge allo stesso limite $s \in \mathbb{R}$:
$$
\lim_{n \to +\infty} s_{n-1} = s.
$$
Applicando la [[Definizioni, concetti e risultati (senza dimostrazione)#14. Operazioni con i limiti in $\mathbb{R}$ e in $\overline{\mathbb{R}}$ e forme indeterminate|linearità del limite di successioni]] (lecita senza forme indeterminate proprio perché $s \in \mathbb{R}$ è **finito**!), otteniamo:
$$
\lim_{n \to +\infty} a_n = \lim_{n \to +\infty} (s_n - s_{n-1}) = \lim_{n \to +\infty} s_n - \lim_{n \to +\infty} s_{n-1} = s - s = 0. \qquad \blacksquare
$$

### Controesempi all'implicazione inversa ($a_n \to 0 \not\Rightarrow \sum a_n$ convergente)

Entrambi i controesempi seguenti sono dimostrati direttamente in `FdM Lessons 2025.pdf`:

1. **Controesempio 1 — La serie $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{\sqrt{n}}$ (Osservazione 2.10, Lez. 24, p. 247):**
   Il termine generale soddisfa $\lim_{n \to +\infty} \frac{1}{\sqrt{n}} = 0$. Tuttavia, per ogni $n \in \mathbb{N}^*$, ciascuno degli $n$ addendi della somma parziale $s_n$ soddisfa $\frac{1}{\sqrt{k}} \ge \frac{1}{\sqrt{n}}$ (poiché $k \le n \Rightarrow \sqrt{k} \le \sqrt{n}$), quindi:
$$
s_n = \sum_{k=1}^{n} \frac{1}{\sqrt{k}} = 1 + \frac{1}{\sqrt{2}} + \dots + \frac{1}{\sqrt{n}} \ge \underbrace{\frac{1}{\sqrt{n}} + \dots + \frac{1}{\sqrt{n}}}_{n \text{ termini}} = \frac{n}{\sqrt{n}} = \sqrt{n} \xrightarrow[n \to +\infty]{} +\infty.
$$
   Per il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema del confronto]] (un carabiniere dal basso) si deduce $\lim_{n \to +\infty} s_n = +\infty$, quindi la serie **diverge positivamente**.

2. **Controesempio 2 — La serie armonica $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n}$ (Esempio 2.4, Lez. 25, p. 251):**
   Il termine generale soddisfa $\lim_{n \to +\infty} \frac{1}{n} = 0$. Essendo una serie a termini positivi, per il [[Lista 1. Teoremi e risultati con dimostrazione#12. Teorema sulla regolarità di una serie a termini positivi|Teorema 12]] essa è regolare (converge oppure diverge a $+\infty$). Supponiamo **per assurdo** che converga, ossia che $s_n \to s \in \mathbb{R}$. Allora la sottosuccessione $(s_{2n})$ converge anch'essa a $s$, dunque:
$$
\lim_{n \to +\infty} (s_{2n} - s_n) = s - s = 0.
$$
   D'altra parte, per ogni $n \in \mathbb{N}^*$ si ha:
$$
s_{2n} - s_n = \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} \ge \underbrace{\frac{1}{2n} + \frac{1}{2n} + \dots + \frac{1}{2n}}_{n \text{ termini}} = \frac{n}{2n} = \frac{1}{2}.
$$
   Per il [[Lista 1. Teoremi e risultati con dimostrazione#4. Teorema del prolungamento delle disuguaglianze|Teorema del prolungamento delle disuguaglianze]] dovrebbe seguire $0 \ge \frac{1}{2}$, assurdo! Pertanto la serie armonica **diverge positivamente**.

> [!warning] Attenzione / Focus Appelli
> **Chiesto molto spesso** (`Domanda 1.2` / `1.3`: Appelli 18.01.2023 B, 13.09.2024, 23.01.2025 A/B, 17.07.2025)!
> - **Perché serve la convergenza ($s \in \mathbb{R}$) e non la sola regolarità?** Se la serie divergesse a $+\infty$, si avrebbe $s_n \to +\infty$ e $s_{n-1} \to +\infty$, per cui $s_n - s_{n-1}$ darebbe la forma indeterminata $+\infty - \infty$ e non si potrebbe concludere nulla!
> - **Uso pratico negli appelli (contronominale: $a_n \not\to 0 \implies \sum a_n$ NON converge):**
>   - Appello 17.07.2025 (`Domanda 1.2c`): $\sum_{n=0}^{+\infty} (-1)^n \frac{n+1}{2n+1}$ **non converge**, perché $\left|(-1)^n \frac{n+1}{2n+1}\right| = \frac{n+1}{2n+1} \to \frac{1}{2} \neq 0$, dunque $a_n \not\to 0$.
>   - Appello 18.01.2023 B (`Domanda 1.2c`): $\sum_{n=0}^{+\infty} \operatorname{sen} n$ **non converge**, perché $\lim_{n \to +\infty} \operatorname{sen} n$ non esiste (quindi in particolare $\operatorname{sen} n \not\to 0$).
> - **Nota per i controesempi:** se viene chiesto di mostrare con un controesempio che $a_n \to 0$ non è sufficiente, non basta *citare* $\sum 1/n$ o $\sum 1/\sqrt{n}$: bisogna **dimostrare brevemente** che diverge (come nei due controesempi sopra)!

---

## 12. Teorema sulla regolarità di una serie a termini positivi

> [!abstract] Enunciato
> **Riferimento:** Lezione 25, Teorema 2.2 (`FdM Lessons 2025.pdf`, pp. 250–251).
>
> - **Ipotesi:** Sia $\displaystyle \sum_{n=0}^{+\infty} a_n$ una serie numerica **a termini positivi**, ossia tale che $\forall n \in \mathbb{N} : a_n \ge 0$.
> - **Tesi:** La serie $\displaystyle \sum_{n=0}^{+\infty} a_n$ è **sempre regolare** e la sua somma appartiene a $[0, +\infty]$, cioè la serie o è **convergente** (con somma $s \in \mathbb{R}_+$) oppure è **divergente positivamente** (con somma $+\infty$); in particolare, **non può mai essere indeterminata né divergere a $-\infty$**.

### Dimostrazione

Indichiamo con $(s_n)_{n \in \mathbb{N}}$ la successione delle somme parziali della serie, definita da $s_n := \sum_{k=0}^{n} a_k$.

Poiché $a_k \ge 0$ per ogni $k \in \mathbb{N}$, la somma di numeri positivi è positiva, quindi $s_n \ge 0$ per ogni $n \in \mathbb{N}$. Inoltre, per ogni $n \in \mathbb{N}$ si ha:
$$
s_{n+1} = \sum_{k=0}^{n+1} a_k = \sum_{k=0}^{n} a_k + a_{n+1} = s_n + \underbrace{a_{n+1}}_{\ge 0} \ge s_n \ge 0.
$$
Ciò dimostra che la successione delle somme parziali $(s_n)_{n \in \mathbb{N}}$ è **monotona crescente** (e a termini positivi).

Applichiamo il [[Definizioni, concetti e risultati (senza dimostrazione)#15. Limiti di funzioni e successioni monotone e numero di Nepero|teorema sui limiti delle successioni monotone]] (Teorema 3.1, Lez. 17): ogni successione crescente ammette limite in $\overline{\mathbb{R}}$, uguale al suo estremo superiore:
$$
\lim_{n \to +\infty} s_n = \sup_{n \in \mathbb{N}} s_n \in [s_0, +\infty] \subset [0, +\infty].
$$
Pertanto:
- se $(s_n)_{n \in \mathbb{N}}$ è limitata superiormente, allora $\sup_{n \in \mathbb{N}} s_n \in [0, +\infty[$ e la serie è **convergente** con somma finita $\ge 0$;
- se $(s_n)_{n \in \mathbb{N}}$ non è limitata superiormente, allora $\sup_{n \in \mathbb{N}} s_n = +\infty$ e la serie **diverge positivamente**.

In ogni caso la serie è regolare e $\displaystyle \sum_{n=0}^{+\infty} a_n \in [0, +\infty]$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Osservazione estensibile:** per la stabilità del carattere (Proposizione 2.12, Lez. 24), il teorema continua a valere se la serie è a termini **definitivamente positivi** ($\exists \nu \in \mathbb{N}$ t.c. $\forall n > \nu : a_n \ge 0$; in tal caso però la somma può essere negativa se i primi termini sono negativi, ma resta comunque in $\mathbb{R} \cup \{+\infty\}$!).
> - **Fondamento di tutti i criteri della Lez. 25–26:** questo risultato garantisce che per ogni serie a termini positivi il limite $\sum a_n$ esiste sempre in $[0, +\infty]$, rendendo lecite le disuguaglianze nel criterio del confronto, nel confronto asintotico, nella condensazione di Cauchy e nel [[Lista 1. Teoremi e risultati con dimostrazione#11. Teorema sulla condizione necessaria per la convergenza di una serie e controesempio|controesempio della serie armonica]].

---

## 13. Teorema sulla regola di Fermat

> [!abstract] Enunciato
> **Riferimento:** Lezione 30, Teorema 2.6 (`FdM Lessons 2025.pdf`, pp. 312–313).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$, e $x_0 \in \mathring{A}$ (cioè $x_0$ è un **[[Definizioni, concetti e risultati (senza dimostrazione)#27. Punti interni e di frontiera ad un insieme, punti di massimo e minimo locale di una funzione, punti critici di una funzione. Teorema di Fermat. Teoremi di Rolle e Lagrange. Conseguenze del teorema di Lagrange: teorema degli accrescimenti finiti, criteri di costanza e monotonia per funzioni derivabili, punti di minimo e massimo locali, criterio per estremi locali, criterio di derivabilità|punto interno]]** ad $A$). Supponiamo che:
>   1. $f$ sia **derivabile** in $x_0$;
>   2. $x_0$ sia un punto di **minimo locale** oppure di **massimo locale** per $f$.
> - **Tesi:**
> $$
> f'(x_0) = 0 \qquad (\text{cioè } x_0 \text{ è un punto critico / stazionario di } f).
> $$

### Dimostrazione

Poiché $x_0$ è un punto **interno** ad $A$, esiste un intorno $U_0 = ]x_0 - \delta_0, x_0 + \delta_0[$ di $x_0$ interamente contenuto in $A$; in particolare, $x_0$ è punto di accumulazione sia **a sinistra** sia **a destra** per $A$. Poiché $f$ è derivabile in $x_0$, esiste finito il limite del rapporto incrementale e coincide sia con il limite sinistro sia con il limite destro:
$$
\lim_{x \to x_0^-} \frac{f(x) - f(x_0)}{x - x_0} = f'(x_0) = \lim_{x \to x_0^+} \frac{f(x) - f(x_0)}{x - x_0}.
$$

Distinguiamo i due casi:

#### Caso 1: $x_0$ è punto di minimo locale per $f$
Per definizione di punto di minimo locale, esiste un intorno $U$ di $x_0$ (che possiamo assumere contenuto in $U_0 \subset A$) tale che:
$$
\forall x \in U \cap A : f(x) \ge f(x_0), \qquad \text{ossia } f(x) - f(x_0) \ge 0.
$$
Consideriamo il segno del rapporto incrementale $\frac{f(x) - f(x_0)}{x - x_0}$ per $x \in U \cap A_{x_0}$: poiché il numeratore è sempre $\ge 0$, mentre il denominatore $x - x_0$ è negativo per $x < x_0$ e positivo per $x > x_0$, si ottiene:
$$
\forall x \in U \cap A_{x_0} : \frac{f(x) - f(x_0)}{x - x_0} \begin{cases}
\le 0 & \text{se } x < x_0, \\[4pt]
\ge 0 & \text{se } x > x_0.
\end{cases}
$$
Passando al limite per $x \to x_0^-$ e per $x \to x_0^+$ e applicando il [[Lista 1. Teoremi e risultati con dimostrazione#4. Teorema del prolungamento delle disuguaglianze|Teorema del prolungamento delle disuguaglianze]] (Corollario 3.5, Lez. 16):
$$
f'(x_0) = \lim_{x \to x_0^-} \underbrace{\frac{f(x) - f(x_0)}{x - x_0}}_{\le 0} \implies f'(x_0) \le 0,
$$
$$
f'(x_0) = \lim_{x \to x_0^+} \underbrace{\frac{f(x) - f(x_0)}{x - x_0}}_{\ge 0} \implies f'(x_0) \ge 0.
$$
Da $f'(x_0) \le 0$ e $f'(x_0) \ge 0$ segue necessariamente $f'(x_0) = 0$.

#### Caso 2: $x_0$ è punto di massimo locale per $f$
Per definizione di punto di massimo locale, esiste un intorno $U$ di $x_0$ tale che $\forall x \in U \cap A : f(x) - f(x_0) \le 0$. Poiché il numeratore è sempre $\le 0$, per il rapporto incrementale si ha:
$$
\forall x \in U \cap A_{x_0} : \frac{f(x) - f(x_0)}{x - x_0} \begin{cases}
\ge 0 & \text{se } x < x_0, \\[4pt]
\le 0 & \text{se } x > x_0.
\end{cases}
$$
Applicando il Teorema del prolungamento delle disuguaglianze ai limiti sinistro e destro:
$$
f'(x_0) = \lim_{x \to x_0^-} \underbrace{\frac{f(x) - f(x_0)}{x - x_0}}_{\ge 0} \ge 0 \qquad \text{e} \qquad f'(x_0) = \lim_{x \to x_0^+} \underbrace{\frac{f(x) - f(x_0)}{x - x_0}}_{\le 0} \le 0,
$$
da cui di nuovo $f'(x_0) = 0$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Domanda classicissima** (`Domanda 1.1` / `1.2`, Appelli 06.04.2023, 05.07.2023, 19.02.2024 B, 04.11.2024, 23.01.2025 B)!
> - **Ipotesi da NON dimenticare mai nell'enunciato:** (1) $x_0$ è **interno** ad $A$ ($x_0 \in \mathring{A}$), (2) $f$ è **derivabile** in $x_0$. Se manca anche una sola di queste due ipotesi, il teorema fallisce!
> - **Domande opzionali ricorrenti negli appelli:**
>   1. *Necessità che $x_0$ sia interno* (Appello 06.04.2023): $f : [0, 1] \to \mathbb{R}$, $f(x) = x$ ha minimo in $0$ e massimo in $1$ (punti di frontiera!), ma $f'(0) = f'(1) = 1 \neq 0$.
>   2. *Necessità della derivabilità:* $f(x) = |x|$ ha minimo in $0 \in \mathring{\mathbb{R}}$, ma non è derivabile in $0$.
>   3. *Fermat è condizione necessaria ma NON sufficiente* (Appello 04.11.2024): esempio di punto stazionario in $x_0 = 1$ che non è estremo locale: $f(x) = (x - 1)^3$ ($f'(1) = 0$, ma $f$ è strettamente crescente su $\mathbb{R}$!).
>   4. *Classe di funzioni per cui ogni punto critico è estremo locale* (Appelli 19.02.2024 B, 23.01.2025 B): le **funzioni convesse** (ogni punto critico è minimo globale, es. $f(x) = x^2$) e le **funzioni concave** (ogni punto critico è massimo globale, es. $f(x) = -x^2$), per il Teorema 2.1 della Lez. 34!

---

## 14. Teorema di Rolle

> [!abstract] Enunciato
> **Riferimento:** Lezione 30, Teorema 2.8 (`FdM Lessons 2025.pdf`, p. 314).
>
> - **Ipotesi:** Sia $f : [a, b] \to \mathbb{R}$ ($a, b \in \mathbb{R}$ con $a < b$) una funzione tale che:
>   1. $f$ è **continua** nell'intervallo chiuso e limitato $[a, b]$;
>   2. $f$ è **derivabile** nell'intervallo aperto $]a, b[$;
>   3. $f(a) = f(b)$.
> - **Tesi:** Esiste almeno un punto $c \in ]a, b[$ tale che:
> $$
> f'(c) = 0.
> $$

### Dimostrazione

Poiché $[a, b]$ è un insieme chiuso e limitato (dunque compatto) e $f$ è continua su $[a, b]$ (ipotesi 1), per il [[Lista 1. Teoremi e risultati con dimostrazione#8. Teorema di Weierstrass e necessità delle ipotesi del teorema|Teorema di Weierstrass]] (Teorema 2.5, Lez. 22) la funzione $f$ ammette minimo e massimo assoluti su $[a, b]$. Esistono quindi $x_1, x_2 \in [a, b]$ tali che:
$$
\forall x \in [a, b] : f(x_1) \le f(x) \le f(x_2).
$$

Distinguiamo due casi esaustivi:

1. **Caso 1: entrambi i punti $x_1, x_2$ appartengono alla frontiera $\{a, b\}$** (cioè $x_1, x_2 \in \{a, b\}$).
   Poiché per ipotesi (3) vale $f(a) = f(b)$, si ottiene $f(x_1) = f(x_2) = f(a)$. Dalla catena $f(x_1) \le f(x) \le f(x_2)$ segue allora che $\forall x \in [a, b] : f(x) = f(a)$, ossia $f$ è **costante** su $[a, b]$. Ma la derivata di una funzione costante è identicamente nulla, quindi **ogni** $c \in ]a, b[$ soddisfa $f'(c) = 0$.

2. **Caso 2: almeno uno tra $x_1$ e $x_2$ è interno all'intervallo**, ossia $x_1 \in ]a, b[$ oppure $x_2 \in ]a, b[$.
   Sia $c \in \{x_1, x_2\} \cap ]a, b[$ tale punto interno. Poiché $c$ è punto di minimo o di massimo globale (dunque anche locale) per $f$, è un punto interno a $[a, b]$ ($c \in ]a, b[$), e $f$ è derivabile in $c$ per l'ipotesi (2), il [[Lista 1. Teoremi e risultati con dimostrazione#13. Teorema sulla regola di Fermat|Teorema di Fermat]] (Teorema 2.6, Lez. 30) implica:
$$
f'(c) = 0.
$$

In entrambi i casi abbiamo dimostrato l'esistenza di almeno un punto $c \in ]a, b[$ tale che $f'(c) = 0$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Chiesto frequentissimamente** (`Domanda 1.1`, Appelli 18.01.2023 B, 19.04.2024, 13.09.2024, 02.09.2025, 19.02.2026)!
> - **Attenzione agli intervalli nelle ipotesi:** **continua su $[a, b]$** (chiuso!) e **derivabile su $]a, b[$** (aperto!). La derivabilità agli estremi $a$ e $b$ **NON** è richiesta!
> - **Trabocchetti d'esame ricorrenti (opzionale — 2 punti):**
>   1. $f : [-1, 1] \to \mathbb{R}$, $f(x) = \sqrt{1 - x^2}$ (Appello 19.02.2026): **SÌ**, tutte e 3 le ipotesi di Rolle sono verificate! È continua su $[-1, 1]$, derivabile su $]-1, 1[$ (con $f'(x) = \frac{-x}{\sqrt{1-x^2}}$; la non derivabilità in $\pm 1$ non viola Rolle!) e $f(-1) = 0 = f(1)$.
>   2. $f : [0, 1/\pi] \to \mathbb{R}$, $f(x) = x\operatorname{sen}(1/x)$ per $x \neq 0$, $f(0) = 0$ (Appello 18.01.2023 B): **SÌ**, le ipotesi sono verificate! È continua in $0$ (poiché $|x\operatorname{sen}(1/x)| \le |x| \to 0$) e quindi su $[0, 1/\pi]$, derivabile su $]0, 1/\pi[$, e $f(0) = 0 = f(1/\pi)$.
>   3. $f : [-1, 1] \to \mathbb{R}$, $f(x) = |x|$ (Esempio 2.9 Lez. 30; Appello 02.09.2025): **NO**, perché $f$ non è derivabile in $0 \in ]-1, 1[$ (infatti $f'(x) = \pm 1 \neq 0$ per ogni $x \neq 0$).
>   4. **Rolle iterato (Appello 19.04.2024):** se $f : [0, 1] \to \mathbb{R}$ derivabile ha 3 zeri distinti $x_1 < x_2 < x_3$, applicando Rolle su $[x_1, x_2]$ e su $[x_2, x_3]$ si conclude che $f'$ ha **almeno due zeri** distinti in $]0, 1[$.


---

## 15. Teorema di Lagrange (o del valor medio)

> [!abstract] Enunciato
> **Riferimento:** Lezione 30, Teorema 2.10 (`FdM Lessons 2025.pdf`, p. 315).
>
> - **Ipotesi:** Sia $f : [a, b] \to \mathbb{R}$ ($a, b \in \mathbb{R}$ con $a < b$) una funzione tale che:
>   1. $f$ è **continua** nell'intervallo chiuso e limitato $[a, b]$;
>   2. $f$ è **derivabile** nell'intervallo aperto $]a, b[$.
> - **Tesi:** Esiste almeno un punto $c \in ]a, b[$ tale che:
> $$
> \frac{f(b) - f(a)}{b - a} = f'(c) \qquad \Longleftrightarrow \qquad f(b) - f(a) = f'(c)\,(b - a).
> $$

### Dimostrazione

Consideriamo la funzione affine $\ell : [a, b] \to \mathbb{R}$ il cui grafico è la retta secante passante per i punti $(a, f(a))$ e $(b, f(b))$:
$$
\ell(x) := f(a) + \frac{f(b) - f(a)}{b - a}\,(x - a) \qquad \forall x \in [a, b].
$$
Verifichiamo le proprietà di $\ell$:
- agli estremi dell'intervallo assume gli stessi valori di $f$:
$$
\ell(a) = f(a) + 0 = f(a), \qquad \ell(b) = f(a) + \frac{f(b) - f(a)}{b - a}\,(b - a) = f(b);
$$
- in quanto polinomio di grado $\le 1$, $\ell$ è continua e derivabile su tutto $[a, b]$ con derivata costante:
$$
\forall x \in [a, b] : \ell'(x) = \frac{f(b) - f(a)}{b - a}.
$$

Definiamo ora la funzione ausiliaria $g : [a, b] \to \mathbb{R}$ come la differenza tra $f$ e la secante $\ell$:
$$
g(x) := f(x) - \ell(x) = f(x) - f(a) - \frac{f(b) - f(a)}{b - a}\,(x - a) \qquad \forall x \in [a, b].
$$
Verifichiamo che $g$ soddisfa **tutte** le ipotesi del [[Lista 1. Teoremi e risultati con dimostrazione#14. Teorema di Rolle|Teorema di Rolle]] (Teorema 2.8, Lez. 30):
1. $g$ è **continua su $[a, b]$**, essendo differenza delle due funzioni $f$ e $\ell$ continue su $[a, b]$;
2. $g$ è **derivabile su $]a, b[$**, essendo differenza di $f$ e $\ell$ derivabili su $]a, b[$, con derivata:
$$
\forall x \in ]a, b[ : g'(x) = f'(x) - \ell'(x) = f'(x) - \frac{f(b) - f(a)}{b - a};
$$
3. $g(a) = g(b)$, infatti:
$$
g(a) = f(a) - \ell(a) = 0 \qquad \text{e} \qquad g(b) = f(b) - \ell(b) = 0.
$$

Per il Teorema di Rolle esiste dunque almeno un punto $c \in ]a, b[$ tale che $g'(c) = 0$, ossia:
$$
0 = g'(c) = f'(c) - \frac{f(b) - f(a)}{b - a},
$$
da cui si conclude:
$$
f'(c) = \frac{f(b) - f(a)}{b - a}. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> **Uno dei teoremi più richiesti in assoluto** (`Domanda 1.1` / `1.2` / `5.3`, Appelli 18.01.2023 A, 12.06.2023, 19.02.2024 A/B, 04.11.2024, 23.01.2025 A, 08.04.2025)!
> - **Significato geometrico:** esiste almeno un punto $c \in ]a, b[$ in cui la retta tangente al grafico di $f$ è **parallela** alla corda (secante) passante per $(a, f(a))$ e $(b, f(b))$.
> - **Esercizio ricorrente abbinato (Appelli 04.11.2024 e 08.04.2025):** *Calcolare il punto $c$ di Lagrange per una parabola $f(x) = x^2 + 2x - 3$ su $[1, 2]$ (o $x^2 - 2x - 2$ su $[2, 4]$) e scrivere la retta tangente in $(c, f(c))$.* Si impone $f'(c) = \frac{f(b) - f(a)}{b - a}$ (per ogni parabola $c$ risulta sempre il punto medio $\frac{a+b}{2}$!), e poi si scrive $y = f(c) + f'(c)(x - c)$.
> - **Accoppiata classica d'esame (Appelli 19.02.2024 A e 23.01.2025 A):** Lagrange + [[Lista 1. Teoremi e risultati con dimostrazione#17. Criterio di costanza con dimostrazione diretta dal teorema di Lagrange|Criterio di costanza (Teorema 17)]] nella stessa domanda!

---

## 16. Teorema degli accrescimenti finiti

> [!abstract] Enunciato
> **Riferimento:** Lezione 30, Teorema 3.1 (`FdM Lessons 2025.pdf`, pp. 315–316).
>
> - **Ipotesi:** Sia $I \subset \mathbb{R}$ un **intervallo** e sia $f : I \to \mathbb{R}$ una funzione **continua** su $I$ e **derivabile** nell'interno $\mathring{I}$ di $I$. Supponiamo che la derivata $f'$ sia **limitata** in $\mathring{I}$, ossia che esista una costante $L \ge 0$ tale che:
> $$
> \forall x \in \mathring{I} : |f'(x)| \le L.
> $$
> - **Tesi:** La funzione $f$ è **[[Definizioni, concetti e risultati (senza dimostrazione)#17. Funzioni continue e operazioni con le funzioni continue. Funzioni Lipschitziane. Prolungamento di funzioni continue. Composizione di funzioni continue. Punti di discontinuità eliminabili, di prima e di seconda specie. Continuità delle funzioni monotone|Lipschitziana]]** su $I$ con costante di Lipschitz $L$, ossia:
> $$
> \forall x, y \in I : |f(x) - f(y)| \le L\,|x - y|.
> $$

### Dimostrazione

Siano $x, y \in I$ due punti arbitrari:
- se $x = y$, la disuguaglianza $|f(x) - f(y)| \le L\,|x - y|$ si riduce a $0 \le 0$, banalmente vera;
- poiché entrambi i membri sono simmetrici rispetto allo scambio di $x$ e $y$, possiamo assumere senza perdita di generalità che $x < y$.

Essendo $I$ un **intervallo** e $x, y \in I$ con $x < y$, l'intero intervallo chiuso e limitato $[x, y]$ è contenuto in $I$, e l'intervallo aperto $]x, y[$ è contenuto nell'interno $\mathring{I}$ di $I$.

Consideriamo la restrizione $f|_{[x, y]} : [x, y] \to \mathbb{R}$. Dalle ipotesi su $f$ segue che $f|_{[x, y]}$ è continua su $[x, y]$ e derivabile su $]x, y[$. Pertanto, per il [[Lista 1. Teoremi e risultati con dimostrazione#15. Teorema di Lagrange (o del valor medio)|Teorema di Lagrange]] (Teorema 2.10, Lez. 30), esiste almeno un punto $c \in ]x, y[$ tale che:
$$
\frac{f(y) - f(x)}{y - x} = f'(c).
$$
Poiché $c \in ]x, y[ \subset \mathring{I}$, l'ipotesi di limitatezza di $f'$ su $\mathring{I}$ garantisce $|f'(c)| \le L$. Passando ai valori assoluti otteniamo:
$$
\frac{|f(x) - f(y)|}{|x - y|} = \left|\frac{f(y) - f(x)}{y - x}\right| = |f'(c)| \le L.
$$
Moltiplicando entrambi i membri per $|x - y| > 0$ si ottiene la tesi:
$$
|f(x) - f(y)| \le L\,|x - y|. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> - **Ipotesi fondamentale:** $I$ deve essere un **intervallo** (affinché $[x, y] \subset I$ per ogni $x < y$ in $I$)! Se $A$ è unione di due intervalli disgiunti (es. $A = ]-\infty, 0[ \cup ]0, +\infty[$), una funzione può avere derivata limitata (persino $f' \equiv 0$, come $\operatorname{sgn}(x)$ su $\mathbb{R}^*$) senza essere Lipschitziana su $A$!
> - **Applicazioni pratiche (Esempio 3.2, Lez. 30):**
>   - $\operatorname{sen} : \mathbb{R} \to \mathbb{R}$ e $\cos : \mathbb{R} \to \mathbb{R}$ sono Lipschitziane con $L = 1$ (e quindi **uniformemente continue** su $\mathbb{R}$!), perché $|\cos x| \le 1$ e $|-\operatorname{sen} x| \le 1$ per ogni $x \in \mathbb{R}$ (esempio perfetto per la domanda opzionale di Heine-Cantor su intervalli illimitati!).
>   - $\operatorname{arctg} : \mathbb{R} \to \mathbb{R}$ è Lipschitziana con $L = 1$, perché $\frac{1}{1+x^2} \le 1$.
> - **Collegamento con il Teorema 17:** ponendo $L = 0$ nel Teorema degli accrescimenti finiti si ottiene subito $|f(x) - f(y)| \le 0 \implies f(x) = f(y)$, cioè il criterio di costanza!

---

## 17. Criterio di costanza con dimostrazione diretta dal teorema di Lagrange

> [!abstract] Enunciato
> **Riferimento:** Lezione 30, Corollario 3.3 con seconda dimostrazione (`FdM Lessons 2025.pdf`, p. 316).
>
> - **Ipotesi:** Sia $I \subset \mathbb{R}$ un **intervallo** e sia $f : I \to \mathbb{R}$ una funzione **continua** in $I$ e **derivabile** nell'interno $\mathring{I}$ di $I$.
> - **Tesi:**
> $$
> f \text{ è costante su } I \iff \forall x \in \mathring{I} : f'(x) = 0.
> $$

### Dimostrazione

Dimostriamo entrambe le implicazioni:

#### Implicazione ($\Rightarrow$): $f$ costante su $I \implies \forall x \in \mathring{I} : f'(x) = 0$
Supponiamo che $f$ sia costante su $I$, cioè esista $k \in \mathbb{R}$ tale che $\forall x \in I : f(x) = k$. Fissato un qualunque $x_0 \in \mathring{I}$, il rapporto incrementale è identicamente nullo:
$$
\forall x \in I \setminus \{x_0\} : \frac{f(x) - f(x_0)}{x - x_0} = \frac{k - k}{x - x_0} = 0,
$$
dunque $\displaystyle f'(x_0) = \lim_{x \to x_0} 0 = 0$.

#### Implicazione ($\Leftarrow$): $\forall x \in \mathring{I} : f'(x) = 0 \implies f$ costante su $I$ *(dimostrazione diretta dal Teorema di Lagrange)*
Supponiamo che $\forall t \in \mathring{I} : f'(t) = 0$. Vogliamo provare che per ogni coppia di punti $x, y \in I$ risulta $f(x) = f(y)$.

Siano $x, y \in I$ con $x \neq y$; senza perdita di generalità supponiamo $x < y$. Poiché $I$ è un **intervallo**, l'intervallo chiuso e limitato $[x, y]$ è interamente contenuto in $I$ e l'intervallo aperto $]x, y[$ è contenuto in $\mathring{I}$.

La restrizione $f|_{[x, y]} : [x, y] \to \mathbb{R}$ è continua su $[x, y]$ e derivabile su $]x, y[$. Applicando il [[Lista 1. Teoremi e risultati con dimostrazione#15. Teorema di Lagrange (o del valor medio)|Teorema di Lagrange]] (Teorema 2.10, Lez. 30) a $f|_{[x, y]}$, esiste almeno un punto $c \in ]x, y[$ tale che:
$$
\frac{f(y) - f(x)}{y - x} = f'(c).
$$
Ma $c \in ]x, y[ \subset \mathring{I}$, dunque per ipotesi $f'(c) = 0$. Sostituendo nella relazione precedente si ottiene:
$$
\frac{f(y) - f(x)}{y - x} = 0 \implies f(y) - f(x) = 0 \implies f(x) = f(y).
$$
Fissato un qualunque punto $x_0 \in I$, abbiamo così dimostrato che $\forall x \in I : f(x) = f(x_0)$, cioè $f$ è **costante** su $I$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Chiesto direttamente con Lagrange negli Appelli 19.02.2024 A/B e 23.01.2025 A (`Domanda 1.1b`)!**
> - **Perché l'ipotesi che $I$ sia un INTERVALLO è vitale:** su un insieme che non è un intervallo (es. $\mathbb{R}^* = ]-\infty, 0[ \cup ]0, +\infty[$), la derivata può essere ovunque nulla senza che $f$ sia costante su tutto il dominio (può assumere costanti diverse sui singoli intervalli disgiunti!).
> - **Domande opzionali d'esame (2 punti) risolte proprio con questo criterio:**
>   1. **Identità dell'arcotangente (Esempio 3.4, Lez. 30; Appello 23.01.2025 A):** provare che $\operatorname{arctg} x + \operatorname{arctg}(1/x) = \pi/2$ su $]0, +\infty[$ e $-\pi/2$ su $]-\infty, 0[$. Derivando $f(x) = \operatorname{arctg} x + \operatorname{arctg}(1/x)$ su $\mathbb{R}^*$, si ottiene $f'(x) = \frac{1}{1+x^2} + \frac{1}{1 + 1/x^2}\left(-\frac{1}{x^2}\right) = \frac{1}{1+x^2} - \frac{1}{x^2 + 1} = 0$. Quindi $f$ è costante separatamente su ciascuno dei due intervalli: su $]0, +\infty[$ vale $f(1) = \frac{\pi}{4} + \frac{\pi}{4} = \frac{\pi}{2}$; su $]-\infty, 0[$ vale $f(-1) = -\frac{\pi}{4} - \frac{\pi}{4} = -\frac{\pi}{2}$.
>   2. **Identità trigonometrica astratta (Appello 19.02.2024 A):** date $\psi, \varphi : \mathbb{R} \to \mathbb{R}$ derivabili con $\psi' = \varphi$, $\varphi' = -\psi$, $\psi(0) = 0$, $\varphi(0) = 1$, provare che $\forall x \in \mathbb{R} : \psi(x)^2 + \varphi(x)^2 = 1$. Si definisce $h(x) := \psi(x)^2 + \varphi(x)^2$ su $\mathbb{R}$; derivando si ha $h'(x) = 2\psi(x)\psi'(x) + 2\varphi(x)\varphi'(x) = 2\psi(x)\varphi(x) - 2\varphi(x)\psi(x) = 0$ per ogni $x \in \mathbb{R}$. Poiché $\mathbb{R}$ è un intervallo, $h$ è costante su $\mathbb{R}$ e vale $h(x) = h(0) = \psi(0)^2 + \varphi(0)^2 = 0 + 1 = 1$.
> - **Ruolo chiave:** questo criterio è l'unico ingrediente della dimostrazione del [[Lista 1. Teoremi e risultati con dimostrazione#20. Due primitive su un intervallo differiscono per una costante|Teorema 20 (unicità delle primitive a meno di costanti)]].

---

## 18. Teorema della media integrale

> [!abstract] Enunciato
> **Riferimento:** Lezione 43, Teorema 3.2 (`FdM Lessons 2025.pdf`, p. 452).
>
> - **Ipotesi:** Sia $f \in \mathcal{R}([a, b])$ ($a, b \in \mathbb{R}$ con $a < b$), ossia $f : [a, b] \to \mathbb{R}$ limitata e [[Definizioni, concetti e risultati (senza dimostrazione)#33. Integrale secondo Riemann. Suddivisioni di intervalli e relazione di finezza. Somme inferiori e superiori di una funzione. Definizione di funzione integrabile secondo Riemann e di integrale di Riemann. Criteri di integrabilità. Interpretazione geometrica dell'integrale. Esempi: integrabilità delle funzioni costanti; area di un segmento di parabola; non integrabilità della funzione di Dirichlet. Additività dell'integrale sui sottointervalli|integrabile secondo Riemann]] su $[a, b]$. Poniamo $m := \inf_{[a, b]} f \in \mathbb{R}$ e $M := \sup_{[a, b]} f \in \mathbb{R}$.
> - **Tesi:**
>   1. La [[Definizioni, concetti e risultati (senza dimostrazione)#35. Teorema della media integrale. Funzioni localmente integrabili e integrale orientato. Funzione integrale. Primo teorema fondamentale del calcolo. Funzioni primitive. Esistenza di primitive di funzioni continue. "Unicità" della primitiva a meno di costanti. Secondo teorema fondamentale del calcolo. Integrale indefinito|media integrale]] di $f$ su $[a, b]$ soddisfa le disuguaglianze:
> $$
> m \le \frac{1}{b - a} \int_a^b f \le M.
> $$
>   2. Se inoltre $f$ è **continua** su $[a, b]$, allora esiste almeno un punto $c \in [a, b]$ tale che:
> $$
> \frac{1}{b - a} \int_a^b f = f(c) \qquad \Longleftrightarrow \qquad \int_a^b f = f(c)\,(b - a).
> $$

### Dimostrazione

#### Parte (1): Disuguaglianza per ogni $f \in \mathcal{R}([a, b])$
Per definizione di estremo inferiore $m = \inf_{[a, b]} f$ e di estremo superiore $M = \sup_{[a, b]} f$, vale la doppia disuguaglianza puntuale:
$$
\forall x \in [a, b] : m \le f(x) \le M.
$$
Poiché le funzioni costanti $m$ ed $M$ sono integrabili su $[a, b]$ con integrali $\int_a^b m = m(b - a)$ e $\int_a^b M = M(b - a)$ (Esempio 2.1, Lez. 41), applicando la **[[Definizioni, concetti e risultati (senza dimostrazione)#34. Integrabilità delle funzioni monotone su un intervallo chiuso e limitato. Funzioni uniformemente continue. Teorema di Heine-Cantor sulla uniforme continuità. Oscillazione di una funzione. Integrabilità delle funzioni continue su un intervallo compatto. Integrabilità delle funzioni limitate su un intervallo compatto con un numero finito di punti di discontinuità. Operazioni sulle funzioni integrabili: monotonia e linearità dell'integrale, integrabilità del prodotto e del valore assoluto e disuguaglianza triangolare per gli integrali. Significato geometrico dell'integrale per funzioni di segno qualunque|monotonia dell'integrale]]** (Teorema 2.1, Lez. 42) otteniamo:
$$
m(b - a) = \int_a^b m \le \int_a^b f \le \int_a^b M = M(b - a).
$$
Essendo $b - a > 0$, dividendo tutti i membri per $b - a$ si ricava la prima tesi:
$$
m \le \frac{1}{b - a} \int_a^b f \le M.
$$

#### Parte (2): Esistenza del punto $c \in [a, b]$ nel caso $f$ continua su $[a, b]$
Supponiamo ora che $f$ sia **continua** sull'intervallo compatto $[a, b]$ (quindi automaticamente $f \in \mathcal{R}([a, b])$ per il Teorema 1.5, Lez. 42).
- Per il [[Lista 1. Teoremi e risultati con dimostrazione#8. Teorema di Weierstrass e necessità delle ipotesi del teorema|Teorema di Weierstrass]] (Teorema 2.5, Lez. 22), $f$ ammette minimo e massimo assoluti su $[a, b]$, quindi $m = \min_{[a, b]} f$ e $M = \max_{[a, b]} f$ sono due valori **effettivamente assunti** da $f$ (esistono $x_1, x_2 \in [a, b]$ tali che $f(x_1) = m$ e $f(x_2) = M$).
- Per la Parte (1) appena dimostrata, il numero reale $\mu := \frac{1}{b - a} \int_a^b f$ soddisfa $f(x_1) = m \le \mu \le M = f(x_2)$, ossia $\mu \in [f(x_1), f(x_2)]$.
- Pertanto, per il [[Lista 1. Teoremi e risultati con dimostrazione#7. Teorema dei valori intermedi di Bolzano (1ª e 2ª forma)|Teorema dei valori intermedi di Bolzano]] (Teorema 3.6, Lez. 21), esiste almeno un punto $c \in [a, b]$ tale che:
$$
f(c) = \mu = \frac{1}{b - a} \int_a^b f. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> **Chiesto molto spesso** (`Domanda 1.1` / `1.4`: Appelli 18.01.2023 A, 19.04.2024, 13.02.2025)!
> - **Attenzione a non dimenticare la Parte (1)!** Il Teorema 3.2 ha **due parti**: (1) $m \le \frac{1}{b-a}\int_a^b f \le M$ per ogni $f \in \mathcal{R}([a, b])$, e (2) esistenza di $c \in [a, b]$ con $f(c) = \frac{1}{b-a}\int_a^b f$ se $f$ è **continua** (dove entrano in gioco **Weierstrass + Bolzano**). Senza la continuità, la Parte (2) può fallire (es. $f(x) = \operatorname{sgn}(x)$ su $[-1, 1]$ ha media integrale $0$, ma $f(x) = 1$ su $[0, 1]$ e $-1$ su $[-1, 0[$ se modificata in $0$ a $1$ non assume mai $0$!).
> - **Raffinamento (Osservazione 3.3, Lez. 43):** in effetti $c$ si può sempre scegliere nell'aperto $]a, b[$ (se $\mu = m$ oppure $\mu = M$, allora $\int_a^b (f - m) = 0$ con $f - m \ge 0$ continua implica $f \equiv m$, quindi va bene qualunque $c \in ]a, b[$; se $m < \mu < M$, per Bolzano esiste $c \in ]a, b[$).
> - **Domande opzionali d'esame ricorrenti:**
>   1. *Appello 18.01.2023 A:* se $f : [a, b] \to \mathbb{R}$ è continua e $\int_a^b f = 0$, cosa si può dire sull'equazione $f(x) = 0$? Per il Teorema della media integrale esiste $c \in [a, b]$ tale che $f(c) = \frac{1}{b-a}\int_a^b f = 0$, quindi l'equazione ha **almeno una soluzione** in $[a, b]$.
>   2. *Appello 19.04.2024:* se $f$ continua su $[-1, 2]$ ha $\int_{-1}^2 f = 6$, allora $\exists c \in [-1, 2]$ con $f(c) = \frac{6}{2 - (-1)} = 2$.
>   3. *Appello 13.02.2025:* affinché per $f$ continua su $[1, 4]$ esista sicuramente $c \in [1, 4]$ con $f(c) = 3$, basta che $\int_1^4 f = 3 \cdot (4 - 1) = 9$.

---

## 19. Primo teorema fondamentale del calcolo

> [!abstract] Enunciato
> **Riferimento:** Lezione 44, Teorema 1.1 — dimostrazione richiesta dalla Lista 1: **solo affermazione (ii)** (`FdM Lessons 2025.pdf`, pp. 459–460).
>
> - **Ipotesi:** Siano $I \subset \mathbb{R}$ un intervallo, $f : I \to \mathbb{R}$ una funzione **localmente integrabile secondo Riemann** su $I$, $a \in I$ un punto fissato, e $F : I \to \mathbb{R}$ la **[[Definizioni, concetti e risultati (senza dimostrazione)#35. Teorema della media integrale. Funzioni localmente integrabili e integrale orientato. Funzione integrale. Primo teorema fondamentale del calcolo. Funzioni primitive. Esistenza di primitive di funzioni continue. "Unicità" della primitiva a meno di costanti. Secondo teorema fondamentale del calcolo. Integrale indefinito|funzione integrale]]** di $f$ di punto iniziale $a$:
> $$
> F(x) := \int_a^x f \qquad \forall x \in I.
> $$
> - **Tesi:**
>   - *(i)* $F$ è continua su $I$.
>   - *(ii)* **Se $f$ è continua in $I$** *(più in generale, in ogni punto $x \in I$ in cui $f$ è continua)*, allora $F$ è **derivabile** in $I$ e vale:
> $$
> \forall x \in I : F'(x) = f(x).
> $$

### Dimostrazione *(affermazione (ii))*

Fissiamo un punto arbitrario $x \in I$. Per dimostrare che $F$ è derivabile in $x$ con $F'(x) = f(x)$, dobbiamo provare che:
$$
\lim_{h \to 0} \frac{F(x + h) - F(x)}{h} = f(x)
$$
(dove il limite è inteso per $h \neq 0$ tali che $x + h \in I$; se $x$ è un estremo di $I$, il limite è unilaterale verso l'interno di $I$).

Sia quindi $h \in \mathbb{R} \setminus \{0\}$ tale che $x + h \in I$.

1. **Riscrittura del rapporto incrementale mediante l'additività dell'integrale orientato:** per l'additività di Chasles dell'integrale orientato (Proposizione 4.3 e Osservazione 4.6, Lez. 43), si ha $F(x + h) - F(x) = \int_a^{x+h} f - \int_a^x f = \int_x^{x+h} f$. Pertanto il rapporto incrementale di $F$ in $x$ è:
$$
\frac{F(x + h) - F(x)}{h} = \frac{1}{h} \int_x^{x+h} f.
$$
   Notiamo che questa formula vale sia per $h > 0$ sia per $h < 0$, infatti se $h < 0$ si ha $x + h < x$ e:
$$
\frac{1}{h} \int_x^{x+h} f = \frac{1}{h} \left(-\int_{x+h}^{x} f\right) = \frac{1}{x - (x + h)} \int_{x+h}^{x} f,
$$
   che è esattamente la **media integrale** di $f$ sull'intervallo chiuso di estremi $x$ e $x + h$ (Osservazione 4.4, Lez. 43)!

2. **Applicazione del Teorema della media integrale:** poiché $f$ è **continua** sull'intervallo compatto di estremi $x$ e $x + h$ (ossia $[x, x + h]$ se $h > 0$, oppure $[x + h, x]$ se $h < 0$), per il [[Lista 1. Teoremi e risultati con dimostrazione#18. Teorema della media integrale|Teorema della media integrale]] (Teorema 3.2 e Osservazione 4.4, Lez. 43) esiste almeno un punto $c(h) \in I$, dipendente da $h$ e **compreso tra $x$ e $x + h$**, tale che:
$$
\frac{F(x + h) - F(x)}{h} = \frac{1}{h} \int_x^{x+h} f = f\big(c(h)\big).
$$

3. **Passaggio al limite per $h \to 0$:** poiché $c(h)$ è compreso tra $x$ e $x + h$, vale la stima:
$$
0 \le |c(h) - x| \le |h|.
$$
   Poiché $\lim_{h \to 0} |h| = 0$, per il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema dei carabinieri]] si ottiene:
$$
\lim_{h \to 0} c(h) = x.
$$
   Infine, poiché $f$ è **continua** in $x$, applicando il teorema sul limite delle funzioni composte con funzione esterna continua ([[Definizioni, concetti e risultati (senza dimostrazione)#17. Funzioni continue e operazioni con le funzioni continue. Funzioni Lipschitziane. Prolungamento di funzioni continue. Composizione di funzioni continue. Punti di discontinuità eliminabili, di prima e di seconda specie. Continuità delle funzioni monotone|Lez. 20]]) otteniamo:
$$
\lim_{h \to 0} \frac{F(x + h) - F(x)}{h} = \lim_{h \to 0} f\big(c(h)\big) = f(x).
$$

Ciò prova che $F$ è derivabile in ogni punto $x \in I$ e che $F'(x) = f(x)$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Chiesto spessissimo** (`Domanda 1.2` / `1.3`: Appelli 07.02.2023 B, 01.09.2023, 19.02.2024 A/B, 12.06.2024, 04.11.2024, 08.04.2025, 03.06.2025, 19.01.2026)!
> - **Dettaglio che garantisce il 30 e lode:** giustificare esplicitamente il caso $h < 0$ (usando la definizione di integrale orientato $\frac{1}{h}\int_x^{x+h} f = \frac{1}{-h}\int_{x+h}^x f$) prima di applicare il Teorema della media integrale, e citare il Teorema dei carabinieri per $c(h) \to x$ + la continuità di $f$ per $f(c(h)) \to f(x)$!
> - **Domande opzionali d'esame ricorrenti sulla funzione integrale:**
>   1. *Se $f$ è continua e **crescente** su $I$, cosa si può dire di $F$?* (Appello 03.06.2025, 3 punti): per il 1° TFC, $F$ è derivabile con $F' = f$; poiché $F' = f$ è crescente, per il criterio di convessità per funzioni derivabili ([[Definizioni, concetti e risultati (senza dimostrazione)#29. Definizione di funzioni convesse. Operazioni che preservano la convessità. Derivabilità e continuità delle funzioni convesse nell'interno dell'intervallo di definizione. Criterio di convessità per funzioni derivabili e per funzioni due volte derivabili. Punti di flesso e criteri per i flessi per funzioni derivabili e per funzioni due volte derivabili|Teorema 3.1, Lez. 33]]) **$F$ è convessa** su $I$!
>   2. *Se $f$ è continua e **positiva** ($f \ge 0$), cosa si può dire di $F$?* (Appello 07.02.2023 B): $F' = f \ge 0 \implies F$ è **crescente** su $I$.
>   3. *Conseguenza immediata (Corollario 2.2, Lez. 44):* ogni funzione continua su un intervallo $I$ ammette almeno una primitiva (proprio la sua funzione integrale $F(x) = \int_a^x f$!).

---

## 20. Due primitive su un intervallo differiscono per una costante

> [!abstract] Enunciato
> **Riferimento:** Lezione 44, Proposizione 2.4 (`FdM Lessons 2025.pdf`, p. 461).
>
> - **Ipotesi:** Sia $I \subset \mathbb{R}$ un **intervallo**, $f : I \to \mathbb{R}$ una funzione, e siano $F, G : I \to \mathbb{R}$ due **[[Definizioni, concetti e risultati (senza dimostrazione)#35. Teorema della media integrale. Funzioni localmente integrabili e integrale orientato. Funzione integrale. Primo teorema fondamentale del calcolo. Funzioni primitive. Esistenza di primitive di funzioni continue. "Unicità" della primitiva a meno di costanti. Secondo teorema fondamentale del calcolo. Integrale indefinito|primitive]]** di $f$ in $I$ (cioè $F$ e $G$ sono derivabili in $I$ e $\forall x \in I : F'(x) = f(x)$ e $G'(x) = f(x)$).
> - **Tesi:** Esiste una costante $c \in \mathbb{R}$ tale che:
> $$
> \forall x \in I : G(x) = F(x) + c.
> $$

### Dimostrazione

Definiamo la funzione differenza $H : I \to \mathbb{R}$ ponendo:
$$
H(x) := G(x) - F(x) \qquad \forall x \in I.
$$
Poiché $F$ e $G$ sono derivabili in tutto l'intervallo $I$, la loro differenza $H$ è anch'essa derivabile (e quindi continua) in tutto $I$, e per linearità della derivata si ha:
$$
\forall x \in I : H'(x) = G'(x) - F'(x) = f(x) - f(x) = 0.
$$
In particolare, $H$ è continua su $I$ e derivabile con derivata identicamente nulla in $\mathring{I}$. Poiché $I$ è un **intervallo**, per il [[Lista 1. Teoremi e risultati con dimostrazione#17. Criterio di costanza con dimostrazione diretta dal teorema di Lagrange|Criterio di costanza]] (Corollario 3.3, Lez. 30, conseguenza diretta del Teorema di Lagrange) la funzione $H$ è **costante** su $I$.

Esiste dunque un numero reale $c \in \mathbb{R}$ tale che $\forall x \in I : H(x) = c$, ossia:
$$
\forall x \in I : G(x) - F(x) = c \iff G(x) = F(x) + c. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> **Chiesto esplicitamente negli Appelli 12.06.2023 (`Domanda 1.2c`), 13.09.2024 (`Domanda 1.4`) e 02.09.2025!**
> - **Domanda opzionale ricorrente (Appelli 12.06.2023 e 13.09.2024):** *Se $f$ è definita su un'unione di due intervalli disgiunti (non su un singolo intervallo), è sempre vero che due sue primitive differiscono per una costante?*
>   **NO!** Controesempio da ricordare a memoria: $f : \mathbb{R} \setminus \{0\} \to \mathbb{R}$, $f(x) = \frac{1}{x}$ (dominio $]-\infty, 0[ \cup ]0, +\infty[$). Le funzioni
>   $$
>   F(x) = \log|x| \qquad \text{e} \qquad G(x) = \begin{cases} \log x & \text{se } x > 0, \\ \log(-x) - 1 & \text{se } x < 0, \end{cases}
>   $$
>   sono entrambe primitive di $1/x$ su $\mathbb{R} \setminus \{0\}$, ma $G(x) - F(x)$ vale $0$ su $]0, +\infty[$ e $-1$ su $]-\infty, 0[$: non è costante sull'intero dominio (lo è solo separatamente su ciascun intervallo!).
> - **Nota di completezza:** se la domanda d'esame vale molti punti, conviene esplicitare in 3 righe anche il passaggio dal Teorema di Lagrange (come nella dimostrazione del Teorema 17) invece di citare solo "quindi $H$ è costante"!

---

## 21. Secondo teorema fondamentale del calcolo

> [!abstract] Enunciato
> **Riferimento:** Lezione 44, Teorema 2.6 (`FdM Lessons 2025.pdf`, p. 462).
>
> - **Ipotesi:** Siano $I \subset \mathbb{R}$ un intervallo, $f : I \to \mathbb{R}$ una funzione **continua** su $I$, e $F : I \to \mathbb{R}$ una qualunque **primitiva** di $f$ in $I$ (cioè $F$ derivabile in $I$ con $\forall x \in I : F'(x) = f(x)$).
> - **Tesi:** Per ogni coppia di punti $a, b \in I$ (in qualunque ordine, intendendo l'integrale orientato) vale la formula di Newton-Leibniz:
> $$
> \int_a^b f = F(b) - F(a) = \big[F(x)\big]_a^b.
> $$

### Dimostrazione

Fissiamo due punti arbitrari $a, b \in I$, e consideriamo la [[Definizioni, concetti e risultati (senza dimostrazione)#35. Teorema della media integrale. Funzioni localmente integrabili e integrale orientato. Funzione integrale. Primo teorema fondamentale del calcolo. Funzioni primitive. Esistenza di primitive di funzioni continue. "Unicità" della primitiva a meno di costanti. Secondo teorema fondamentale del calcolo. Integrale indefinito|funzione integrale]] $G : I \to \mathbb{R}$ di $f$ con punto iniziale $a$:
$$
G(x) := \int_a^x f \qquad \forall x \in I.
$$
Osserviamo immediatamente che $G(a) = \int_a^a f = 0$.

1. Poiché $f$ è **continua** sull'intervallo $I$, per il [[Lista 1. Teoremi e risultati con dimostrazione#19. Primo teorema fondamentale del calcolo|Primo teorema fondamentale del calcolo]] (Teorema 1.1(ii), Lez. 44) la funzione $G$ è derivabile su $I$ e $\forall x \in I : G'(x) = f(x)$, cioè **$G$ è una primitiva di $f$ in $I$**.
2. D'altra parte, per ipotesi anche **$F$ è una primitiva di $f$ in $I$**. Essendo $I$ un intervallo, per la [[Lista 1. Teoremi e risultati con dimostrazione#20. Due primitive su un intervallo differiscono per una costante|Proposizione 2.4 della Lez. 44]] (Teorema 20) due primitive di $f$ su $I$ differiscono per una costante: esiste cioè $c \in \mathbb{R}$ tale che:
$$
\forall x \in I : G(x) = F(x) + c.
$$
3. Valutando tale identità nei punti $x = b$ e $x = a$ e sottraendo membro a membro (la costante $c$ si elide!), otteniamo:
$$
F(b) - F(a) = \big(F(b) + c\big) - \big(F(a) + c\big) = G(b) - \underbrace{G(a)}_{= 0} = G(b) = \int_a^b f.
$$

Resta così dimostrato che $\displaystyle \int_a^b f = F(b) - F(a)$ per ogni $a, b \in I$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Catena logica d'oro (Teoremi 18 → 19 → 20 → 21):** notare come il 2° TFC sintetizzi l'intera teoria del calcolo integrale:
>   - [[Lista 1. Teoremi e risultati con dimostrazione#18. Teorema della media integrale|Media integrale (18)]] $\implies$ [[Lista 1. Teoremi e risultati con dimostrazione#19. Primo teorema fondamentale del calcolo|1° TFC (19)]] (costruisce la primitiva $G(x) = \int_a^x f$);
>   - [[Lista 1. Teoremi e risultati con dimostrazione#15. Teorema di Lagrange (o del valor medio)|Lagrange (15)]] $\implies$ [[Lista 1. Teoremi e risultati con dimostrazione#17. Criterio di costanza con dimostrazione diretta dal teorema di Lagrange|Costanza (17)]] $\implies$ [[Lista 1. Teoremi e risultati con dimostrazione#20. Due primitive su un intervallo differiscono per una costante|Unicità primitive (20)]] ($G = F + c$);
>   - 1° TFC + Unicità primitive $\implies$ **2° TFC (21)** ($\int_a^b f = F(b) - F(a)$)!
> - **Errore frequente negli esercizi di calcolo (`Esercizio 2.4`):** prima di applicare $\int_a^b f = F(b) - F(a)$, assicurarsi che $f$ sia effettivamente definita e continua su tutto l'intervallo $[a, b]$! Se $f$ ha una singolarità in un punto interno $c \in ]a, b[$ (es. $\int_{-1}^1 \frac{1}{x^2}\,dx$), applicare meccanicamente $[-1/x]_{-1}^1 = -2$ è un **errore grave** (l'integrale in realtà diverge a $+\infty$, perché $0 \notin \operatorname{dom}(f)$ e $I$ deve essere un intervallo di continuità di $f$!).
> - **Versione rafforzata (Teorema 5.1, Lez. 44, nei Complementi):** la formula $\int_a^b f = F(b) - F(a)$ resta valida anche se $f$ non è continua, purché $f \in \mathcal{R}([a, b])$ e $F$ sia una primitiva di $f$ su $[a, b]$ (si dimostra con Lagrange sui sottointervalli di una suddivisione $P$, ottenendo $s(f, P) \le F(b) - F(a) \le S(f, P)$ per ogni $P$).
