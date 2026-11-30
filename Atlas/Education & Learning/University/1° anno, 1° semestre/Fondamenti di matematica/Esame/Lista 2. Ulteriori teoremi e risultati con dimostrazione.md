---
corso: Fondamenti di Matematica (Canale I, Ingegneria Informatica e Automatica, Sapienza)
tipo: Lista 2 — Ulteriori teoremi e risultati con dimostrazione
fonte: FdM Lessons 2025 (Prof. Saverio Salzo), Lista argomenti esame, Appelli e Risposte Appelli 2023-2026
tags:
  - analisi-matematica
  - fondamenti-di-matematica
  - esame
  - dimostrazioni
  - lista-2
---

# Lista 2. Ulteriori teoremi e risultati con dimostrazione

> [!info] Nota metodologica
> Questa nota raccoglie le 16 dimostrazioni della *Lista 2* di `Lista argomenti esame.pdf`, fedeli alle definizioni, convenzioni e dimostrazioni di `FdM Lessons 2025.pdf` (Prof. Saverio Salzo) e allo standard di `Risposte Appelli/`. Ogni richiamo a definizioni o a teoremi della Lista 1 è collegato tramite wikilink.

---

## 1. Disuguaglianza di Bernoulli

> [!abstract] Enunciato
> **Riferimento:** Lezione 7, Proposizione 2.9 (`FdM Lessons 2025.pdf`, pp. 57–58; in `Lista argomenti esame.pdf` citata come "Lez. 6").
>
> - **Ipotesi:** Sia $x \in \mathbb{R}$ tale che $x \ge -1$ (con la convenzione $0^0 = 1$).
> - **Tesi:**
> $$
> \forall n \in \mathbb{N} : (1 + x)^n \ge 1 + nx.
> $$

### Dimostrazione

Dimostriamo l'enunciato mediante il **[[Definizioni, concetti e risultati (senza dimostrazione)#2. Principio di induzione e disuguaglianza di Bernoulli|Principio di induzione]]** (Teorema 5.5, Lez. 6). Fissato $x \in \mathbb{R}$ con $x \ge -1$, consideriamo il predicato:
$$
P(n) : (1 + x)^n \ge 1 + nx \qquad (n \in \mathbb{N}).
$$

1. **Base dell'induzione ($n = 0$):**
   Per $n = 0$ (usando la convenzione $0^0 = 1$ nel caso $x = -1$) si ha:
$$
(1 + x)^0 = 1 = 1 + 0 \cdot x,
$$
   dunque $P(0)$ è vera.

2. **Passo induttivo ($P(n) \implies P(n + 1)$):**
   Sia $n \in \mathbb{N}$ fissato e supponiamo vera l'ipotesi induttiva $P(n)$:
$$
(1 + x)^n \ge 1 + nx.
$$
   Poiché per ipotesi $x \ge -1$, risulta $1 + x \ge 0$. Moltiplicando entrambi i membri della disuguaglianza induttiva per la quantità positiva $1 + x \ge 0$ (il verso della disuguaglianza si conserva!), otteniamo:
$$
(1 + x)^{n+1} = (1 + x)(1 + x)^n \ge (1 + x)(1 + nx).
$$
   Sviluppando il prodotto al secondo membro e osservando che $n \ge 0$ e $x^2 \ge 0$ implicano $n x^2 \ge 0$, si ha:
$$
(1 + x)(1 + nx) = 1 + nx + x + nx^2 = 1 + (n + 1)x + \underbrace{nx^2}_{\ge 0} \ge 1 + (n + 1)x.
$$
   Per transitività della relazione d'ordine segue:
$$
(1 + x)^{n+1} \ge 1 + (n + 1)x,
$$
   ossia $P(n + 1)$ è vera.

Per il Principio di induzione, $P(n)$ è vera per ogni $n \in \mathbb{N}$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Perché serve esattamente $x \ge -1$?** Nel passo induttivo si moltiplicano entrambi i membri per $(1 + x)$: affinché il verso del $\ge$ **non si inverta**, è essenziale che $1 + x \ge 0 \iff x \ge -1$! Per $x < -1$ la disuguaglianza può fallire (es. $x = -3$, $n = 3$: $(1 - 3)^3 = -8$, mentre $1 + 3(-3) = -8$; per $x = -3$, $n = 5$: $(-2)^5 = -32 < -14 = 1 + 5(-3)$!).
> - **Applicazioni fondamentali nel corso:**
>   1. **Corollario 2.10 (Lez. 7):** $\forall n \in \mathbb{N} : 2^n = (1 + 1)^n \ge 1 + n > n$.
>   2. **Limite della successione geometrica $q^n$ per $q > 1$:** posto $q = 1 + c$ con $c > 0$, $q^n = (1 + c)^n \ge 1 + nc \to +\infty$.
>   3. **Stime nelle serie (Lez. 27):** $3^n = (1 + 2)^n \ge 1 + 2n \ge n$, quindi $3^n - n \ge 0$.

---

## 2. Proposizione sulla caratterizzazione degli insiemi contigui

> [!abstract] Enunciato
> **Riferimento:** Lezione 8, Proposizione 2.2 (`FdM Lessons 2025.pdf`, p. 70; richiamata in Lez. 40, Proposizione 1.1, p. 412).
>
> - **Ipotesi:** Siano $A, B \subset \mathbb{R}$ due insiemi non vuoti e **[[Definizioni, concetti e risultati (senza dimostrazione)#5. Insiemi separati e elementi separatori in $\mathbb{R}$. Insiemi contigui e caratterizzazione della contiguità in $\mathbb{R}$|separati]]**, ossia tali che $A \le B$ ($\forall a \in A,\ \forall b \in B : a \le b$).
> - **Tesi:** Le seguenti affermazioni sono equivalenti:
>   - *(i)* Gli insiemi $A$ e $B$ sono **contigui** (ossia ammettono un unico elemento separatore, equivalente a $\sup A = \inf B$);
>   - *(ii)* $\forall \varepsilon > 0,\ \exists a \in A,\ \exists b \in B$ tali che $b - a < \varepsilon$.

### Dimostrazione

Osserviamo preliminarmente che, essendo $A$ e $B$ non vuoti e separati ($A \le B$), $A$ è limitato superiormente (ogni $b \in B$ è maggiorante di $A$) e $B$ è limitato inferiormente (ogni $a \in A$ è minorante di $B$). Per l'[[Definizioni, concetti e risultati (senza dimostrazione)#4. Forme equivalenti dell'assioma di completezza di $\mathbb{R}$ e proprietà di Archimede|assioma di completezza di $\mathbb{R}$]], esistono finiti $\sup A \in \mathbb{R}$ e $\inf B \in \mathbb{R}$, e vale sempre:
$$
\forall a \in A,\ \forall b \in B : a \le \sup A \le \inf B \le b.
$$
Inoltre, richiamiamo il lemma preliminare (Osservazione 2.1, Lez. 8): se $x \in \mathbb{R}_+$ ($x \ge 0$) soddisfa $\forall \varepsilon > 0 : x \le \varepsilon$, allora $x = 0$ (infatti se fosse $x > 0$, scegliendo $\varepsilon = x/2 > 0$ si avrebbe la contraddizione $x \le x/2 < x$).

#### Implicazione $(i) \implies (ii)$
Supponiamo che $A$ e $B$ siano contigui, ossia che esista $\lambda \in \mathbb{R}$ tale che $\lambda = \sup A = \inf B$. Fissiamo un arbitrario $\varepsilon > 0$.
- Poiché $\lambda = \sup A$ e $\lambda - \frac{\varepsilon}{2} < \lambda$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#3. Massimi, minimi, maggioranti, minoranti, insiemi limitati superiormente e inferiormente in $\mathbb{R}$. Estremo superiore e inferiore in $\mathbb{R}$ con le due proprietà caratteristiche|seconda proprietà caratteristica dell'estremo superiore]] esiste $a \in A$ tale che:
$$
a > \lambda - \frac{\varepsilon}{2} \iff -a < \frac{\varepsilon}{2} - \lambda.
$$
- Poiché $\lambda = \inf B$ e $\lambda + \frac{\varepsilon}{2} > \lambda$, per la seconda proprietà caratteristica dell'estremo inferiore esiste $b \in B$ tale che:
$$
b < \lambda + \frac{\varepsilon}{2}.
$$
Sommando membro a membro le due disuguaglianze otteniamo:
$$
b - a < \left(\lambda + \frac{\varepsilon}{2}\right) + \left(\frac{\varepsilon}{2} - \lambda\right) = \varepsilon.
$$
Ciò prova $(ii)$.

#### Implicazione $(ii) \implies (i)$
Supponiamo che valga $(ii)$. Fissiamo un arbitrario $\varepsilon > 0$: per ipotesi esistono $a \in A$ e $b \in B$ tali che $b - a < \varepsilon$. Poiché $a \le \sup A \le \inf B \le b$, si ha la catena di disuguaglianze:
$$
0 \le \inf B - \sup A \le b - a < \varepsilon.
$$
Dunque il numero positivo $x := \inf B - \sup A \ge 0$ soddisfa $0 \le x < \varepsilon$ per **ogni** $\varepsilon > 0$. Per l'Osservazione 2.1 della Lez. 8 segue necessariamente $\inf B - \sup A = 0$, ossia $\sup A = \inf B$: gli insiemi $A$ e $B$ sono contigui. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Passaggio chiave:** nel verso $(i) \implies (ii)$ scegliere $\varepsilon/2$ (non $\varepsilon$) in ciascuna delle due proprietà caratteristiche affinché la somma faccia esattamente $\varepsilon$! Nel verso $(ii) \implies (i)$ giustificare esplicitamente perché $0 \le \inf B - \sup A < \varepsilon\ (\forall \varepsilon > 0)$ implica $\inf B = \sup A$ (Osservazione 2.1).
> - **Ruolo strutturale nel programma:** questa proposizione è il pilastro dimostrativo diretto del [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#13. Teorema sui criteri di integrabilità secondo Riemann|Teorema 13 (criteri di integrabilità secondo Riemann)]], applicato agli insiemi separati $A = \{s(f, P)\}$ e $B = \{S(f, P)\}$!

---

## 3. Teorema di unicità del limite

> [!abstract] Enunciato
> **Riferimento:** Lezione 13, Teorema 2.4 (`FdM Lessons 2025.pdf`, pp. 126–127).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$, e $x_0 \in \overline{\mathbb{R}}$ un [[Definizioni, concetti e risultati (senza dimostrazione)#11. Punti di aderenza e punti di accumulazione. Chiusura di un insieme e insiemi chiusi|punto di accumulazione]] per $A$ in $\overline{\mathbb{R}}$.
> - **Tesi:** Esiste **al più un solo** elemento $\ell \in \overline{\mathbb{R}}$ tale che $\displaystyle \lim_{x \to x_0} f(x) = \ell$ (cioè se $\lim_{x \to x_0} f(x) = \ell_1$ e $\lim_{x \to x_0} f(x) = \ell_2$, allora necessariamente $\ell_1 = \ell_2$).

### Dimostrazione

Procediamo **per assurdo**. Supponiamo che esistano due limiti distinti $\ell_1, \ell_2 \in \overline{\mathbb{R}}$ con $\ell_1 \neq \ell_2$ tali che:
$$
\lim_{x \to x_0} f(x) = \ell_1 \qquad \text{e} \qquad \lim_{x \to x_0} f(x) = \ell_2.
$$

1. **Separazione degli intorni di $\ell_1$ e $\ell_2$:** poiché $\ell_1 \neq \ell_2$ in $\overline{\mathbb{R}}$, per la **proprietà di separazione (di Hausdorff)** degli intorni in $\overline{\mathbb{R}}$ (Proposizione 1.3, Lez. 13) esistono un intorno $V_1$ di $\ell_1$ e un intorno $V_2$ di $\ell_2$ tali che:
$$
V_1 \cap V_2 = \emptyset.
$$
   *(Esplicitamente: se $\ell_1, \ell_2 \in \mathbb{R}$, basta prendere $r = \frac{|\ell_1 - \ell_2|}{2} > 0$, $V_1 = ]\ell_1 - r, \ell_1 + r[$ e $V_2 = ]\ell_2 - r, \ell_2 + r[$; se uno dei due è $\pm\infty$, ad esempio $\ell_1 \in \mathbb{R}$ e $\ell_2 = +\infty$, basta $V_1 = ]\ell_1 - 1, \ell_1 + 1[$ e $V_2 = ]\ell_1 + 1, +\infty]$; se $\ell_1 = -\infty$ e $\ell_2 = +\infty$, basta $V_1 = [-\infty, 0[$ e $V_2 = ]0, +\infty]$.)*

2. **Applicazione della definizione generale di limite:** per la [[Definizioni, concetti e risultati (senza dimostrazione)#12. Definizione di limite: generale (con intorni) e particolare per i vari casi che $x_0$ e $\ell$ siano finiti o $\pm\infty$. Limite di una restrizione di una funzione e criterio per provare che un limite non esiste. Limite destro e limite sinistro|definizione generale di limite]]:
   - da $\lim_{x \to x_0} f(x) = \ell_1$ segue che in corrispondenza di $V_1$ esiste un intorno $U_1$ di $x_0$ tale che:
$$
\forall x \in U_1 \cap A_{x_0} : f(x) \in V_1;
$$
   - da $\lim_{x \to x_0} f(x) = \ell_2$ segue che in corrispondenza di $V_2$ esiste un intorno $U_2$ di $x_0$ tale che:
$$
\forall x \in U_2 \cap A_{x_0} : f(x) \in V_2.
$$

3. **Intersezione degli intorni e contraddizione:** poniamo $U := U_1 \cap U_2$, che è anch'esso un intorno di $x_0$ in $\overline{\mathbb{R}}$. Poiché per ipotesi $x_0$ è **punto di accumulazione** per $A$, l'insieme $U \cap A_{x_0}$ è **non vuoto**: esiste dunque almeno un punto $\bar{x} \in U \cap A_{x_0}$.
   Poiché $\bar{x} \in U_1 \cap A_{x_0}$ e $\bar{x} \in U_2 \cap A_{x_0}$, valgono simultaneamente $f(\bar{x}) \in V_1$ e $f(\bar{x}) \in V_2$, ovvero:
$$
f(\bar{x}) \in V_1 \cap V_2 \implies V_1 \cap V_2 \neq \emptyset.
$$
   Ciò contraddice la condizione $V_1 \cap V_2 = \emptyset$. Pertanto l'ipotesi $\ell_1 \neq \ell_2$ è assurda e deve essere $\ell_1 = \ell_2$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Perché è essenziale che $x_0$ sia punto di accumulazione per $A$?** Proprio per garantire che $U \cap A_{x_0} \neq \emptyset$! Se $x_0$ fosse un punto isolato di $A$ (non di accumulazione), esisterebbe un intorno $U$ con $U \cap A_{x_0} = \emptyset$, e la condizione $\forall x \in U \cap A_{x_0} : f(x) \in V$ sarebbe vacuamente soddisfatta per *ogni* $\ell \in \overline{\mathbb{R}}$, facendo crollare l'unicità!
> - **Uso frequente:** questo teorema è richiamato direttamente in [[Lista 1. Teoremi e risultati con dimostrazione#6. Teorema degli zeri di Bolzano e necessità delle ipotesi del teorema|Bolzano]], [[Lista 1. Teoremi e risultati con dimostrazione#8. Teorema di Weierstrass e necessità delle ipotesi del teorema|Weierstrass]] e nel criterio di non esistenza del limite tramite restrizioni o sottosuccessioni.

---

## 4. Limite $\lim_{x \to 0} \frac{\operatorname{sen} x}{x} = 1$

> [!abstract] Enunciato
> **Riferimento:** Lezione 16, Esempio 3.10 (`FdM Lessons 2025.pdf`, pp. 159–160).
>
> - **Ipotesi:** Si considerino le funzioni trigonometriche $\operatorname{sen} x$ e $\cos x$ (con $x$ misurato in radianti).
> - **Tesi:**
> $$
> \lim_{x \to 0} \operatorname{sen} x = 0, \qquad \lim_{x \to 0} \cos x = 1, \qquad \lim_{x \to 0} \frac{\operatorname{sen} x}{x} = 1.
> $$

### Dimostrazione

#### Passo 1 — Disuguaglianza geometrica fondamentale su $]0, \pi/2[$
Consideriamo la circonferenza goniometrica centrata nell'origine $O$ di raggio $1$ e un angolo $x \in ]0, \pi/2[$. Siano $A = (1, 0)$, $B = (\cos x, \operatorname{sen} x)$ il punto sulla circonferenza corrispondente all'angolo $x$, e $C = (1, \operatorname{tg} x)$ l'intersezione della semiretta $OB$ con la tangente verticale in $A$. Poiché il triangolo $OAB$ è contenuto nel settore circolare $OAB$, che a sua volta è contenuto nel triangolo rettangolo $OAC$, vale la catena di disuguaglianze tra le rispettive aree:
$$
\operatorname{Area}(\triangle OAB) = \frac{1 \cdot \operatorname{sen} x}{2} < \operatorname{Area}(\text{settore } OAB) = \frac{x}{2} < \operatorname{Area}(\triangle OAC) = \frac{1 \cdot \operatorname{tg} x}{2}.
$$
Moltiplicando per $2$ si ottiene la disuguaglianza fondamentale:
$$
\forall x \in \left]0, \frac{\pi}{2}\right[ : \operatorname{sen} x < x < \operatorname{tg} x = \frac{\operatorname{sen} x}{\cos x}. \tag{$\star$}
$$

#### Passo 2 — Dimostrazione di $\lim_{x \to 0} \operatorname{sen} x = 0$
Dalla prima disuguaglianza in $(\star)$ abbiamo, per $x \in ]0, \pi/2[$, $0 < \operatorname{sen} x < x$, cioè $|\operatorname{sen} x| < |x|$.
Per $x \in ]-\pi/2, 0[$, si ha $-x \in ]0, \pi/2[$; applicando $(\star)$ a $-x$ e ricordando che $\operatorname{sen}$ è una funzione dispari ($\operatorname{sen}(-x) = -\operatorname{sen} x$):
$$
0 < \operatorname{sen}(-x) < -x \implies 0 < -\operatorname{sen} x < -x \implies |\operatorname{sen} x| < |x|.
$$
Riunendo i due casi, vale:
$$
\forall x \in \left]-\frac{\pi}{2}, \frac{\pi}{2}\right[ \setminus \{0\} : |\operatorname{sen} x| < |x| \iff -|x| < \operatorname{sen} x < |x|.
$$
Poiché $\lim_{x \to 0} |x| = 0$, per il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema dei carabinieri]] (Corollario 3.9, Lez. 16) segue $\displaystyle \lim_{x \to 0} \operatorname{sen} x = 0$.

#### Passo 3 — Dimostrazione di $\lim_{x \to 0} \cos x = 1$
Usiamo la formula di duplicazione del coseno $\cos(2\alpha) = 1 - 2\operatorname{sen}^2\alpha$ con $\alpha = x/2$:
$$
\cos x = 1 - 2\operatorname{sen}^2\!\left(\frac{x}{2}\right).
$$
Dalla stima del Passo 2, per ogni $x \in ]-\pi, \pi[ \setminus \{0\}$ si ha $x/2 \in ]-\pi/2, \pi/2[ \setminus \{0\}$, dunque:
$$
0 \le \operatorname{sen}^2\!\left(\frac{x}{2}\right) = \left|\operatorname{sen}\frac{x}{2}\right|^2 < \left|\frac{x}{2}\right|^2 = \frac{x^2}{4}.
$$
Poiché $\lim_{x \to 0} \frac{x^2}{4} = 0$, per il Teorema dei carabinieri risulta $\lim_{x \to 0} \operatorname{sen}^2(x/2) = 0$. Per l'algebra dei limiti si ottiene:
$$
\lim_{x \to 0} \cos x = \lim_{x \to 0} \left(1 - 2\operatorname{sen}^2\!\left(\frac{x}{2}\right)\right) = 1 - 2 \cdot 0 = 1.
$$

#### Passo 4 — Dimostrazione di $\lim_{x \to 0} \frac{\operatorname{sen} x}{x} = 1$
Consideriamo la catena $(\star)$ per $x \in ]0, \pi/2[$. Poiché $\operatorname{sen} x > 0$ su $]0, \pi/2[$, dividiamo tutti i membri per $\operatorname{sen} x$:
$$
1 < \frac{x}{\operatorname{sen} x} < \frac{1}{\cos x}.
$$
Passando ai reciproci (tutti i termini sono strettamente positivi, quindi i versi delle disuguaglianze si invertono):
$$
\forall x \in \left]0, \frac{\pi}{2}\right[ : \cos x < \frac{\operatorname{sen} x}{x} < 1.
$$
Per $x \in ]-\pi/2, 0[$, si ha $-x \in ]0, \pi/2[$; usando la parità di $\cos$ ($\cos(-x) = \cos x$) e la disparità di $\operatorname{sen}$ ($\operatorname{sen}(-x) = -\operatorname{sen} x$):
$$
\cos(-x) < \frac{\operatorname{sen}(-x)}{-x} < 1 \implies \cos x < \frac{-\operatorname{sen} x}{-x} < 1 \implies \cos x < \frac{\operatorname{sen} x}{x} < 1.
$$
Pertanto, in tutto l'intorno forato $]-\pi/2, \pi/2[ \setminus \{0\}$ vale:
$$
\cos x < \frac{\operatorname{sen} x}{x} < 1.
$$
Poiché per il Passo 3 si ha $\displaystyle \lim_{x \to 0} \cos x = 1$ e $\displaystyle \lim_{x \to 0} 1 = 1$, applicando il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema dei carabinieri]] si conclude:
$$
\lim_{x \to 0} \frac{\operatorname{sen} x}{x} = 1. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> - **Non dimenticare il lato sinistro $x \in ]-\pi/2, 0[$!** La disuguaglianza geometrica $\operatorname{sen} x < x < \operatorname{tg} x$ vale solo per $x \in ]0, \pi/2[$: estendere esplicitamente $\cos x < \frac{\operatorname{sen} x}{x} < 1$ a $]-\pi/2, 0[$ sfruttando la parità del coseno e della funzione $\frac{\operatorname{sen} x}{x}$ è un passaggio obbligatorio per dimostrare il limite bilatero!
> - **Conseguenze immediate (Lez. 20, Limite 6):** $\lim_{x \to 0} \frac{1 - \cos x}{x^2} = \frac{1}{2}$ (moltiplicando per $\frac{1 + \cos x}{1 + \cos x}$) e $\lim_{x \to 0} \frac{\operatorname{tg} x}{x} = 1$, oltre alla derivata $D(\operatorname{sen} x) = \cos x$!

---

## 5. Teorema sui limiti unilaterali delle funzioni monotone

> [!abstract] Enunciato
> **Riferimento:** Lezione 17, Teorema 3.1 (`FdM Lessons 2025.pdf`, pp. 170–171).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$ una funzione **[[Definizioni, concetti e risultati (senza dimostrazione)#8. Funzioni monotone e strettamente monotone (crescenti e decrescenti). Composizione di funzioni monotone e inverse di funzioni monotone|crescente]]** (risp. **decrescente**), e $x_0 \in \overline{\mathbb{R}}$.
> - **Tesi:**
>   - *(i)* Se $x_0$ è punto di accumulazione **a sinistra** per $A$ (in particolare $x_0 > -\infty$), allora il limite sinistro esiste sempre in $\overline{\mathbb{R}}$ e vale:
> $$
> \lim_{x \to x_0^-} f(x) = \sup_{\substack{x \in A \\ x < x_0}} f(x) \qquad \left(\text{risp. } \inf_{\substack{x \in A \\ x < x_0}} f(x)\right).
> $$
>     In particolare, se $x_0 = +\infty$ (cioè $A$ è illimitato superiormente), allora $\displaystyle \lim_{x \to +\infty} f(x) = \sup_A f$ (risp. $\inf_A f$).
>   - *(ii)* Se $x_0$ è punto di accumulazione **a destra** per $A$ (in particolare $x_0 < +\infty$), allora il limite destro esiste sempre in $\overline{\mathbb{R}}$ e vale:
> $$
> \lim_{x \to x_0^+} f(x) = \inf_{\substack{x \in A \\ x > x_0}} f(x) \qquad \left(\text{risp. } \sup_{\substack{x \in A \\ x > x_0}} f(x)\right).
> $$
>     In particolare, se $x_0 = -\infty$ (cioè $A$ è illimitato inferiormente), allora $\displaystyle \lim_{x \to -\infty} f(x) = \inf_A f$ (risp. $\sup_A f$).

### Dimostrazione

#### Parte (i) — Limite sinistro ($x_0$ di accumulazione a sinistra per $A$)

**Caso 1: $f$ è crescente.** Poniamo $A_{x_0}^- := \{x \in A \mid x < x_0\}$ (non vuoto perché $x_0$ è di accumulazione a sinistra per $A$) e:
$$
\ell := \sup_{x \in A_{x_0}^-} f(x) \in ]-\infty, +\infty].
$$
Dobbiamo provare che per ogni intorno $V$ di $\ell$ in $\overline{\mathbb{R}}$ esiste un intorno $U$ di $x_0$ in $\overline{\mathbb{R}}$ tale che $\forall x \in U \cap A_{x_0}^- : f(x) \in V$.

Fissato un intorno $V$ di $\ell$: poiché $\ell \in \mathbb{R}$ oppure $\ell = +\infty$, l'intorno $V$ è della forma $]\ell - \varepsilon, \ell + \varepsilon[$ (se $\ell \in \mathbb{R}$) oppure $]\beta, +\infty]$ (se $\ell = +\infty$). Indichiamo con $\lambda \in \mathbb{R}$ l'estremo sinistro di $V$ ($\lambda = \ell - \varepsilon$ se $\ell \in \mathbb{R}$, oppure $\lambda = \beta$ se $\ell = +\infty$). In entrambi i casi si ha $\lambda < \ell$ e:
$$
]\lambda, \ell] \cap \mathbb{R} \subset V.
$$
Poiché $\lambda < \ell = \sup_{A_{x_0}^-} f$, per la [[Definizioni, concetti e risultati (senza dimostrazione)#7. Funzioni reali limitate. Massimo e minimo (assoluti) di funzioni. Estremo superiore e inferiore di funzioni con le due proprietà caratteristiche|seconda proprietà caratteristica dell'estremo superiore]] esiste almeno un punto $a \in A_{x_0}^-$ (quindi $a \in A$ con $a < x_0$) tale che:
$$
f(a) > \lambda.
$$
Sfruttiamo ora la crescenza di $f$: per ogni $x \in ]a, x_0[ \cap A$ si ha $a < x < x_0$, dunque $x \in A_{x_0}^-$ e:
$$
\lambda < f(a) \le f(x) \le \sup_{A_{x_0}^-} f = \ell \implies f(x) \in ]\lambda, \ell] \cap \mathbb{R} \subset V.
$$
Infine osserviamo che l'insieme $]a, x_0[ \cap A$ coincide esattamente con $U \cap A_{x_0}^-$ dove $U$ è l'intorno di $x_0$ definito da:
$$
U := \begin{cases}
]x_0 - \delta, x_0 + \delta[ \quad \text{con } \delta := x_0 - a > 0 & \text{se } x_0 \in \mathbb{R}, \\[4pt]
]a, +\infty] & \text{se } x_0 = +\infty.
\end{cases}
$$
Dunque $\forall x \in U \cap A_{x_0}^- : f(x) \in V$, cioè $\displaystyle \lim_{x \to x_0^-} f(x) = \ell = \sup_{A_{x_0}^-} f$.

**Caso 2: $f$ è decrescente.** Poniamo $\ell := \inf_{x \in A_{x_0}^-} f(x) \in [-\infty, +\infty[$. Fissato un intorno $V$ di $\ell$ (della forma $]\ell - \varepsilon, \ell + \varepsilon[$ se $\ell \in \mathbb{R}$, oppure $[-\infty, \beta[$ se $\ell = -\infty$), sia $\lambda \in \mathbb{R}$ il suo estremo destro: vale $\lambda > \ell$ e $[\ell, \lambda[ \cap \mathbb{R} \subset V$. Per la seconda proprietà caratteristica dell'estremo inferiore esiste $a \in A_{x_0}^-$ ($a < x_0$) tale che $f(a) < \lambda$. Essendo $f$ decrescente, per ogni $x \in ]a, x_0[ \cap A = U \cap A_{x_0}^-$ (con lo stesso intorno $U$ definito sopra) si ha $\ell \le f(x) \le f(a) < \lambda$, quindi $f(x) \in V$. Dunque $\lim_{x \to x_0^-} f(x) = \inf_{A_{x_0}^-} f$.

#### Parte (ii) — Limite destro ($x_0$ di accumulazione a destra per $A$)

**Caso 1: $f$ è crescente.** Poniamo $A_{x_0}^+ := \{x \in A \mid x > x_0\}$ e $\ell := \inf_{x \in A_{x_0}^+} f(x) \in [-\infty, +\infty[$. Fissato un intorno $V$ di $\ell$ con estremo destro $\lambda \in \mathbb{R}$ ($\lambda > \ell$ e $[\ell, \lambda[ \cap \mathbb{R} \subset V$), per la seconda proprietà caratteristica dell'estremo inferiore esiste $b \in A_{x_0}^+$ ($b > x_0$) tale che $f(b) < \lambda$. Poiché $f$ è crescente, per ogni $x \in ]x_0, b[ \cap A$ si ha $x_0 < x < b$, quindi:
$$
\ell \le f(x) \le f(b) < \lambda \implies f(x) \in V.
$$
Definito l'intorno $U$ di $x_0$ come $U := ]x_0 - \delta, x_0 + \delta[$ con $\delta := b - x_0 > 0$ se $x_0 \in \mathbb{R}$, oppure $U := [-\infty, b[$ se $x_0 = -\infty$, si ha $U \cap A_{x_0}^+ = ]x_0, b[ \cap A$, dunque $\displaystyle \lim_{x \to x_0^+} f(x) = \inf_{A_{x_0}^+} f$.

**Caso 2: $f$ è decrescente.** Applicando il Caso 1 alla funzione crescente $-f$ (oppure procedendo con $\ell := \sup_{A_{x_0}^+} f \in ]-\infty, +\infty]$, scegliendo $b \in A_{x_0}^+$ con $f(b) > \lambda$ dove $\lambda$ è l'estremo sinistro di $V$, così che $\forall x \in ]x_0, b[ \cap A : \lambda < f(b) \le f(x) \le \ell \Rightarrow f(x) \in V$), si ottiene $\displaystyle \lim_{x \to x_0^+} f(x) = \sup_{A_{x_0}^+} f$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Caso particolare fondamentale ($A = \mathbb{N},\ x_0 = +\infty$):** ogni successione monotona crescente (risp. decrescente) è regolare e tende a $\sup_n a_n$ (risp. $\inf_n a_n$). È il motore dimostrativo di [[Lista 1. Teoremi e risultati con dimostrazione#6. Teorema degli zeri di Bolzano e necessità delle ipotesi del teorema|Bolzano]], della definizione del numero di Nepero $e$, e della [[Lista 1. Teoremi e risultati con dimostrazione#12. Teorema sulla regolarità di una serie a termini positivi|regolarità delle serie a termini positivi]].
> - **Trabocchetto d'esame (Appelli 05.07.2023 e 13.09.2024):** se $f : [a, b] \to \mathbb{R}$ è strettamente crescente, allora $\lim_{x \to b^-} f(x) = \sup_{x \in [a, b[} f(x) \le f(b)$, e **non** necessariamente $f(b)$ (se $f$ ha un salto in $b$)!
> - **Conseguenza sulle discontinuità (Osservazione 3.2, Lez. 17):** una funzione monotona su un intervallo può avere **solo discontinuità di prima specie (di salto)** (mai di seconda specie, perché $f(x_0^-)$ e $f(x_0^+)$ esistono sempre finiti nei punti interni!).

---

## 6. Teorema sull'esistenza di punti fissi

> [!abstract] Enunciato
> **Riferimento:** Lezione 22, Teorema 1.1 (`FdM Lessons 2025.pdf`, p. 222).
>
> - **Ipotesi:** Siano $a, b \in \mathbb{R}$ con $a < b$ e sia $g : [a, b] \to [a, b]$ una funzione **continua** (a valori nell'intervallo $[a, b]$ stesso, ossia $\forall x \in [a, b] : a \le g(x) \le b$).
> - **Tesi:** Esiste almeno un punto $x_0 \in [a, b]$ (detto **punto fisso** di $g$) tale che:
> $$
> g(x_0) = x_0.
> $$

### Dimostrazione

L'equazione $g(x) = x$ è equivalente all'equazione $g(x) - x = 0$. Definiamo pertanto la funzione ausiliaria $f : [a, b] \to \mathbb{R}$ ponendo:
$$
f(x) := g(x) - x \qquad \forall x \in [a, b].
$$
Poiché $g$ è continua su $[a, b]$ e la funzione identità $x \mapsto x$ è continua su $[a, b]$, la loro differenza $f$ è **continua** sull'intervallo $[a, b]$ (operazioni con le funzioni continue, [[Definizioni, concetti e risultati (senza dimostrazione)#17. Funzioni continue e operazioni con le funzioni continue. Funzioni Lipschitziane. Prolungamento di funzioni continue. Composizione di funzioni continue. Punti di discontinuità eliminabili, di prima e di seconda specie. Continuità delle funzioni monotone|Lez. 19]]).

Valutiamo $f$ agli estremi $a$ e $b$: poiché l'immagine di $g$ è contenuta in $[a, b]$, si ha $a \le g(a) \le b$ e $a \le g(b) \le b$, da cui:
$$
f(a) = g(a) - a \ge 0 \qquad \text{e} \qquad f(b) = g(b) - b \le 0.
$$

Distinguiamo due casi:
1. **Caso 1: $f(a) = 0$ oppure $f(b) = 0$.**
   Se $f(a) = 0$, allora $g(a) = a$, quindi $x_0 := a \in [a, b]$ è un punto fisso di $g$. Se $f(b) = 0$, allora $g(b) = b$, quindi $x_0 := b \in [a, b]$ è un punto fisso di $g$.
2. **Caso 2: $f(a) > 0$ e $f(b) < 0$.**
   Allora $f(a)\,f(b) < 0$: essendo $f$ continua sull'intervallo $[a, b]$ con segni discordi agli estremi, per il [[Lista 1. Teoremi e risultati con dimostrazione#6. Teorema degli zeri di Bolzano e necessità delle ipotesi del teorema|Teorema degli zeri di Bolzano]] (Teorema 3.1, Lez. 21) esiste almeno un punto $x_0 \in ]a, b[ \subset [a, b]$ tale che $f(x_0) = 0$, ovvero $g(x_0) - x_0 = 0 \iff g(x_0) = x_0$.

In entrambi i casi esiste almeno un punto fisso $x_0 \in [a, b]$ di $g$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Dettaglio rigoroso da non saltare:** distinguere sempre il caso $f(a) = 0$ o $f(b) = 0$ prima di applicare Bolzano (perché Bolzano richiede $f(a)\,f(b) < 0$ **stretto**, e il punto fisso può trovarsi esattamente in uno degli estremi $a$ o $b$, come accade per $g(x) = x^2$ su $[0, 1]$!).
> - **Necessità della compattezza/chiusura dell'intervallo:** su un intervallo aperto $]0, 1[$, la funzione continua $g : ]0, 1[ \to ]0, 1[$, $g(x) = x/2$ non ha punti fissi in $]0, 1[$! E su $\mathbb{R}$, $g(x) = x + 1$ non ha punti fissi.
> - **Interpretazione geometrica:** il grafico di $g$ interseca almeno una volta la bisettrice $y = x$ nel quadrato $[a, b] \times [a, b]$.


---

## 7. Continuità delle funzioni Lipschitziane

> [!abstract] Enunciato
> **Riferimento:** Lezione 19, Proposizione 2.10 (`FdM Lessons 2025.pdf`, p. 195).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$ non vuoto e $f : A \to \mathbb{R}$ una funzione **[[Definizioni, concetti e risultati (senza dimostrazione)#17. Funzioni continue e operazioni con le funzioni continue. Funzioni Lipschitziane. Prolungamento di funzioni continue. Composizione di funzioni continue. Punti di discontinuità eliminabili, di prima e di seconda specie. Continuità delle funzioni monotone|Lipschitziana]]** su $A$, ossia esista una costante $L \ge 0$ (detta *costante di Lipschitz*) tale che:
> $$
> \forall x, y \in A : |f(x) - f(y)| \le L\,|x - y|.
> $$
> - **Tesi:** La funzione $f$ è **continua** in ogni punto di $A$ (anzi è **uniformemente continua** su $A$, Proposizione 5.4, Lez. 41).

### Dimostrazione

Fissiamo arbitrariamente un punto $x_0 \in A$ e un numero reale $\varepsilon > 0$. Dobbiamo esibire $\delta > 0$ tale che:
$$
\forall x \in A : |x - x_0| < \delta \implies |f(x) - f(x_0)| < \varepsilon.
$$

Distinguiamo i due casi possibili per la costante $L \ge 0$:

1. **Caso $L = 0$:** la condizione di Lipschitz diventa $\forall x, y \in A : |f(x) - f(y)| \le 0$, ossia $f$ è costante su $A$. Pertanto, per un qualunque $\delta > 0$ (es. $\delta = 1$) e per ogni $x \in A$ con $|x - x_0| < \delta$, si ha $|f(x) - f(x_0)| = 0 < \varepsilon$.

2. **Caso $L > 0$:** definiamo:
$$
\delta := \frac{\varepsilon}{L} > 0.
$$
   Allora, per ogni $x \in A$ tale che $|x - x_0| < \delta$, applicando la condizione di Lipschitz con $y = x_0$ otteniamo:
$$
|f(x) - f(x_0)| \le L\,|x - x_0| < L\,\delta = L \cdot \frac{\varepsilon}{L} = \varepsilon.
$$

*(Osservazione unificata: ponendo $\delta := \frac{\varepsilon}{L + 1} > 0$, la scelta è ben definita per ogni $L \ge 0$ senza neppure distinguere i due casi, perché $|f(x) - f(x_0)| \le L|x - x_0| < \frac{L}{L + 1}\varepsilon < \varepsilon$.)*

Data l'arbitrarietà di $\varepsilon > 0$ e di $x_0 \in A$, resta provato che $f$ è continua su $A$. Anzi, poiché $\delta = \varepsilon / L$ (risp. $\varepsilon / (L + 1)$) **non dipende dal punto $x_0$** ma soltanto da $\varepsilon$, la stessa dimostrazione prova che $f$ è **uniformemente continua** su $A$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Implicazione strettamente unidirezionale:** Lipschitziana $\implies$ uniformemente continua $\implies$ continua, ma **non** vale il viceversa! Controesempio classico (Lez. 41, Esempio 5.5): $f : [0, +\infty[ \to \mathbb{R}$, $f(x) = \sqrt{x}$ è continua (e persino uniformemente continua su $[0, +\infty[$), ma **non è Lipschitziana** in alcun intorno di $0$, perché $\frac{|\sqrt{x} - \sqrt{0}|}{|x - 0|} = \frac{1}{\sqrt{x}} \to +\infty$ per $x \to 0^+$.
> - **Esempi notevoli di funzioni Lipschitziane (Esempio 2.11, Lez. 19):** $\operatorname{sen} x$, $\cos x$ e $|x|$ sono Lipschitziane su $\mathbb{R}$ con $L = 1$ (per $\operatorname{sen}$ e $\cos$ tramite prostaferesi e $|\operatorname{sen} t| \le |t|$, oppure tramite il [[Lista 1. Teoremi e risultati con dimostrazione#16. Teorema degli accrescimenti finiti|Teorema degli accrescimenti finiti]]!).

---

## 8. Teorema sulla continuità delle funzioni composte

> [!abstract] Enunciato
> **Riferimento:** Lezione 20, Teorema 1.1 (`FdM Lessons 2025.pdf`, p. 199).
>
> - **Ipotesi:** Siano $A, B \subset \mathbb{R}$ due insiemi non vuoti, $f : A \to B$ e $g : B \to \mathbb{R}$ due funzioni (così che la funzione composta $g \circ f : A \to \mathbb{R}$ sia ben definita), e sia $x_0 \in A$. Supponiamo che:
>   1. $f$ sia **continua** in $x_0$;
>   2. $g$ sia **continua** in $y_0 := f(x_0) \in B$.
> - **Tesi:** La funzione composta $g \circ f : A \to \mathbb{R}$ è **continua** in $x_0$.
>   Di conseguenza, se $f$ è continua su $A$ e $g$ è continua su $B$, allora $g \circ f$ è **continua** su $A$.

### Dimostrazione

Richiamiamo la [[Definizioni, concetti e risultati (senza dimostrazione)#17. Funzioni continue e operazioni con le funzioni continue. Funzioni Lipschitziane. Prolungamento di funzioni continue. Composizione di funzioni continue. Punti di discontinuità eliminabili, di prima e di seconda specie. Continuità delle funzioni monotone|definizione di continuità mediante intorni]] (valida anche se $x_0$ è punto isolato): una funzione $h : A \to \mathbb{R}$ è continua in $x_0 \in A$ se per ogni intorno $W$ di $h(x_0)$ esiste un intorno $U$ di $x_0$ tale che $\forall x \in U \cap A : h(x) \in W$.

Fissiamo quindi un arbitrario intorno $W$ di $(g \circ f)(x_0) = g(f(x_0))$.

1. Poiché $g : B \to \mathbb{R}$ è **continua** in $y_0 = f(x_0) \in B$ (ipotesi 2), in corrispondenza dell'intorno $W$ di $g(f(x_0))$ esiste un intorno $V$ di $f(x_0)$ tale che:
$$
\forall y \in V \cap B : g(y) \in W.
$$
2. Poiché $f : A \to B$ è **continua** in $x_0 \in A$ (ipotesi 1), in corrispondenza dell'intorno $V$ di $f(x_0)$ appena trovato esiste un intorno $U$ di $x_0$ tale che:
$$
\forall x \in U \cap A : f(x) \in V.
$$
3. Poiché il codominio di $f$ è $B$, per ogni $x \in A$ si ha già $f(x) \in B$. Combinando i punti (2) e (1) otteniamo dunque:
$$
\forall x \in U \cap A \implies f(x) \in V \cap B \implies g(f(x)) \in W.
$$

Data l'arbitrarietà dell'intorno $W$ di $(g \circ f)(x_0)$, resta dimostrato che $g \circ f$ è continua in $x_0$.

Infine, se $f$ è continua su $A$ e $g$ è continua su $B$, allora per ogni $x_0 \in A$ la funzione $f$ è continua in $x_0$ e $g$ è continua in $f(x_0) \in B$; per la prima parte $g \circ f$ è continua in ogni $x_0 \in A$, ossia $g \circ f$ è continua su $A$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Chiesto esplicitamente nell'Appello 01.09.2023 (`Domanda 1.1`)!**
> - **Dettaglio che differenzia questo teorema dal teorema sui limiti delle funzioni composte (Osservazione 1.2, Lez. 20):** nella continuità **NON** serve richiedere che $f(x) \neq f(x_0)$ in un intorno di $x_0$! Infatti la definizione di continuità include il punto $y_0 = f(x_0)$ nell'intorno $V \cap B$ (si ha $g(f(x_0)) \in W$ automaticamente!). Per la stessa ragione, se $\lim_{x \to x_0} f(x) = y_0 \in B$ e $g$ è **continua** in $y_0$, allora $\lim_{x \to x_0} g(f(x)) = g(y_0)$ anche se $f$ assume il valore $y_0$ infinite volte vicino a $x_0$!
> - **Errore da evitare nella stesura:** non scrivere la prova passando per $\lim_{x \to x_0} f(x)$ senza considerare il caso in cui $x_0$ sia isolato o $f(x) = f(x_0)$ vicino a $x_0$: la prova con gli intorni $W \leadsto V \leadsto U$ è più breve, elegante e del tutto generale!

---

## 9. Caratterizzazione dei limiti e della continuità mediante successioni (Teorema Ponte)

> [!abstract] Enunciato
> **Riferimento:** Lezione 21, Teoremi 2.1 e 2.2 (`FdM Lessons 2025.pdf`, pp. 213–215).
>
> **A) Caratterizzazione dei limiti mediante successioni (Teorema 2.1, Lez. 21)**
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$, $x_0 \in \overline{\mathbb{R}}$ punto di accumulazione per $A$ in $\overline{\mathbb{R}}$, e $\ell \in \overline{\mathbb{R}}$.
> - **Tesi:** Le seguenti proposizioni sono equivalenti:
>   - *(i)* $\displaystyle \lim_{x \to x_0} f(x) = \ell$;
>   - *(ii)* Per ogni successione $(a_n)_{n \in \mathbb{N}}$ di elementi di $A_{x_0} = A \setminus \{x_0\}$ vale l'implicazione:
> $$
> \lim_{n \to +\infty} a_n = x_0 \implies \lim_{n \to +\infty} f(a_n) = \ell.
> $$
>
> **B) Caratterizzazione della continuità mediante successioni (Teorema 2.2, Lez. 21)**
> - **Ipotesi:** Siano $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$, e $x_0 \in A$.
> - **Tesi:** Le seguenti proposizioni sono equivalenti:
>   - *(i)* $f$ è **continua** in $x_0$;
>   - *(ii)* Per ogni successione $(a_n)_{n \in \mathbb{N}}$ di elementi di $A$ (anche con $a_n = x_0$) vale l'implicazione:
> $$
> \lim_{n \to +\infty} a_n = x_0 \implies \lim_{n \to +\infty} f(a_n) = f(x_0).
> $$

### Dimostrazione

#### Parte A — Teorema 2.1 (Caratterizzazione dei limiti)

**Implicazione $(i) \implies (ii)$:**
Sia $(a_n)_{n \in \mathbb{N}}$ una successione arbitraria di punti di $A_{x_0} = A \setminus \{x_0\}$ tale che $\lim_{n \to +\infty} a_n = x_0$. Dobbiamo provare che $\lim_{n \to +\infty} f(a_n) = \ell$, ossia:
$$
\forall V \text{ intorno di } \ell,\ \exists \nu \in \mathbb{N} \text{ tale che } \forall n \in \mathbb{N},\ n > \nu \implies f(a_n) \in V.
$$
Fissiamo quindi un intorno $V$ di $\ell$ in $\overline{\mathbb{R}}$.
- Poiché per ipotesi $(i)$ vale $\lim_{x \to x_0} f(x) = \ell$, esiste un intorno $U$ di $x_0$ in $\overline{\mathbb{R}}$ tale che:
$$
\forall x \in U \cap A_{x_0} : f(x) \in V.
$$
- Poiché $\lim_{n \to +\infty} a_n = x_0$, in corrispondenza dell'intorno $U$ di $x_0$ esiste un indice $\nu \in \mathbb{N}$ tale che:
$$
\forall n \in \mathbb{N},\ n > \nu \implies a_n \in U.
$$
Poiché per ipotesi $a_n \in A_{x_0}$ per ogni $n \in \mathbb{N}$, per ogni $n > \nu$ si ha $a_n \in U \cap A_{x_0}$, e dunque $f(a_n) \in V$. Ciò dimostra che $\lim_{n \to +\infty} f(a_n) = \ell$.

**Implicazione $(ii) \implies (i)$:**
Procediamo **per assurdo**. Supponiamo che valga $(ii)$, ma che $\ell$ **non** sia il limite di $f(x)$ per $x \to x_0$. Negando la [[Definizioni, concetti e risultati (senza dimostrazione)#12. Definizione di limite: generale (con intorni) e particolare per i vari casi che $x_0$ e $\ell$ siano finiti o $\pm\infty$. Limite di una restrizione di una funzione e criterio per provare che un limite non esiste. Limite destro e limite sinistro|definizione generale di limite]], esiste un intorno $V$ di $\ell$ in $\overline{\mathbb{R}}$ tale che per **ogni** intorno $U$ di $x_0$ non vale $f(U \cap A_{x_0}) \subset V$, cioè:
$$
\forall U \text{ intorno di } x_0,\ \exists a \in U \cap A_{x_0} \text{ tale che } f(a) \notin V. \tag{$\star$}
$$
Consideriamo la successione $(U_n)_{n \in \mathbb{N}}$ di intorni di $x_0$ così definita:
$$
U_n := \begin{cases}
\displaystyle \left]x_0 - \frac{1}{n + 1},\ x_0 + \frac{1}{n + 1}\right[ & \text{se } x_0 \in \mathbb{R}, \\[8pt]
]n, +\infty] & \text{se } x_0 = +\infty, \\[4pt]
[-\infty, -n[ & \text{se } x_0 = -\infty.
\end{cases}
$$
Applicando $(\star)$ a ciascun intorno $U_n$ ($n \in \mathbb{N}$), otteniamo una successione $(a_n)_{n \in \mathbb{N}}$ di elementi di $A_{x_0}$ tale che, per ogni $n \in \mathbb{N}$:
$$
a_n \in U_n \cap A_{x_0} \qquad \text{e} \qquad f(a_n) \notin V.
$$
Osserviamo che la successione $(a_n)_{n \in \mathbb{N}}$ converge (o diverge) a $x_0$ in tutti e tre i casi per il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema dei carabinieri / confronto]]:
- se $x_0 \in \mathbb{R}$, vale $x_0 - \frac{1}{n+1} < a_n < x_0 + \frac{1}{n+1} \implies a_n \to x_0$;
- se $x_0 = +\infty$, vale $a_n > n \implies a_n \to +\infty$;
- se $x_0 = -\infty$, vale $a_n < -n \implies a_n \to -\infty$.

Tuttavia, poiché $f(a_n) \notin V$ per **ogni** $n \in \mathbb{N}$ e $V$ è un intorno di $\ell$, la successione $(f(a_n))_{n \in \mathbb{N}}$ **non può** tendere a $\ell$ per $n \to +\infty$ (altrimenti esisterebbe $\nu$ tale che $f(a_n) \in V$ per ogni $n > \nu$). Ciò contraddice l'ipotesi $(ii)$. Pertanto deve valere $\lim_{x \to x_0} f(x) = \ell$.

#### Parte B — Teorema 2.2 (Caratterizzazione della continuità)

**Implicazione $(i) \implies (ii)$:**
Sia $(a_n)_{n \in \mathbb{N}}$ una successione di elementi di $A$ tale che $\lim_{n \to +\infty} a_n = x_0$, e sia $V$ un arbitrario intorno di $f(x_0)$. Poiché $f$ è continua in $x_0$, esiste un intorno $U$ di $x_0$ tale che $f(U \cap A) \subset V$ (ovvero $\forall x \in U \cap A : f(x) \in V$). Poiché $a_n \to x_0$, esiste $\nu \in \mathbb{N}$ tale che $\forall n > \nu : a_n \in U$. Essendo $a_n \in A$ per ogni $n$, segue $\forall n > \nu : a_n \in U \cap A \implies f(a_n) \in V$. Dunque $\lim_{n \to +\infty} f(a_n) = f(x_0)$.

**Implicazione $(ii) \implies (i)$:**
Supponiamo **per assurdo** che valga $(ii)$ ma che $f$ **non** sia continua in $x_0$. Allora esiste un intorno $V$ di $f(x_0)$ tale che per ogni intorno $U$ di $x_0$ esiste $a \in U \cap A$ con $f(a) \notin V$. Scegliendo la successione di intorni $U_n := \left]x_0 - \frac{1}{n+1}, x_0 + \frac{1}{n+1}\right[$ ($n \in \mathbb{N}$), per ogni $n \in \mathbb{N}$ esiste un elemento $a_n \in U_n \cap A$ tale che $f(a_n) \notin V$. Per il Teorema dei carabinieri ($x_0 - \frac{1}{n+1} < a_n < x_0 + \frac{1}{n+1}$) si ha $\lim_{n \to +\infty} a_n = x_0$, ma poiché $f(a_n) \notin V$ per ogni $n \in \mathbb{N}$, risulta $f(a_n) \not\to f(x_0)$, in contraddizione con $(ii)$. Quindi $f$ è continua in $x_0$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Differenza cruciale tra Teorema 2.1 e Teorema 2.2:** nel Teorema 2.1 (limiti) le successioni devono stare nell'insieme **forato** $A_{x_0} = A \setminus \{x_0\}$ (non possono assumere il valore $x_0$!); nel Teorema 2.2 (continuità) le successioni stanno in tutto $A$ e possono assumere anche il valore $x_0$!
> - **Utilizzo pratico e teorico fondamentale:**
>   1. **Criterio di non esistenza del limite:** trovare due successioni $(a_n), (b_n) \subset A_{x_0}$ entrambe tendenti a $x_0$ tali che $\lim f(a_n) \neq \lim f(b_n)$ (es. per $\lim_{x \to +\infty} \operatorname{sen} x$: $a_n = 2n\pi \implies \operatorname{sen}(a_n) = 0$, $b_n = \frac{\pi}{2} + 2n\pi \implies \operatorname{sen}(b_n) = 1$).
>   2. **Ingrediente essenziale** delle dimostrazioni di [[Lista 1. Teoremi e risultati con dimostrazione#6. Teorema degli zeri di Bolzano e necessità delle ipotesi del teorema|Bolzano]], [[Lista 1. Teoremi e risultati con dimostrazione#8. Teorema di Weierstrass e necessità delle ipotesi del teorema|Weierstrass]] e [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#15. Teorema di Heine-Cantor sulla uniforme continuità|Heine-Cantor]]!

---

## 10. Convergenza delle serie $\sum_{n=0}^{+\infty} \frac{1}{n!}$ e $\sum_{n=1}^{+\infty} \frac{1}{n^2}$

> [!abstract] Enunciato
> **Riferimento:** Lezione 25, Esempio 3.3 (`FdM Lessons 2025.pdf`, pp. 252–253).
>
> - **Ipotesi:** Si considerino le due serie numeriche a termini positivi $\displaystyle \sum_{n=0}^{+\infty} \frac{1}{n!}$ e $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^2}$.
> - **Tesi:** Entrambe le serie sono **convergenti**; in particolare valgono le stime:
> $$
> \sum_{n=0}^{+\infty} \frac{1}{n!} \le 3 \qquad \text{e} \qquad \sum_{n=1}^{+\infty} \frac{1}{n^2} \le 2.
> $$

### Dimostrazione

Entrambe le serie sono a termini positivi, quindi per il [[Lista 1. Teoremi e risultati con dimostrazione#12. Teorema sulla regolarità di una serie a termini positivi|Teorema 12 di Lista 1]] sono regolari e possiamo applicare il **[[Definizioni, concetti e risultati (senza dimostrazione)#24. Serie a termini positivi: criteri del confronto e confronto asintotico; criteri del rapporto e della radice; criterio di condensazione di Cauchy. Carattere della serie armonica generalizzata|criterio del confronto]]** (Teorema 3.1, Lez. 25).

#### Parte 1 — Convergenza di $\sum_{n=0}^{+\infty} \frac{1}{n!}$
Separiamo il termine per $n = 0$ (ricordando $0! = 1$, utilizzando la serie resto di ordine $0$ e traslando l'indice $k = n - 1$):
$$
\sum_{n=0}^{+\infty} \frac{1}{n!} = 1 + \sum_{n=1}^{+\infty} \frac{1}{n!} = 1 + \sum_{n=0}^{+\infty} \frac{1}{(n + 1)!}.
$$
Osserviamo che, per ogni $n \in \mathbb{N}$, il fattoriale $(n + 1)!$ è il prodotto di $n$ fattori ciascuno $\ge 2$ per $1$:
$$
(n + 1)! = (n + 1) \cdot n \cdot \dots \cdot 2 \cdot 1 \ge \underbrace{2 \cdot 2 \cdot \dots \cdot 2}_{n \text{ volte}} \cdot 1 = 2^n.
$$
*(Per $n = 0$ vale $1! = 1 = 2^0$; formalmente la disuguaglianza $(n + 1)! \ge 2^n$ segue anche per induzione: base $1! = 1 \ge 2^0$, passo $(n + 2)! = (n + 2)(n + 1)! \ge 2 \cdot 2^n = 2^{n+1}$.)*

Passando ai reciproci (tutti i termini sono strettamente positivi), si ottiene:
$$
\forall n \in \mathbb{N} : 0 \le \frac{1}{(n + 1)!} \le \frac{1}{2^n} = \left(\frac{1}{2}\right)^n.
$$
La serie maggiorante $\displaystyle \sum_{n=0}^{+\infty} \left(\frac{1}{2}\right)^n$ è una [[Lista 1. Teoremi e risultati con dimostrazione#10. Carattere e somma della serie geometrica $\sum_{n=0}^{+\infty} q^n$ al variare di $q$|serie geometrica]] di ragione $q = \frac{1}{2} \in ]-1, 1[$, dunque converge e ha somma $\frac{1}{1 - 1/2} = 2$. Applicando il criterio del confronto otteniamo che $\sum_{n=0}^{+\infty} \frac{1}{(n+1)!}$ converge e:
$$
\sum_{n=0}^{+\infty} \frac{1}{n!} = 1 + \sum_{n=0}^{+\infty} \frac{1}{(n + 1)!} \le 1 + \sum_{n=0}^{+\infty} \left(\frac{1}{2}\right)^n = 1 + \frac{1}{1 - 1/2} = 1 + 2 = 3 < +\infty.
$$
Pertanto la serie $\displaystyle \sum_{n=0}^{+\infty} \frac{1}{n!}$ è **convergente** (e la sua somma è in effetti il numero di Nepero $e \approx 2{,}71828 \le 3$).

#### Parte 2 — Convergenza di $\sum_{n=1}^{+\infty} \frac{1}{n^2}$
Separiamo il termine per $n = 1$ e trasliamo l'indice ($n \mapsto n + 1$):
$$
\sum_{n=1}^{+\infty} \frac{1}{n^2} = 1 + \sum_{n=2}^{+\infty} \frac{1}{n^2} = 1 + \sum_{n=1}^{+\infty} \frac{1}{(n + 1)^2}.
$$
Per ogni $n \in \mathbb{N}^*$ vale $n + 1 > n > 0$, quindi $\frac{1}{n + 1} < \frac{1}{n}$. Moltiplicando entrambi i membri per $\frac{1}{n + 1} > 0$, si ha:
$$
\forall n \in \mathbb{N}^* : 0 \le \frac{1}{(n + 1)^2} = \frac{1}{n + 1} \cdot \frac{1}{n + 1} < \frac{1}{n(n + 1)}.
$$
La serie maggiorante $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n(n + 1)}$ è la [[Lista 1. Teoremi e risultati con dimostrazione#9. Somma della serie di Mengoli e delle serie telescopiche|serie di Mengoli]], che converge e ha somma uguale a $1$. Per il criterio del confronto segue che $\sum_{n=1}^{+\infty} \frac{1}{(n+1)^2}$ converge e:
$$
\sum_{n=1}^{+\infty} \frac{1}{n^2} = 1 + \sum_{n=1}^{+\infty} \frac{1}{(n + 1)^2} \le 1 + \sum_{n=1}^{+\infty} \frac{1}{n(n + 1)} = 1 + 1 = 2 < +\infty.
$$
Pertanto la serie $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^2}$ è **convergente** (e la sua somma esatta, trovata da Eulero nel problema di Basilea, è $\frac{\pi^2}{6} \approx 1{,}6449 \le 2$). $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Non usare criteri "circolari":** questa dimostrazione elementare tramite confronto con la serie geometrica e la serie di Mengoli è **indipendente** dai criteri del rapporto, della radice e integrale! Anzi, la convergenza di $\sum 1/n^2$ è proprio uno dei due esempi usati nel [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#11. Criterio della radice e del rapporto per le serie|Teorema 11]] per mostrare che il caso $\ell = 1$ nei criteri della radice e del rapporto è inconcludente!
> - **Errore banale da evitare per $\sum 1/n^2$:** il confronto $\frac{1}{n^2} \le \frac{1}{n(n-1)}$ funziona **solo da $n = 2$ in poi** (per $n = 1$ il denominatore $n - 1$ si annulla!), esattamente per questo si stacca il primo termine $1$ e si trasla l'indice a $\sum_{n=1}^{+\infty} \frac{1}{(n+1)^2}$!

---

## 11. Criterio della radice e del rapporto per le serie

> [!abstract] Enunciato
> **Riferimento:** Lezione 25, Teoremi 3.8 e 3.9 (`FdM Lessons 2025.pdf`, pp. 255–256).
>
> **A) Criterio della radice (Teorema 3.8, Lez. 25)**
> - **Ipotesi:** Sia $\displaystyle \sum_{n=0}^{+\infty} a_n$ una serie numerica **a termini positivi** ($a_n \ge 0$ per ogni $n \in \mathbb{N}$) e supponiamo che esista il limite:
> $$
> \lim_{n \to +\infty} \sqrt[n]{a_n} = \ell \in [0, +\infty].
> $$
> - **Tesi:**
>   - *(i)* Se $\ell < 1$, allora la serie $\sum a_n$ è **convergente**.
>   - *(ii)* Se $\ell > 1$, allora la serie $\sum a_n$ è **divergente** (positivamente).
>   - *(iii)* Se $\ell = 1$, non si può concludere nulla: la serie può essere sia convergente sia divergente.
>
> **B) Criterio del rapporto (Teorema 3.9, Lez. 25)**
> - **Ipotesi:** Sia $\displaystyle \sum_{n=0}^{+\infty} a_n$ una serie numerica a termini **strettamente positivi** ($a_n > 0$ per ogni $n \in \mathbb{N}$, almeno definitivamente) e supponiamo che esista il limite:
> $$
> \lim_{n \to +\infty} \frac{a_{n+1}}{a_n} = \ell \in [0, +\infty].
> $$
> - **Tesi:**
>   - *(i)* Se $\ell < 1$, allora la serie $\sum a_n$ è **convergente**.
>   - *(ii)* Se $\ell > 1$, allora la serie $\sum a_n$ è **divergente** (positivamente).
>   - *(iii)* Se $\ell = 1$, non si può concludere nulla: la serie può essere sia convergente sia divergente.

### Dimostrazione

#### Parte A — Criterio della radice (Teorema 3.8)

**(i) Caso $\ell < 1$:**
Scegliamo un numero reale $q$ strettamente compreso tra $\ell$ e $1$, ossia $\ell < q < 1$ (ad esempio $q := \frac{\ell + 1}{2} \in ]0, 1[$). Poiché $\lim_{n \to +\infty} \sqrt[n]{a_n} = \ell < q$, per il [[Lista 1. Teoremi e risultati con dimostrazione#3. Teorema della permanenza delle disuguaglianze|Teorema della permanenza delle disuguaglianze]] (Corollario 3.3, Lez. 16) esiste un indice $\nu \in \mathbb{N}$ tale che:
$$
\forall n \in \mathbb{N},\ n > \nu : \sqrt[n]{a_n} < q.
$$
Elevando entrambi i membri (che sono $\ge 0$) alla potenza $n$-esima otteniamo:
$$
\forall n \in \mathbb{N},\ n > \nu : 0 \le a_n \le q^n.
$$
Poiché $0 < q < 1$, la [[Lista 1. Teoremi e risultati con dimostrazione#10. Carattere e somma della serie geometrica $\sum_{n=0}^{+\infty} q^n$ al variare di $q$|serie geometrica]] $\sum_{n=0}^{+\infty} q^n$ converge. Essendo $a_n$ definitivamente maggiorata da $q^n$, per il **criterio del confronto definitivo** (Teorema 3.1 e Osservazione 3.2, Lez. 25, e stabilità del carattere) la serie $\sum a_n$ è **convergente**.

**(ii) Caso $\ell > 1$ (incluso $\ell = +\infty$):**
Poiché $\lim_{n \to +\infty} \sqrt[n]{a_n} = \ell > 1$, per il Teorema della permanenza delle disuguaglianze esiste $\nu \in \mathbb{N}$ tale che:
$$
\forall n \in \mathbb{N},\ n > \nu : \sqrt[n]{a_n} > 1.
$$
Elevando alla potenza $n$-esima si ottiene:
$$
\forall n \in \mathbb{N},\ n > \nu : a_n > 1.
$$
Ne consegue che la successione $(a_n)$ **non può tendere a $0$** (perché definitivamente $a_n > 1$). Per la [[Lista 1. Teoremi e risultati con dimostrazione#11. Teorema sulla condizione necessaria per la convergenza di una serie e controesempio|condizione necessaria per la convergenza di una serie]] (Teorema 2.8, Lez. 24), la serie $\sum a_n$ non può convergere; essendo a termini positivi (dunque regolare per il [[Lista 1. Teoremi e risultati con dimostrazione#12. Teorema sulla regolarità di una serie a termini positivi|Teorema 12 di Lista 1]]), essa **diverge positivamente**.

**(iii) Caso $\ell = 1$ (esempi di inconcludenza):**
Consideriamo le due serie a termini positivi $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n}$ (serie armonica, **divergente** per Lista 1, Teorema 11) e $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^2}$ (**convergente** per il [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#10. Convergenza delle serie $\sum_{n=0}^{+\infty} \frac{1}{n!}$ e $\sum_{n=1}^{+\infty} \frac{1}{n^2}$|Teorema 10]]). Calcolando il limite della radice $n$-esima (usando $\lim_{n \to +\infty} \frac{\log n}{n} = 0$):
$$
\sqrt[n]{\frac{1}{n}} = e^{-\frac{\log n}{n}} \xrightarrow[n \to +\infty]{} e^0 = 1, \qquad \sqrt[n]{\frac{1}{n^2}} = e^{-2\frac{\log n}{n}} \xrightarrow[n \to +\infty]{} e^0 = 1.
$$
In entrambi i casi si ha $\ell = 1$, ma la prima serie diverge e la seconda converge.

#### Parte B — Criterio del rapporto (Teorema 3.9)

**(i) Caso $\ell < 1$:**
Scegliamo un numero reale $q$ tale che $\ell < q < 1$ (poiché $\ell \ge 0$, si ha automaticamente $q > 0$, es. $q := \frac{\ell + 1}{2}$). Poiché $\lim_{n \to +\infty} \frac{a_{n+1}}{a_n} = \ell < q$, per il Teorema della permanenza delle disuguaglianze esiste $\nu \in \mathbb{N}$ tale che:
$$
\forall k \in \mathbb{N},\ k > \nu : \frac{a_{k+1}}{a_k} < q \implies a_{k+1} < q\,a_k.
$$
Applicando ricorsivamente tale disuguaglianza a partire dall'indice $\nu + 1$, per ogni intero $n > \nu$ otteniamo:
$$
0 < a_n \le q\,a_{n-1} \le q^2\,a_{n-2} \le \dots \le q^{n - (\nu + 1)}\,a_{\nu + 1} = \left(\frac{a_{\nu + 1}}{q^{\nu + 1}}\right) q^n.
$$
Posta la costante $C := \frac{a_{\nu + 1}}{q^{\nu + 1}} > 0$, la serie $\sum a_n$ è definitivamente maggiorata dalla serie $C \sum_{n=0}^{+\infty} q^n$, che è convergente poiché $0 < q < 1$ (serie geometrica moltiplicata per la costante $C$). Per il criterio del confronto definitivo (e la linearità), la serie $\sum a_n$ è **convergente**.

**(ii) Caso $\ell > 1$ (incluso $\ell = +\infty$):**
Scegliamo un numero reale $q$ tale che $1 < q < \ell$ (se $\ell = +\infty$, basta $q = 2$). Per il Teorema della permanenza delle disuguaglianze esiste $\nu \in \mathbb{N}$ tale che:
$$
\forall k \in \mathbb{N},\ k > \nu : \frac{a_{k+1}}{a_k} > q \implies a_{k+1} > q\,a_k.
$$
Applicando ricorsivamente la disuguaglianza, per ogni intero $n > \nu$ risulta:
$$
a_n \ge q\,a_{n-1} \ge \dots \ge q^{n - (\nu + 1)}\,a_{\nu + 1} = \left(\frac{a_{\nu + 1}}{q^{\nu + 1}}\right) q^n.
$$
Poiché $a_{\nu + 1} > 0$ e $q > 1$, si ha $\lim_{n \to +\infty} \left(\frac{a_{\nu+1}}{q^{\nu+1}}\right) q^n = +\infty$, dunque per confronto $\lim_{n \to +\infty} a_n = +\infty$ (in particolare $a_n \not\to 0$). Per la condizione necessaria di convergenza e la regolarità delle serie a termini positivi, la serie $\sum a_n$ **diverge positivamente**. *(Nota: anche più semplicemente, da $a_{k+1} > a_k$ per $k > \nu$ segue $a_n \ge a_{\nu+1} > 0$, quindi $a_n \not\to 0$!)*

**(iii) Caso $\ell = 1$ (esempi di inconcludenza):**
Per le stesse due serie $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n}$ (divergente) e $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n^2}$ (convergente) si ha:
$$
\lim_{n \to +\infty} \frac{1/(n + 1)}{1/n} = \lim_{n \to +\infty} \frac{n}{n + 1} = 1, \qquad \lim_{n \to +\infty} \frac{1/(n + 1)^2}{1/n^2} = \lim_{n \to +\infty} \left(\frac{n}{n + 1}\right)^2 = 1.
$$
Quindi per $\ell = 1$ il criterio del rapporto non consente alcuna conclusione sul carattere della serie. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Domanda molto frequente** (`Domanda 1.2` / `5.1`, Appelli 18.01.2023 A, 08.04.2025, 02.09.2025)!
> - **Schema d'esame ricorrente (Appelli 08.04.2025 e 02.09.2025):**
>   - *(a)* Enunciare il Teorema della permanenza delle disuguaglianze (per successioni);
>   - *(b)* Enunciare e dimostrare il criterio della radice;
>   - *(c) (opzionale — 2 punti)*: *"Applicando il criterio della radice alla serie $\sum_{n=1}^{+\infty} 1/n$ si può concludere qualcosa?"* / *"Dare esempi di non applicabilità del criterio della radice."* Risposta: per $\sum 1/n$ si ha $\sqrt[n]{1/n} \to 1$, quindi **non si può concludere nulla** dal criterio della radice (serve confrontare con $\sum 1/n^2$, che ha anch'essa $\ell = 1$ ma converge, mentre $\sum 1/n$ diverge!).
> - **Ipotesi da non dimenticare:** serie a **termini positivi** (e **strettamente positivi** nel criterio del rapporto per evitare divisioni per zero!). Per serie a segno qualunque (o con parametro $x \in \mathbb{R}$, es. Appello 17.07.2025 `Esercizio 2.3`), si applicano radice/rapporto alla serie dei **valori assoluti** $\sum |a_n|$ (combinandoli con il [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#12. Teorema sulle serie assolutamente convergenti|Teorema 12]]) e poi si studiano a mano i valori di frontiera dove $\ell = 1$!


---

## 12. Teorema sulle serie assolutamente convergenti

> [!abstract] Enunciato
> **Riferimento:** Lezione 27, Teorema 2.2 (`FdM Lessons 2025.pdf`, pp. 276–277).
>
> - **Ipotesi:** Sia $\displaystyle \sum_{n=0}^{+\infty} a_n$ una serie numerica a termini di segno qualunque. Per ogni $n \in \mathbb{N}$ si definiscano la **parte positiva** e la **parte negativa** del termine $a_n$:
> $$
> a_n^+ := \max\{a_n, 0\} \ge 0, \qquad a_n^- := \max\{-a_n, 0\} \ge 0.
> $$
> - **Tesi:**
>   1. Le seguenti due affermazioni sono equivalenti:
>      - *(i)* la serie $\displaystyle \sum_{n=0}^{+\infty} a_n$ è **[[Definizioni, concetti e risultati (senza dimostrazione)#25. Serie numeriche a segno alterno e criterio di Leibniz. Serie a termini di segno qualunque: serie assolutamente convergenti e disuguaglianza triangolare generalizzata|assolutamente convergente]]** (cioè $\displaystyle \sum_{n=0}^{+\infty} |a_n| < +\infty$);
>      - *(ii)* le due serie a termini positivi $\displaystyle \sum_{n=0}^{+\infty} a_n^+$ e $\displaystyle \sum_{n=0}^{+\infty} a_n^-$ sono entrambe **convergenti**.
>   2. Inoltre, se vale *(i)* (e dunque anche *(ii)*), allora la serie $\displaystyle \sum_{n=0}^{+\infty} a_n$ è **convergente** (convergenza assoluta $\implies$ convergenza semplice) e soddisfa la **disuguaglianza triangolare generalizzata**:
> $$
> \left|\sum_{n=0}^{+\infty} a_n\right| \le \sum_{n=0}^{+\infty} |a_n|.
> $$

### Dimostrazione

Osserviamo preliminarmente le relazioni algebriche puntuali valide per ogni $n \in \mathbb{N}$ (verificabili immediatamente distinguendo i casi $a_n \ge 0$, in cui $a_n^+ = a_n, a_n^- = 0$, e $a_n < 0$, in cui $a_n^+ = 0, a_n^- = -a_n$):
$$
a_n = a_n^+ - a_n^-, \qquad |a_n| = a_n^+ + a_n^-, \qquad 0 \le a_n^+ \le |a_n|, \qquad 0 \le a_n^- \le |a_n|.
$$

#### Parte 1 — Equivalenza $(i) \iff (ii)$

- **$(i) \implies (ii)$:** Supponiamo che $\displaystyle \sum_{n=0}^{+\infty} |a_n| < +\infty$. Poiché le serie $\sum a_n^+$, $\sum a_n^-$ e $\sum |a_n|$ sono tutte a termini positivi e verificano $0 \le a_n^+ \le |a_n|$ e $0 \le a_n^- \le |a_n|$ per ogni $n \in \mathbb{N}$, applicando il **criterio del confronto** (Teorema 3.1, Lez. 25) si ottiene immediatamente:
$$
\sum_{n=0}^{+\infty} a_n^+ < +\infty \qquad \text{e} \qquad \sum_{n=0}^{+\infty} a_n^- < +\infty,
$$
  cioè entrambe le serie $\sum a_n^+$ e $\sum a_n^-$ sono convergenti.

- **$(ii) \implies (i)$:** Supponiamo che $\sum_{n=0}^{+\infty} a_n^+$ e $\sum_{n=0}^{+\infty} a_n^-$ siano entrambe convergenti. Poiché $|a_n| = a_n^+ + a_n^-$ per ogni $n \in \mathbb{N}$, per la **linearità della somma di una serie convergente** (Proposizione 2.7, Lez. 24) anche la serie somma $\sum_{n=0}^{+\infty} (a_n^+ + a_n^-) = \sum_{n=0}^{+\infty} |a_n|$ è convergente e vale:
$$
\sum_{n=0}^{+\infty} |a_n| = \sum_{n=0}^{+\infty} a_n^+ + \sum_{n=0}^{+\infty} a_n^- < +\infty.
$$
  Dunque $\sum a_n$ è assolutamente convergente.

#### Parte 2 — Convergenza semplice e disuguaglianza triangolare generalizzata

Supponiamo ora che valga $(i)$, e quindi anche $(ii)$: le serie $\sum_{n=0}^{+\infty} a_n^+$ e $\sum_{n=0}^{+\infty} a_n^-$ sono entrambe convergenti (con somme finite e positive $\ge 0$).
Poiché $a_n = a_n^+ - a_n^-$ per ogni $n \in \mathbb{N}$, applicando nuovamente la **linearità della somma di una serie convergente** (Proposizione 2.7, Lez. 24) si deduce che la serie $\displaystyle \sum_{n=0}^{+\infty} a_n$ è **convergente** e la sua somma vale:
$$
\sum_{n=0}^{+\infty} a_n = \sum_{n=0}^{+\infty} a_n^+ - \sum_{n=0}^{+\infty} a_n^-.
$$
Infine, applicando la disuguaglianza triangolare dei numeri reali ($|u - v| \le |u| + |v|$) e ricordando che $\sum_{n=0}^{+\infty} a_n^+ \ge 0$ e $\sum_{n=0}^{+\infty} a_n^- \ge 0$, otteniamo:
$$
\left|\sum_{n=0}^{+\infty} a_n\right| = \left|\sum_{n=0}^{+\infty} a_n^+ - \sum_{n=0}^{+\infty} a_n^-\right| \le \left|\sum_{n=0}^{+\infty} a_n^+\right| + \left|-\sum_{n=0}^{+\infty} a_n^-\right| = \sum_{n=0}^{+\infty} a_n^+ + \sum_{n=0}^{+\infty} a_n^- = \sum_{n=0}^{+\infty} |a_n|. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> **Chiesto negli Appelli 18.01.2023 A/B e 08.04.2025 (`Domanda 1.3`/`1.4`)!**
> - **Domanda opzionale fissa (1 punto):** *"Dare un esempio di serie convergente ma NON assolutamente convergente."*
>   **Risposta standard (Osservazione 2.3, Lez. 27):** la **serie armonica a segni alterni** $\displaystyle \sum_{n=1}^{+\infty} \frac{(-1)^n}{n}$ converge per il [[Definizioni, concetti e risultati (senza dimostrazione)#25. Serie numeriche a segno alterno e criterio di Leibniz. Serie a termini di segno qualunque: serie assolutamente convergenti e disuguaglianza triangolare generalizzata|criterio di Leibniz]] (poiché $1/n$ è positiva, decrescente e tende a $0$), ma la serie dei valori assoluti $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n}$ è la serie armonica, che **diverge**!
> - **Parallelismo da notare:** questa dimostrazione (via $a_n^+$ e $a_n^-$) ha esattamente la stessa struttura della dimostrazione per le funzioni **assolutamente integrabili in senso improprio** (Teorema 2.2, Lez. 48, via $f^+$ e $f^-$)!

---

## 13. Teorema sui criteri di integrabilità secondo Riemann

> [!abstract] Enunciato
> **Riferimento:** Lezione 40, Teorema 3.5 (`FdM Lessons 2025.pdf`, pp. 419–420).
>
> - **Ipotesi:** Sia $f : [a, b] \to \mathbb{R}$ ($a, b \in \mathbb{R}$ con $a < b$) una funzione **limitata**.
> - **Tesi:** Le seguenti tre affermazioni sono equivalenti:
>   - *(i)* $f$ è **[[Definizioni, concetti e risultati (senza dimostrazione)#33. Integrale secondo Riemann. Suddivisioni di intervalli e relazione di finezza. Somme inferiori e superiori di una funzione. Definizione di funzione integrabile secondo Riemann e di integrale di Riemann. Criteri di integrabilità. Interpretazione geometrica dell'integrale. Esempi: integrabilità delle funzioni costanti; area di un segmento di parabola; non integrabilità della funzione di Dirichlet. Additività dell'integrale sui sottointervalli|integrabile secondo Riemann]]** su $[a, b]$ (cioè $\sup_{P \in \mathcal{D}([a, b])} s(f, P) = \inf_{P \in \mathcal{D}([a, b])} S(f, P)$);
>   - *(ii)* $\forall \varepsilon > 0,\ \exists P \in \mathcal{D}([a, b])$ tale che $S(f, P) - s(f, P) < \varepsilon$;
>   - *(iii)* esiste una successione di suddivisioni $(P_n)_{n \in \mathbb{N}} \subset \mathcal{D}([a, b])$ tale che:
> $$
> \lim_{n \to +\infty} \big(S(f, P_n) - s(f, P_n)\big) = 0.
> $$
>   Inoltre, se vale *(iii)* (e quindi valgono anche *(i)* e *(ii)*), allora le somme inferiori e superiori lungo $(P_n)$ convergono entrambe all'integrale di $f$:
> $$
> \lim_{n \to +\infty} s(f, P_n) = \lim_{n \to +\infty} S(f, P_n) = \int_a^b f.
> $$

### Dimostrazione

Consideriamo gli insiemi numerici delle somme inferiori e delle somme superiori di $f$:
$$
A := \{s(f, P) \mid P \in \mathcal{D}([a, b])\}, \qquad B := \{S(f, P) \mid P \in \mathcal{D}([a, b])\}.
$$
Per il Lemma 3.3 (Lez. 40), $A$ e $B$ sono non vuoti e **separati** ($A \le B$, cioè $\forall R, Q \in \mathcal{D}([a, b]) : s(f, R) \le S(f, Q)$). Per definizione, *(i)* significa che $A$ e $B$ sono **contigui** ($\sup A = \inf B$). Applicando la [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#2. Proposizione sulla caratterizzazione degli insiemi contigui|caratterizzazione degli insiemi contigui]] (Proposizione 2.2, Lez. 8 / Proposizione 1.1, Lez. 40), la condizione *(i)* è equivalente a:
$$
\forall \varepsilon > 0,\ \exists Q, R \in \mathcal{D}([a, b]) \text{ tali che } S(f, Q) - s(f, R) < \varepsilon. \tag{$\star$}
$$

Dimostriamo ora il ciclo di implicazioni $(i) \implies (ii) \implies (iii) \implies (i)$:

1. **$(i) \implies (ii)$:**
   Fissiamo $\varepsilon > 0$. Per l'equivalenza $(\star)$ esistono due suddivisioni $Q, R \in \mathcal{D}([a, b])$ tali che $S(f, Q) - s(f, R) < \varepsilon$. Consideriamo la suddivisione unione $P := Q \cup R \in \mathcal{D}([a, b])$, che è **più fine** sia di $Q$ sia di $R$ ($Q \subset P$ e $R \subset P$). Per la proprietà di finezza (Lemma 3.3(i), Lez. 40) si ha:
$$
s(f, R) \le s(f, P) \le S(f, P) \le S(f, Q).
$$
   Ne segue immediatamente:
$$
S(f, P) - s(f, P) \le S(f, Q) - s(f, R) < \varepsilon,
$$
   che prova *(ii)* (con una **sola** suddivisione $P$!).

2. **$(ii) \implies (iii)$:**
   Per ogni $n \in \mathbb{N}$, applichiamo *(ii)* scegliendo $\varepsilon_n := \frac{1}{n + 1} > 0$: esiste dunque una suddivisione $P_n \in \mathcal{D}([a, b])$ tale che:
$$
0 \le S(f, P_n) - s(f, P_n) < \frac{1}{n + 1}.
$$
   Poiché $\lim_{n \to +\infty} \frac{1}{n + 1} = 0$, per il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema dei carabinieri]] si ottiene:
$$
\lim_{n \to +\infty} \big(S(f, P_n) - s(f, P_n)\big) = 0,
$$
   che prova *(iii)*.

3. **$(iii) \implies (i)$:**
   Sia $(P_n)_{n \in \mathbb{N}}$ la successione di suddivisioni data da *(iii)* e fissiamo un arbitrario $\varepsilon > 0$. Poiché $\lim_{n \to +\infty} \big(S(f, P_n) - s(f, P_n)\big) = 0$ (e $S(f, P_n) - s(f, P_n) \ge 0$), dalla definizione di limite di successione esiste almeno un indice $n \in \mathbb{N}$ tale che:
$$
S(f, P_n) - s(f, P_n) < \varepsilon.
$$
   Questo verifica la condizione $(\star)$ (con $Q = R = P_n$), e dunque prova *(i)* (gli insiemi $A$ e $B$ sono contigui, cioè $f \in \mathcal{R}([a, b])$).

#### Dimostrazione della seconda parte (convergenza di $s(f, P_n)$ e $S(f, P_n)$ all'integrale)
Supponiamo che valga *(iii)*. Per quanto appena dimostrato, $f$ è integrabile su $[a, b]$ e $\int_a^b f$ è l'unico elemento separatore tra $A$ e $B$; quindi, per ogni $n \in \mathbb{N}$:
$$
s(f, P_n) \le \int_a^b f \le S(f, P_n).
$$
Da questa doppia disuguaglianza si ricavano entrambe le stime:
$$
0 \le \int_a^b f - s(f, P_n) \le S(f, P_n) - s(f, P_n),
$$
$$
0 \le S(f, P_n) - \int_a^b f \le S(f, P_n) - s(f, P_n).
$$
Poiché per ipotesi $\lim_{n \to +\infty} \big(S(f, P_n) - s(f, P_n)\big) = 0$, applicando il Teorema dei carabinieri a entrambe le catene di disuguaglianze segue $\int_a^b f - s(f, P_n) \to 0$ e $S(f, P_n) - \int_a^b f \to 0$, ossia:
$$
\lim_{n \to +\infty} s(f, P_n) = \lim_{n \to +\infty} S(f, P_n) = \int_a^b f. \qquad \blacksquare
$$

> [!warning] Attenzione / Focus Appelli
> **Chiesto negli Appelli 01.09.2023 (`Domanda 1.2`) e 03.11.2023 (`Domanda 1.2a`)!**
> - **Ipotesi da scrivere sempre in apertura:** $f : [a, b] \to \mathbb{R}$ **limitata**!
> - **Passaggio decisivo in $(i) \implies (ii)$:** la caratterizzazione degli insiemi contigui dà *due* suddivisioni $Q$ e $R$ potenzialmente diverse tali che $S(f, Q) - s(f, R) < \varepsilon$; il trucco fondamentale è prendere la **suddivisione comune $P = Q \cup R$** e usare la monotonia rispetto alla finezza ($s(f, R) \le s(f, P) \le S(f, P) \le S(f, Q)$)!
> - **Connessione diretta:** il criterio *(iii)* si usa immediatamente nel [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#14. Teorema sulla integrabilità delle funzioni monotone|Teorema 14 (funzioni monotone)]], mentre il criterio *(ii)* si usa nel [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#16. Teorema sulla integrabilità delle funzioni continue su un intervallo compatto|Teorema 16 (funzioni continue su compatto)]]!

---

## 14. Teorema sulla integrabilità delle funzioni monotone

> [!abstract] Enunciato
> **Riferimento:** Lezione 41, Teorema 4.1 (`FdM Lessons 2025.pdf`, pp. 426–427).
>
> - **Ipotesi:** Sia $f : [a, b] \to \mathbb{R}$ ($a, b \in \mathbb{R}$ con $a < b$) una funzione **monotona** (crescente oppure decrescente) sull'intervallo chiuso e limitato $[a, b]$.
> - **Tesi:** La funzione $f$ è **limitata** e **integrabile secondo Riemann** su $[a, b]$ ($f \in \mathcal{R}([a, b])$).

### Dimostrazione

Distinguiamo i due casi: $f$ crescente e $f$ decrescente.

#### Caso 1: $f$ è crescente su $[a, b]$

1. **Limitatezza di $f$:** per ogni $x \in [a, b]$ si ha $a \le x \le b$; essendo $f$ crescente segue:
$$
\forall x \in [a, b] : f(a) \le f(x) \le f(b).
$$
   Dunque $f(a)$ è un minorante e $f(b)$ è un maggiorante di $f$ su $[a, b]$: $f$ è **limitata** su $[a, b]$ (requisito indispensabile per definire le somme di Riemann!).

2. **Costruzione della successione di suddivisioni equispaziate $(P_n)_{n \in \mathbb{N}^*}$:** per ogni $n \in \mathbb{N}^*$, dividiamo $[a, b]$ in $n$ sottointervalli di uguale ampiezza $h := \frac{b - a}{n} > 0$, ponendo:
$$
P_n := \{x_0, x_1, \dots, x_n\} \in \mathcal{D}([a, b]) \qquad \text{con } x_k := a + kh \quad (k = 0, 1, \dots, n).
$$
   Si ha evidentemente $x_0 = a$, $x_n = b$, e per ogni $k \in \{1, \dots, n\}$ il $k$-esimo sottointervallo $I_k = [x_{k-1}, x_k]$ ha ampiezza $x_k - x_{k-1} = h = \frac{b - a}{n}$.

3. **Calcolo di $S(f, P_n) - s(f, P_n)$ come somma telescopica:** poiché $f$ è **crescente** su ciascun sottointervallo $I_k = [x_{k-1}, x_k]$, il minimo di $f$ su $I_k$ è assunto nell'estremo sinistro $x_{k-1}$ e il massimo nell'estremo destro $x_k$:
$$
m_k := \inf_{I_k} f = f(x_{k-1}), \qquad M_k := \sup_{I_k} f = f(x_k) \qquad \forall k \in \{1, \dots, n\}.
$$
   Calcoliamo pertanto la differenza tra la somma superiore e la somma inferiore:
$$
\begin{aligned}
S(f, P_n) - s(f, P_n) &= \sum_{k=1}^{n} (M_k - m_k)(x_k - x_{k-1}) \\
&= \sum_{k=1}^{n} \big(f(x_k) - f(x_{k-1})\big) \cdot h \\
&= h \sum_{k=1}^{n} \big(f(x_k) - f(x_{k-1})\big).
\end{aligned}
$$
   La somma $\sum_{k=1}^{n} \big(f(x_k) - f(x_{k-1})\big)$ è **telescopica**: sviluppandola, tutti i termini intermedi si elidono a coppie:
$$
\big(f(x_1) - f(x_0)\big) + \big(f(x_2) - f(x_1)\big) + \dots + \big(f(x_n) - f(x_{n-1})\big) = f(x_n) - f(x_0) = f(b) - f(a).
$$
   Sostituendo $h = \frac{b - a}{n}$ otteniamo:
$$
S(f, P_n) - s(f, P_n) = \frac{b - a}{n}\,\big(f(b) - f(a)\big) \xrightarrow[n \to +\infty]{} 0.
$$

4. **Conclusione:** per il [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#13. Teorema sui criteri di integrabilità secondo Riemann|criterio di integrabilità secondo Riemann]] (Teorema 3.5(iii), Lez. 40), la funzione $f$ è integrabile secondo Riemann su $[a, b]$.

#### Caso 2: $f$ è decrescente su $[a, b]$
Per ogni $x \in [a, b]$ si ha $f(b) \le f(x) \le f(a)$, quindi $f$ è limitata. Con la stessa successione di suddivisioni equispaziate $P_n$ di passo $h = \frac{b - a}{n}$, su ogni sottointervallo $I_k = [x_{k-1}, x_k]$ risulta $m_k = \inf_{I_k} f = f(x_k)$ e $M_k = \sup_{I_k} f = f(x_{k-1})$. Pertanto la differenza $S(f, P_n) - s(f, P_n)$ è ancora una somma telescopica:
$$
S(f, P_n) - s(f, P_n) = h \sum_{k=1}^{n} \big(f(x_{k-1}) - f(x_k)\big) = \frac{b - a}{n}\,\big(f(a) - f(b)\big) \xrightarrow[n \to +\infty]{} 0.
$$
Per il criterio di integrabilità secondo Riemann, anche in questo caso $f \in \mathcal{R}([a, b])$. *(In alternativa, si può osservare che $-f$ è crescente, quindi integrabile per il Caso 1, e per linearità anche $f = -(-f)$ è integrabile.)* $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Domanda frequentissima** (`Domanda 1.2`, 2+10+2 punti: Appelli 03.11.2023, 23.01.2025 A/B, 19.02.2026)!
> - **Non dimenticare MAI il passo 1 (limitatezza):** prima di parlare di somme inferiori e superiori occorre sempre mostrare esplicitamente che $\forall x \in [a, b] : f(a) \le f(x) \le f(b)$!
> - **Domande opzionali d'esame (2 punti) puntualmente abbinate:**
>   1. *Appelli 23.01.2025 A/B:* **"Usando questo teorema, dare un esempio di funzione discontinua ma integrabile secondo Riemann su $[a, b]$."** Esempio perfetto: $f : [-1, 1] \to \mathbb{R}$, $f(x) = \operatorname{sgn}(x)$ (oppure $f : [0, 2] \to \mathbb{R}$, $f(x) = \lfloor x \rfloor$): è discontinua in $0$ (salto da $-1$ a $0$ a $1$), ma è **crescente** sull'intervallo chiuso e limitato $[-1, 1]$, quindi integrabile secondo Riemann per il Teorema 4.1!
>   2. *Appello 19.02.2026:* **"Se $f : [a, b] \to \mathbb{R}$ è crescente, mostrare che $f(a) \le \frac{1}{b - a}\int_a^b f \le f(b)$."** Poiché $\forall x \in [a, b] : f(a) \le f(x) \le f(b)$, per la monotonia dell'integrale (o direttamente per il [[Lista 1. Teoremi e risultati con dimostrazione#18. Teorema della media integrale|Teorema della media integrale]] con $m = f(a)$ e $M = f(b)$) si ha $f(a)(b - a) \le \int_a^b f \le f(b)(b - a)$, e dividendo per $b - a > 0$ si ottiene la tesi.

---

## 15. Teorema di Heine-Cantor sulla uniforme continuità

> [!abstract] Enunciato
> **Riferimento:** Lezione 42, Teorema 1.1 (`FdM Lessons 2025.pdf`, pp. 432–433).
>
> - **Ipotesi:** Siano $A \subset \mathbb{R}$ un insieme **[[Definizioni, concetti e risultati (senza dimostrazione)#20. Insiemi compatti. Teorema di Bolzano-Weierstrass sulle successioni limitate e teorema di Heine-Borel|compatto]]** (cioè chiuso e limitato) e $f : A \to \mathbb{R}$ una funzione **continua** su $A$.
> - **Tesi:** La funzione $f$ è **[[Definizioni, concetti e risultati (senza dimostrazione)#34. Integrabilità delle funzioni monotone su un intervallo chiuso e limitato. Funzioni uniformemente continue. Teorema di Heine-Cantor sulla uniforme continuità. Oscillazione di una funzione. Integrabilità delle funzioni continue su un intervallo compatto. Integrabilità delle funzioni limitate su un intervallo compatto con un numero finito di punti di discontinuità. Operazioni sulle funzioni integrabili: monotonia e linearità dell'integrale, integrabilità del prodotto e del valore assoluto e disuguaglianza triangolare per gli integrali. Significato geometrico dell'integrale per funzioni di segno qualunque|uniformemente continua]]** su $A$, ossia:
> $$
> \forall \varepsilon > 0,\ \exists \delta > 0 \text{ tale che } \forall x, y \in A : |x - y| < \delta \implies |f(x) - f(y)| < \varepsilon.
> $$

### Dimostrazione

Procediamo **per assurdo**. Supponiamo che $A$ sia compatto, $f : A \to \mathbb{R}$ sia continua su $A$, ma che $f$ **non** sia uniformemente continua su $A$.

1. **Negazione dell'uniforme continuità:** negando i quantificatori nella definizione di uniforme continuità, esiste un numero reale $\varepsilon > 0$ tale che:
$$
\forall \delta > 0,\ \exists x, y \in A \text{ tali che } |x - y| < \delta \text{ e } |f(x) - f(y)| \ge \varepsilon.
$$

2. **Costruzione di due successioni $(x_n)_{n \in \mathbb{N}}$ e $(y_n)_{n \in \mathbb{N}}$ in $A$:** per ogni $n \in \mathbb{N}$, scegliamo $\delta_n := \frac{1}{n + 1} > 0$. Per la proprietà precedente esistono due punti $x_n, y_n \in A$ tali che:
$$
\forall n \in \mathbb{N} : |x_n - y_n| < \frac{1}{n + 1} \qquad \text{e} \qquad |f(x_n) - f(y_n)| \ge \varepsilon. \tag{$\star$}
$$

3. **Estrazione per compattezza di $A$:** poiché $(x_n)_{n \in \mathbb{N}}$ è una successione a valori nell'insieme compatto $A$, per la definizione di compattezza (equivalente a chiuso e limitato per il Teorema di Heine-Borel) esiste una sottosuccessione $(x_{n_k})_{k \in \mathbb{N}}$ convergente a un punto $\bar{x} \in A$:
$$
\lim_{k \to +\infty} x_{n_k} = \bar{x} \in A.
$$

4. **Convergenza della corrispondente sottosuccessione $(y_{n_k})_{k \in \mathbb{N}}$ allo stesso punto $\bar{x}$:** dalla prima disuguaglianza in $(\star)$ valutata sugli indici $n_k$ ($k \in \mathbb{N}$) si ricava:
$$
\forall k \in \mathbb{N} : |y_{n_k} - x_{n_k}| < \frac{1}{n_k + 1} \iff x_{n_k} - \frac{1}{n_k + 1} < y_{n_k} < x_{n_k} + \frac{1}{n_k + 1}.
$$
   Poiché $n_k \to +\infty$ per $k \to +\infty$ (gli indici di una sottosuccessione sono strettamente crescenti, quindi $n_k \ge k$), si ha $\frac{1}{n_k + 1} \to 0$; pertanto entrambi i membri esterni convergono a $\bar{x}$:
$$
\lim_{k \to +\infty} \left(x_{n_k} - \frac{1}{n_k + 1}\right) = \bar{x} \qquad \text{e} \qquad \lim_{k \to +\infty} \left(x_{n_k} + \frac{1}{n_k + 1}\right) = \bar{x}.
$$
   Per il [[Lista 1. Teoremi e risultati con dimostrazione#5. Teorema dei carabinieri (o del confronto / della convergenza obbligata)|Teorema dei carabinieri]] segue:
$$
\lim_{k \to +\infty} y_{n_k} = \bar{x}.
$$

5. **Contraddizione mediante continuità di $f$ in $\bar{x}$:** poiché $f$ è continua nel punto $\bar{x} \in A$, per la [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#9. Caratterizzazione dei limiti e della continuità mediante successioni (Teorema Ponte)|caratterizzazione della continuità mediante successioni]] (Teorema 2.2, Lez. 21) si ha:
$$
\lim_{k \to +\infty} f(x_{n_k}) = f(\bar{x}) \qquad \text{e} \qquad \lim_{k \to +\infty} f(y_{n_k}) = f(\bar{x}).
$$
   Per linearità del limite e continuità del valore assoluto segue:
$$
\lim_{k \to +\infty} |f(x_{n_k}) - f(y_{n_k})| = |f(\bar{x}) - f(\bar{x})| = 0.
$$
   D'altra parte, dalla seconda disuguaglianza in $(\star)$ vale $|f(x_{n_k}) - f(y_{n_k})| \ge \varepsilon > 0$ per ogni $k \in \mathbb{N}$; per il [[Lista 1. Teoremi e risultati con dimostrazione#4. Teorema del prolungamento delle disuguaglianze|Teorema del prolungamento delle disuguaglianze]] dovrebbe risultare $0 \ge \varepsilon > 0$, che è una contraddizione!

Pertanto l'ipotesi assurda è falsa e $f$ è **uniformemente continua** su $A$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> **Chiesto negli Appelli 19.02.2024 A e 19.02.2024 B (`Domanda 1.2`, 2+10+2 punti)!**
> - **Attenzione alla negazione dei quantificatori:** molti studenti sbagliano scrivendo `|f(x) - f(y)| > \varepsilon` oppure dimenticano che $\varepsilon$ è **fissato prima** e indipendente da $\delta$. La negazione esatta di $\forall \varepsilon > 0\ \exists \delta > 0\ \forall x, y : |x-y| < \delta \Rightarrow |f(x)-f(y)| < \varepsilon$ è $\exists \varepsilon > 0\ \forall \delta > 0\ \exists x, y : |x-y| < \delta \text{ e } |f(x)-f(y)| \ge \varepsilon$!
> - **Domanda opzionale d'esame (Appelli 19.02.2024 A/B, 2 punti):** *"Dare un esempio di funzione uniformemente continua su un intervallo illimitato."* (Mostra che la compattezza è sufficiente ma non necessaria!)
>   - *Esempio 1 (via Lipschitz):* $f : \mathbb{R} \to \mathbb{R}$, $f(x) = \operatorname{sen} x$ (oppure $f(x) = x$, o $f(x) = \cos x$), che è Lipschitziana con $L = 1$ e dunque uniformemente continua su $\mathbb{R}$.
>   - *Esempio 2 (non Lipschitziano, Esempio 5.5 Lez. 41):* $f : [0, +\infty[ \to \mathbb{R}$, $f(x) = \sqrt{x}$ è uniformemente continua su $[0, +\infty[$ (poiché $|\sqrt{x} - \sqrt{y}| \le \sqrt{|x - y|}$, basta $\delta = \varepsilon^2$).
> - **Controesempi se manca la compattezza:** $f(x) = x^2$ su $\mathbb{R}$ (non limitato) e $f(x) = 1/x$ su $]0, 1]$ (non chiuso) sono continue ma **non** uniformemente continue!

---

## 16. Teorema sulla integrabilità delle funzioni continue su un intervallo compatto

> [!abstract] Enunciato
> **Riferimento:** Lezione 42, Teorema 1.5 (`FdM Lessons 2025.pdf`, pp. 434–435).
>
> - **Ipotesi:** Sia $f : [a, b] \to \mathbb{R}$ ($a, b \in \mathbb{R}$ con $a < b$) una funzione **continua** sull'intervallo chiuso e limitato (compatto) $[a, b]$.
> - **Tesi:** La funzione $f$ è **integrabile secondo Riemann** su $[a, b]$ ($f \in \mathcal{R}([a, b])$).

### Dimostrazione

#### Passo 1 — Limitatezza di $f$ e riscrittura del criterio di integrabilità tramite l'oscillazione
Poiché $[a, b]$ è un insieme compatto e $f$ è continua su $[a, b]$, per il [[Lista 1. Teoremi e risultati con dimostrazione#8. Teorema di Weierstrass e necessità delle ipotesi del teorema|Teorema di Weierstrass]] (Teorema 2.5, Lez. 22) $f$ ammette minimo e massimo assoluti su $[a, b]$, e in particolare **$f$ è limitata** su $[a, b]$.

Data una qualunque suddivisione $P = \{a = x_0 < x_1 < \dots < x_n = b\} \in \mathcal{D}([a, b])$, indicati con $I_k := [x_{k-1}, x_k]$, $|I_k| := x_k - x_{k-1}$, $m_k := \inf_{I_k} f$, $M_k := \sup_{I_k} f$, e con $\omega_f(I_k) := \sup_{I_k} f - \inf_{I_k} f = M_k - m_k$ l'**[[Definizioni, concetti e risultati (senza dimostrazione)#34. Integrabilità delle funzioni monotone su un intervallo chiuso e limitato. Funzioni uniformemente continue. Teorema di Heine-Cantor sulla uniforme continuità. Oscillazione di una funzione. Integrabilità delle funzioni continue su un intervallo compatto. Integrabilità delle funzioni limitate su un intervallo compatto con un numero finito di punti di discontinuità. Operazioni sulle funzioni integrabili: monotonia e linearità dell'integrale, integrabilità del prodotto e del valore assoluto e disuguaglianza triangolare per gli integrali. Significato geometrico dell'integrale per funzioni di segno qualunque|oscillazione]]** di $f$ su $I_k$ (Definizione 1.2 e Osservazione 1.4, Lez. 42), vale l'identità:
$$
S(f, P) - s(f, P) = \sum_{k=1}^{n} (M_k - m_k)(x_k - x_{k-1}) = \sum_{k=1}^{n} |I_k|\,\omega_f(I_k).
$$
Pertanto, per il [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#13. Teorema sui criteri di integrabilità secondo Riemann|criterio di integrabilità secondo Riemann]] (Teorema 3.5(ii), Lez. 40), per provare $f \in \mathcal{R}([a, b])$ è sufficiente dimostrare che:
$$
\forall \varepsilon > 0,\ \exists P = \{a = x_0 < \dots < x_n = b\} \in \mathcal{D}([a, b]) \text{ tale che } \sum_{k=1}^{n} |I_k|\,\omega_f(I_k) < \varepsilon.
$$

#### Passo 2 — Uniforme continuità e stima dell'oscillazione (Heine-Cantor)
Poiché $[a, b]$ è compatto e $f$ è continua su $[a, b]$, per il [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#15. Teorema di Heine-Cantor sulla uniforme continuità|Teorema di Heine-Cantor]] (Teorema 1.1, Lez. 42) **$f$ è uniformemente continua su $[a, b]$**.

Fissiamo un arbitrario $\varepsilon > 0$ e definiamo la soglia strettamente positiva:
$$
\varepsilon' := \frac{\varepsilon}{b - a + 1} > 0.
$$
Per l'uniforme continuità di $f$ su $[a, b]$, in corrispondenza di $\varepsilon'$ esiste $\delta > 0$ tale che:
$$
\forall x, y \in [a, b] : |x - y| < \delta \implies |f(x) - f(y)| < \frac{\varepsilon}{b - a + 1}.
$$
Di conseguenza, per **ogni** sottointervallo compatto $I \subset [a, b]$ di ampiezza $|I| < \delta$, presi comunque $x, y \in I$ risulta $|x - y| \le |I| < \delta$, quindi $|f(x) - f(y)| < \frac{\varepsilon}{b - a + 1}$; passando all'estremo superiore su $x, y \in I$ (Proposizione 1.3(iii), Lez. 42: $\omega_f(I) = \sup_{x, y \in I} |f(x) - f(y)|$) si ottiene:
$$
|I| < \delta \implies \omega_f(I) \le \frac{\varepsilon}{b - a + 1}.
$$

#### Passo 3 — Scelta della suddivisione $P$ e conclusione
Scegliamo una suddivisione $P = \{a = x_0 < x_1 < \dots < x_n = b\} \in \mathcal{D}([a, b])$ i cui sottointervalli $I_k = [x_{k-1}, x_k]$ abbiano tutti ampiezza minore di $\delta$, ossia:
$$
\max_{1 \le k \le n} |I_k| < \delta.
$$
*(Una tale suddivisione esiste sempre: per la [[Definizioni, concetti e risultati (senza dimostrazione)#4. Forme equivalenti dell'assioma di completezza di $\mathbb{R}$ e proprietà di Archimede|proprietà di Archimede]], basta prendere $n \in \mathbb{N}^*$ tale che $n > \frac{b - a}{\delta}$ e scegliere la suddivisione equispaziata $x_k = a + k\frac{b - a}{n}$, per cui $|I_k| = \frac{b - a}{n} < \delta$ per ogni $k = 1, \dots, n$.)*

Allora, per ogni $k \in \{1, \dots, n\}$ si ha $\omega_f(I_k) \le \frac{\varepsilon}{b - a + 1}$. Sostituendo nella somma delle oscillazioni e ricordando che $\sum_{k=1}^{n} |I_k| = \sum_{k=1}^{n} (x_k - x_{k-1}) = b - a$, otteniamo:
$$
S(f, P) - s(f, P) = \sum_{k=1}^{n} |I_k|\,\omega_f(I_k) \le \frac{\varepsilon}{b - a + 1} \sum_{k=1}^{n} |I_k| = \frac{\varepsilon}{b - a + 1}\,(b - a) < \varepsilon,
$$
dove l'ultima disuguaglianza stretta vale perché $0 < \frac{b - a}{b - a + 1} < 1$ e $\varepsilon > 0$.

Data l'arbitrarietà di $\varepsilon > 0$, il criterio di integrabilità secondo Riemann è soddisfatto e dunque $f \in \mathcal{R}([a, b])$. $\blacksquare$

> [!warning] Attenzione / Focus Appelli
> - **Perché il docente usa $\frac{\varepsilon}{b - a + 1}$ invece di $\frac{\varepsilon}{b - a}$?** Perché da $|f(x) - f(y)| < \varepsilon'$ segue $\omega_f(I_k) = \sup_{x, y \in I_k} |f(x) - f(y)| \le \varepsilon'$ (disuguaglianza **larga** $\le$, non stretta $<$!). Scegliendo $\varepsilon' = \frac{\varepsilon}{b - a + 1}$ si garantisce la disuguaglianza **stretta** $\frac{b - a}{b - a + 1}\varepsilon < \varepsilon$ richiesta dal criterio $S(f, P) - s(f, P) < \varepsilon$! (In alternativa, si può usare $\frac{\varepsilon}{2(b - a)}$, che produce $\le \frac{\varepsilon}{2} < \varepsilon$.)
> - **Catena logica dei 3 teoremi della Lezione 40–42:**
>   [[Lista 1. Teoremi e risultati con dimostrazione#8. Teorema di Weierstrass e necessità delle ipotesi del teorema|Weierstrass]] (limitatezza) + [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#15. Teorema di Heine-Cantor sulla uniforme continuità|Heine-Cantor]] (controllo uniforme dell'oscillazione $\omega_f(I_k)$) + [[Lista 2. Ulteriori teoremi e risultati con dimostrazione#13. Teorema sui criteri di integrabilità secondo Riemann|Criterio di integrabilità (Teorema 13)]] $\implies$ **Integrabilità delle funzioni continue su $[a, b]$**!
> - **Estensione immediata (Teorema 1.7, Lez. 42):** una funzione limitata su $[a, b]$ con un numero finito di punti di discontinuità è ancora integrabile (si isolano le discontinuità in sottointervalli abbastanza piccoli il cui contributo all'oscillazione è $< \varepsilon/2$ e si applica questo teorema sui compatti residui di continuità).
