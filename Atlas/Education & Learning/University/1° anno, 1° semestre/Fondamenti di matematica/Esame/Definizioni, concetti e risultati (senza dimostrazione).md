---
corso: Fondamenti di Matematica (Canale I, Ingegneria Informatica e Automatica, Sapienza)
tipo: Definizioni, concetti e risultati (senza dimostrazione)
fonte: FdM Lessons 2025 (Prof. Saverio Salzo), Lista argomenti esame, Appelli e Risposte Appelli 2023-2026
tags:
  - analisi-matematica
  - fondamenti-di-matematica
  - esame
  - definizioni
  - teoria
---
 
# Definizioni, concetti e risultati (senza dimostrazione)

> [!info] Convenzioni notazionali del corso (Prof. Saverio Salzo)
> - **Inclusione:** $A \subset B$ indica l'inclusione non stretta ($\forall x,\, x \in A \Rightarrow x \in B$).
> - **Intervalli aperti / semiaperti:** si usano parentesi quadre rivolte verso l'esterno: $]a, b[$, $[a, b[$, $]a, b]$, $[a, +\infty[$, $]-\infty, a[$.
> - **Insiemi numerici e segni:** $\mathbb{N}^* = \mathbb{N} \setminus \{0\}$, $\mathbb{R}^* = \mathbb{R} \setminus \{0\}$, $\mathbb{R}_+ = \{x \in \mathbb{R} \mid x \ge 0\}$ (numeri *positivi*), $\mathbb{R}_+^* = \{x \in \mathbb{R} \mid x > 0\}$ (numeri *strettamente positivi*). Analogamente un numero $x$ è *negativo* se $x \le 0$.
> - **Logaritmo naturale:** si denota sempre con $\log x$ (omettendo la base $e$).
> - **Insiemi forati:** $A_{x_0} := A \setminus \{x_0\}$, $A_{x_0}^- := \{x \in A \mid x < x_0\}$, $A_{x_0}^+ := \{x \in A \mid x > x_0\}$.

---

## 1. Funzioni iniettive, surgettive e bigettive. Funzioni composte. Definizione di funzioni invertibili e di funzioni inverse

**Riferimento:** Lezione 4, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 27–33).

### Definizione / Enunciato formale

**Funzioni iniettive, surgettive e bigettive (Definizione 1.1, Lez. 4).** Sia $f : A \to B$ una funzione.
- $f$ si dice **iniettiva** (o *ingettiva*) se:
$$
(\forall x_1 \in A)(\forall x_2 \in A)\big(x_1 \neq x_2 \Rightarrow f(x_1) \neq f(x_2)\big).
$$
  Equivalentemente (per contronominale):
$$
(\forall x_1 \in A)(\forall x_2 \in A)\big(f(x_1) = f(x_2) \Rightarrow x_1 = x_2\big),
$$
  oppure: $\forall y \in B$ esiste **al più** un $x \in A$ tale che $f(x) = y$.
- $f$ si dice **suriettiva** (o *surgettiva*) se:
$$
(\forall y \in B)(\exists x \in A)\big(f(x) = y\big),
$$
  o equivalentemente se $f(A) = B$.
- $f$ si dice **bigettiva** (o *biiettiva*) se è contemporaneamente iniettiva e surgettiva, cioè se:
$$
(\forall y \in B)(\exists !\, x \in A)\big(f(x) = y\big).
$$

**Funzione composta (Definizione 1.5 e Osservazione 1.9, Lez. 4).** Siano $f : A \to B$ e $g : B \to C$ due funzioni (più in generale $f : A \to B'$ e $g : B \to C$ con $f(A) \subset B$). Si definisce la **funzione composta** di $f$ e $g$, denotata con $g \circ f : A \to C$, ponendo:
$$
\forall x \in A : (g \circ f)(x) = g(f(x)).
$$

**Funzioni invertibili e funzione inversa (Teorema 1.10 e Definizione 1.16, Lez. 4).**
- **Caratterizzazione per funzioni bigettive (Teorema 1.10):** Sia $f : A \to B$. Sono equivalenti:
  1. $f$ è bigettiva;
  2. esiste una funzione $g : B \to A$ tale che $g \circ f = i_A$ e $f \circ g = i_B$, ossia:
$$
\forall x \in A : g(f(x)) = x \qquad \text{e} \qquad \forall y \in B : f(g(y)) = y.
$$
  In tal caso $g$ è **unica**, si chiama **funzione inversa** di $f$ e si denota con $f^{-1} : B \to A$.
- **Definizione estesa (Definizione 1.16):** Una funzione $f : A \to B$ si dice **invertibile** se è **iniettiva**. In tal caso la sua **funzione inversa** è definita sull'immagine $f(A)$ come:
$$
f^{-1} : f(A) \to A, \qquad \forall y \in f(A) : f^{-1}(y) = x,
$$
  dove $x$ è l'unico elemento di $A$ tale che $f(x) = y$. Risultano $f^{-1} \circ f = i_A$ e $f \circ f^{-1} = i_{f(A)}$.

### Proprietà e osservazioni essenziali
- **Interpretazione tramite l'equazione $f(x) = y$ ($y \in B$):**
  - $f$ surgettiva $\iff$ l'equazione ha *almeno* una soluzione per ogni $y \in B$;
  - $f$ iniettiva $\iff$ l'equazione ha *al più* una soluzione per ogni $y \in B$;
  - $f$ bigettiva $\iff$ l'equazione ha *esattamente* una soluzione per ogni $y \in B$.
- **Proprietà della composizione:**
  - Associativa: $h \circ (g \circ f) = (h \circ g) \circ f$.
  - Elemento neutro: $i_B \circ f = f$ e $f \circ i_A = f$.
  - **Non è commutativa** in generale: es. $f(x) = \operatorname{sen} x$ e $g(x) = x^2$ danno $(g \circ f)(x) = (\operatorname{sen} x)^2 \neq \operatorname{sen}(x^2) = (f \circ g)(x)$.
- **Inversa della composta (Teorema 1.15):** Se $f : A \to B$ e $g : B \to C$ sono bigettive, allora $g \circ f$ è bigettiva e:
$$
(g \circ f)^{-1} = f^{-1} \circ g^{-1}.
$$
- **Relazione fondamentale e grafico:** Per $f$ bigettiva vale $\forall x \in A,\, \forall y \in B : f(x) = y \iff x = f^{-1}(y)$, ovvero $(x, y) \in G_f \iff (y, x) \in G_{f^{-1}}$. Il grafico di $f^{-1}$ è il simmetrico del grafico di $f$ rispetto alla bisettrice $y = x$.
- **Immagini e controimmagini:** Se $f$ è iniettiva e $X \subset A$, allora $f^{-1}(f(X)) = X$; se $f$ è surgettiva e $Y \subset B$, allora $f(f^{-1}(Y)) = Y$.

> [!tip] Focus Appelli
> La composizione di funzioni compare negli esercizi sul dominio massimale (es. Appello 05.07.2023, Esercizio 2.3: date $f(x) = \cos x$, $g(x) = x^2$ e $h(x) = \log x$, determinare espressione e dominio di $h(g(f(x))) = \log(\cos^2 x)$). Per il punteggio pieno bisogna imporre che l'immagine di ogni funzione interna rientri nel dominio della funzione esterna (qui $\cos^2 x > 0 \iff \cos x \neq 0 \iff x \neq \frac{\pi}{2} + k\pi,\, k \in \mathbb{Z}$).

---

## 2. Principio di induzione e disuguaglianza di Bernoulli

**Riferimento:** Lezione 6, Sezione 5 (`FdM Lessons 2025.pdf`, pp. 50–52) e Lezione 7, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 57–58).

### Definizione / Enunciato formale

**Insieme induttivo e $\mathbb{N}$ (Definizioni 5.1 e 5.3, Lez. 6).** Un sottoinsieme $A \subset \mathbb{R}$ si dice **induttivo** se:
1. $0 \in A$;
2. $\forall x \in \mathbb{R} : x \in A \Rightarrow x + 1 \in A$.

L'insieme dei **numeri naturali** $\mathbb{N}$ è definito come il più piccolo (rispetto all'inclusione) sottoinsieme induttivo di $\mathbb{R}$.

**Principio di induzione — 1ª forma (Teorema 5.4, Lez. 6).** Sia $A \subset \mathbb{N}$ tale che:
1. $0 \in A$;
2. $\forall n \in \mathbb{N} : n \in A \Rightarrow n + 1 \in A$.

Allora $A = \mathbb{N}$.

**Principio di induzione — 2ª forma (Teorema 5.5, Lez. 6).** Sia $P(n)$ un predicato su $\mathbb{N}$ (con $n$ variabile libera). Supponiamo che:
1. $P(0)$ è vera (*base dell'induzione*);
2. $\forall n \in \mathbb{N} : P(n) \Rightarrow P(n+1)$ (*passo induttivo*).

Allora $P(n)$ è vera per ogni $n \in \mathbb{N}$.

**Disuguaglianza di Bernoulli (Proposizione 2.9, Lez. 7).** Sia $x \in \mathbb{R}$ con $x \ge -1$. Allora:
$$
\forall n \in \mathbb{N} : (1 + x)^n \ge 1 + nx,
$$
con la convenzione $0^0 = 1$.

### Proprietà e osservazioni essenziali
- **Ipotesi critica della disuguaglianza di Bernoulli:** la condizione $x \ge -1$ è essenziale perché nel passo induttivo si moltiplica la disuguaglianza per $(1 + x) \ge 0$, conservandone il verso.
- **Corollario fondamentale (Corollario 2.10, Lez. 7):** ponendo $x = 1$ nella disuguaglianza di Bernoulli si ottiene $\forall n \in \mathbb{N} : 2^n = (1 + 1)^n \ge 1 + n > n$.
- **Principio del buon ordinamento (Teorema 2.11, Lez. 7):** conseguenza del principio di induzione; ogni sottoinsieme non vuoto di $\mathbb{N}$ è dotato di minimo (e ogni sottoinsieme non vuoto e limitato superiormente di $\mathbb{N}$ è dotato di massimo).
- **Variante con base $n_0 \in \mathbb{N}$:** se si verifica $P(n_0)$ e $\forall n \ge n_0,\, P(n) \Rightarrow P(n+1)$, allora $P(n)$ è vera per ogni $n \ge n_0$.

> [!tip] Focus Appelli
> La disuguaglianza di Bernoulli è anche il **Teorema 1 della Lista 2** (con dimostrazione) e viene usata frequentemente come strumento ausiliario per maggiorare/minorare successioni (es. $2^n > n$ nel calcolo di $\inf$, nei limiti e nella convergenza di serie). Ricordare sempre l'ipotesi $x \ge -1$ e la convenzione $0^0 = 1$ (per $x = -1, n = 0$).

---

## 3. Massimi, minimi, maggioranti, minoranti, insiemi limitati superiormente e inferiormente in $\mathbb{R}$. Estremo superiore e inferiore in $\mathbb{R}$ con le due proprietà caratteristiche

**Riferimento:** Lezione 5, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 36–39) e Lezione 8, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 68–69). ^def-3

### Definizione / Enunciato formale

Sia $A \subset \mathbb{R}$ un sottoinsieme **non vuoto**.

- **Maggiorante e insieme limitato superiormente:** Un numero $M \in \mathbb{R}$ si dice **maggiorante** di $A$ se $\forall x \in A : x \le M$. L'insieme $A$ si dice **limitato superiormente** in $\mathbb{R}$ se ammette almeno un maggiorante, cioè $\exists M \in \mathbb{R} \text{ t.c. } \forall x \in A : x \le M$ (altrimenti si dice *illimitato superiormente*).
- **Minorante e insieme limitato inferiormente:** Un numero $m \in \mathbb{R}$ si dice **minorante** di $A$ se $\forall x \in A : m \le x$. L'insieme $A$ si dice **limitato inferiormente** in $\mathbb{R}$ se ammette almeno un minorante, cioè $\exists m \in \mathbb{R} \text{ t.c. } \forall x \in A : m \le x$ (altrimenti si dice *illimitato inferiormente*).
- **Insieme limitato:** $A$ si dice **limitato** in $\mathbb{R}$ se è limitato sia superiormente sia inferiormente, cioè $\exists m, M \in \mathbb{R}$ tali che $\forall x \in A : m \le x \le M$. Equivalentemente:
$$
A \text{ è limitato in } \mathbb{R} \iff \exists C \ge 0 \text{ t.c. } \forall x \in A : |x| \le C.
$$
- **Massimo e minimo:**
  - Un elemento $a \in A$ si dice **massimo** di $A$ se è un maggiorante di $A$ che appartiene ad $A$, cioè $a \in A$ e $\forall x \in A : x \le a$. Se esiste, è unico (per antisimmetria di $\le$) e si indica con $\max A$.
  - Un elemento $a \in A$ si dice **minimo** di $A$ se è un minorante di $A$ che appartiene ad $A$, cioè $a \in A$ e $\forall x \in A : a \le x$. Se esiste, è unico e si indica con $\min A$.
- **Estremo superiore (Definizione 2.4, Lez. 5):** Se $A$ è limitato superiormente in $\mathbb{R}$, si definisce **estremo superiore** di $A$ il minimo dell'insieme dei maggioranti di $A$:
$$
\sup A := \min \{M \in \mathbb{R} \mid \forall x \in A : x \le M\}.
$$
  **Proprietà caratteristiche dell'estremo superiore (Proposizione 2.7, Lez. 5 e Sez. 2, Lez. 8):** Sia $\lambda \in \mathbb{R}$. Allora $\lambda = \sup A$ se e solo se:
$$
\begin{cases}
1)\ \forall x \in A : x \le \lambda & (\lambda \text{ è un maggiorante di } A) \\
2)\ \forall \varepsilon > 0\ \exists x \in A \text{ t.c. } x > \lambda - \varepsilon & (\text{oppure: } \forall b \in \mathbb{R},\, b < \lambda \Rightarrow \exists x \in A \text{ t.c. } x > b).
\end{cases}
$$
- **Estremo inferiore (Definizione 2.4, Lez. 5):** Se $A$ è limitato inferiormente in $\mathbb{R}$, si definisce **estremo inferiore** di $A$ il massimo dell'insieme dei minoranti di $A$:
$$
\inf A := \max \{m \in \mathbb{R} \mid \forall x \in A : m \le x\}.
$$
  **Proprietà caratteristiche dell'estremo inferiore (Proposizione 2.8, Lez. 5 e Sez. 2, Lez. 8):** Sia $\lambda \in \mathbb{R}$. Allora $\lambda = \inf A$ se e solo se:
$$
\begin{cases}
1)\ \forall x \in A : \lambda \le x & (\lambda \text{ è un minorante di } A) \\
2)\ \forall \varepsilon > 0\ \exists x \in A \text{ t.c. } x < \lambda + \varepsilon & (\text{oppure: } \forall b \in \mathbb{R},\, b > \lambda \Rightarrow \exists x \in A \text{ t.c. } x < b).
\end{cases}
$$

### Proprietà e osservazioni essenziali
- **Relazione tra $\sup/\inf$ e $\max/\min$:** Se $\max A$ esiste, allora $\sup A = \max A$; viceversa $\max A$ esiste se e solo se $\sup A \in A$. Analogamente $\min A$ esiste se e solo se $\inf A \in A$.
- **Un insieme limitato non ha necessariamente massimo o minimo:** es. $A = ]0, 1[$ ha $\inf A = 0 \notin A$ e $\sup A = 1 \notin A$, quindi non ha né minimo né massimo.
- **Un insieme senza massimo:** se $\forall a \in A\ \exists x \in A \text{ t.c. } x > a$, nessun elemento di $A$ è maggiorante di $A$, dunque $\max A$ non esiste e (se $A$ è limitato superiormente) $\sup A \notin A$.
- **Confronto con maggioranti/minoranti:** se $M$ è un maggiorante di $A$, allora $\sup A \le M$; se $\exists a \in A$ con $a > c$, allora $\sup A \ge a > c$. Dualmente, se $m$ è un minorante di $A$, allora $\inf A \ge m$; se $\exists a \in A$ con $a < c$, allora $\inf A \le a < c$.

> [!tip] Focus Appelli
> È uno degli argomenti **più richiesti** nella Domanda 1.4 (Appelli 07.02.2023 A/B, 01.09.2023, 22.01.2024 A/B) e nell'Esercizio 2.3.
> - **Standard da 30 e lode (`Risposte Appelli`):** Quando viene chiesta la definizione di $\sup A$ o $\inf A$, scrivere **sia** la definizione come minimo dei maggioranti (risp. massimo dei minoranti) **sia** il sistema con le due proprietà caratteristiche, esplicitando la seconda proprietà sia nella forma con $\varepsilon > 0$ sia nella forma equivalente con $b < \lambda$ (risp. $b > \lambda$).
> - **Trabocchetti ricorrenti negli appelli:**
>   1. *Se $\exists a \in A$ t.c. $a > 5$, cosa si può dire su $\sup A$?* (Appello 22.01.2024 A): per la 1ª proprietà caratteristica $\sup A \ge a > 5$, quindi $\sup A > 5$ (stretto!). Analogamente, se $\exists a \in A$ t.c. $a < 1$, allora $\inf A \le a < 1$, quindi $\inf A < 1$ (Appello 22.01.2024 B).
>   2. *Se $\forall a \in A\ \exists x \in A$ t.c. $x > a$, cosa si può dire su $\sup A$?* (Appello 22.01.2024 A extra): nessun elemento di $A$ è maggiorante di $A$, quindi $\sup A \notin A$ (ovvero $A$ non ha massimo).
>   3. *Se $\forall n \in \mathbb{N} : a_n \ge 2$, cosa si deduce?* (Appello 01.09.2023): $2$ è un minorante, quindi $\inf_n a_n \ge 2$; **non** si può concludere $\min_n a_n = 2$ (controesempio: $a_n = 2 + 1/n$ per $n \ge 1$, dove $\inf = 2$ ma il minimo non esiste).

---

## 4. Forme equivalenti dell'assioma di completezza di $\mathbb{R}$ e proprietà di Archimede

**Riferimento:** Lezione 5, Teorema 3.2 (`FdM Lessons 2025.pdf`, pp. 39–40) e Lezione 8, Sezioni 2–3 (`FdM Lessons 2025.pdf`, pp. 69–74). ^def-4

### Definizione / Enunciato formale

**Forme equivalenti della completezza (Teorema 3.2, Lez. 5 e Assioma di completezza, Lez. 8).** In un insieme ordinato $(X, \le)$ — e in particolare in $(\mathbb{R}, \le)$ — le seguenti tre formulazioni dell'**assioma di completezza** (o *di continuità*) sono logicamente equivalenti:
1. *(Esistenza del $\sup$):* Ogni sottoinsieme $A \subset \mathbb{R}$ non vuoto e limitato superiormente in $\mathbb{R}$ ammette estremo superiore in $\mathbb{R}$.
2. *(Esistenza dell'$\inf$):* Ogni sottoinsieme $A \subset \mathbb{R}$ non vuoto e limitato inferiormente in $\mathbb{R}$ ammette estremo inferiore in $\mathbb{R}$.
3. *(Assioma di separazione):* Ogni coppia $(A, B)$ di sottoinsiemi non vuoti e separati di $\mathbb{R}$ ($A \le B$, cioè $\forall a \in A,\, \forall b \in B : a \le b$) ammette almeno un elemento separatore $\lambda \in \mathbb{R}$, tale che $A \le \lambda \le B$.

**Proprietà di Archimede (Teorema 3.1 e Osservazione 3.2, Lez. 8).**
- **Enunciato:** L'insieme $\mathbb{N}$ non è limitato superiormente in $\mathbb{R}$, cioè:
$$
\forall x \in \mathbb{R}\ \exists n \in \mathbb{N} \text{ t.c. } n > x.
$$
- **Formulazione equivalente:**
$$
\forall a \in \mathbb{R},\ \forall u \in \mathbb{R}_+^*\ \exists n \in \mathbb{N} \text{ t.c. } nu > a.
$$

### Proprietà e osservazioni essenziali
- **$\mathbb{Q}$ non è completo (Teorema 1.11, Lez. 8):** $(\mathbb{Q}, +, \cdot, \le)$ è un campo totalmente ordinato e **archimedeo**, ma **non** verifica l'assioma di completezza. Controesempio classico: $A = \{x \in \mathbb{Q} \mid x \le 0 \lor x^2 < 2\}$ è non vuoto e limitato superiormente in $\mathbb{Q}$, ma non ammette estremo superiore in $\mathbb{Q}$ (poiché $\sqrt{2} \notin \mathbb{Q}$).
- **Conseguenze dirette della completezza e della proprietà di Archimede (Sez. 3, Lez. 8):**
  - $\mathbb{Z}$ è illimitato sia superiormente sia inferiormente in $\mathbb{R}$ (Proposizione 3.5).
  - $\inf\{1/n \mid n \in \mathbb{N}^*\} = 0$ e $\inf\{c/2^n \mid n \in \mathbb{N}\} = 0$ per ogni $c > 0$.
  - **Densità di $\mathbb{Q}$ in $\mathbb{R}$ (Teorema 3.6):** $\forall a, b \in \mathbb{R}$ con $a < b$, esiste $x \in \mathbb{Q}$ tale che $a < x < b$.
  - **Densità di $\mathbb{R} \setminus \mathbb{Q}$ in $\mathbb{R}$ (Osservazione 3.7):** $\forall a, b \in \mathbb{R}$ con $a < b$, esiste $x \in \mathbb{R} \setminus \mathbb{Q}$ tale che $a < x < b$.
- **Quarta forma (Tagli di Dedekind, Teorema 4.4, Lez. 5):** in un insieme totalmente ordinato e denso, la completezza equivale all'unicità dell'elemento separatore per ogni taglio di Dedekind $(A, B)$ (partizione di $\mathbb{R}$ in due insiemi non vuoti e separati).

---

## 5. Insiemi separati e elementi separatori in $\mathbb{R}$. Insiemi contigui e caratterizzazione della contiguità in $\mathbb{R}$

**Riferimento:** Lezione 5, Sezione 3, Proposizione 3.5 e Definizione 3.7 (`FdM Lessons 2025.pdf`, pp. 39–41) e Lezione 8, Sezione 2, Proposizione 2.2 (`FdM Lessons 2025.pdf`, pp. 69–70). ^def-5

### Definizione / Enunciato formale

Siano $A, B \subset \mathbb{R}$ due sottoinsiemi **non vuoti**.

- **Insiemi separati:** $A$ e $B$ si dicono **separati** (e si scrive $A \le B$) se:
$$
\forall a \in A,\ \forall b \in B : a \le b.
$$
- **Elemento separatore:** Un numero $\lambda \in \mathbb{R}$ si dice **elemento separatore** tra $A$ e $B$ se $A \le \lambda \le B$, cioè:
$$
\forall a \in A,\ \forall b \in B : a \le \lambda \le b.
$$
- **Caratterizzazione degli elementi separatori (Proposizione 3.5, Lez. 5):** Siano $A, B \subset \mathbb{R}$ non vuoti e separati con $A \le B$. Allora:
  1. esistono $\sup A \in \mathbb{R}$ e $\inf B \in \mathbb{R}$ e risulta $\sup A \le \inf B$;
  2. $\forall \lambda \in \mathbb{R} : A \le \lambda \le B \iff \sup A \le \lambda \le \inf B$.
  (Dunque l'insieme degli elementi separatori è l'intervallo chiuso $[\sup A, \inf B]$.)
- **Insiemi contigui (Definizione 3.7, Lez. 5):** Due sottoinsiemi non vuoti e separati $A, B \subset \mathbb{R}$ (con $A \le B$) si dicono **contigui** se $\sup A = \inf B$, ovvero se esiste un **unico** elemento separatore tra $A$ e $B$.
- **Caratterizzazione della contiguità in $\mathbb{R}$ (Proposizione 2.2, Lez. 8):** Siano $A, B \subset \mathbb{R}$ due insiemi non vuoti con $A \le B$. Sono equivalenti:
  1. $A$ e $B$ sono contigui (cioè $\sup A = \inf B$);
  2. $\forall \varepsilon > 0\ \exists a \in A,\ \exists b \in B \text{ tali che } b - a < \varepsilon$.

### Proprietà e osservazioni essenziali
- **Separati $\not\Rightarrow$ disgiunti (Osservazione 3.1, Lez. 5):** due insiemi separati possono avere un elemento in comune (al più uno, che sarà necessariamente $\max A = \min B$). Esempio: $[0, 1]$ e $[1, 3]$ sono separati con intersezione $\{1\}$ (e sono anche contigui, con unico elemento separatore $1$).
- **Applicazioni chiave nel corso:** la caratterizzazione della contiguità è il fondamento di due costruzioni centrali:
  1. la definizione dell'esponenziale $a^x$ per esponente reale $x \in \mathbb{R}$ (Lez. 12);
  2. la definizione di integrale di Riemann tramite contiguità delle somme inferiori e superiori (Lez. 40, Criterio di integrabilità).

> [!tip] Focus Appelli
> La Proposizione 2.2 della Lez. 8 (caratterizzazione degli insiemi contigui) è il **Teorema 2 della Lista 2** (con dimostrazione). Ricordare sempre nell'enunciato le ipotesi: $A, B \subset \mathbb{R}$ **non vuoti** e **separati** ($A \le B$).

---

## 6. Fattoriale e coefficienti binomiali. Teorema del binomio

**Riferimento:** Lezione 9, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 80–83).

### Definizione / Enunciato formale

**Fattoriale (Lez. 9, Eq. 9.1).** Si definisce per ricorrenza su $n \in \mathbb{N}$ il **fattoriale** $n!$ ponendo:
$$
0! = 1, \qquad (n+1)! = n!\,(n+1).
$$
Esplicitamente, per $n \ge 1$, $n! = n \cdot (n-1) \cdot (n-2) \cdots 2 \cdot 1$.

**Coefficiente binomiale (Definizione 2.2, Lez. 9).** Siano $n, k \in \mathbb{N}$ con $k \le n$. Si definisce il **coefficiente binomiale** di ordine $n$ e indice $k$ come:
$$
\binom{n}{k} := \frac{n!}{k!\,(n-k)!}.
$$

**Proprietà dei coefficienti binomiali (Proposizione 2.5, Lez. 9).** Siano $n, k \in \mathbb{N}$ con $k \le n$:
1. $\displaystyle \binom{n}{0} = \binom{n}{n} = 1$, $\displaystyle \binom{n}{1} = n$;
2. **Simmetria:** $\displaystyle \binom{n}{k} = \binom{n}{n-k}$;
3. **Formula ricorsiva (di Stifel / triangolo di Tartaglia-Pascal):** se $1 \le k \le n$, allora:
$$
\binom{n+1}{k} = \binom{n}{k-1} + \binom{n}{k}.
$$

**Teorema del binomio (Teorema 2.7, Lez. 9).** Siano $a, b \in \mathbb{R}$ e $n \in \mathbb{N}$. Allora:
$$
(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k = \binom{n}{0} a^n + \binom{n}{1} a^{n-1} b + \dots + \binom{n}{n-1} a b^{n-1} + \binom{n}{n} b^n,
$$
con la convenzione $a^0 = b^0 = 1$ anche se $a = 0$ o $b = 0$.

### Proprietà e osservazioni essenziali
- **Forma espansa del coefficiente binomiale (Osservazione 2.3):** $\displaystyle \binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!}$ ($k$ fattori decrescenti al numeratore).
- **Somma dei coefficienti binomiali (Osservazione 2.8):** ponendo $a = b = 1$ nel teorema del binomio si ha $\displaystyle \sum_{k=0}^{n} \binom{n}{k} = 2^n$.
- **Disuguaglianze utili (Esercizio 2.9):** $\forall n \in \mathbb{N}$, $(n+1)! \ge 2^n$ e $n^n \ge n!$.
- **Significato combinatorio:** $n!$ è il numero di permutazioni (funzioni bigettive) di un insieme finito di cardinalità $n$; $\binom{n}{k}$ è il numero di sottoinsiemi di cardinalità $k$ di un insieme di $n$ elementi.

---

## 7. Funzioni reali limitate. Massimo e minimo (assoluti) di funzioni. Estremo superiore e inferiore di funzioni con le due proprietà caratteristiche

**Riferimento:** Lezione 10, Sezione 3 (`FdM Lessons 2025.pdf`, pp. 87–92).

### Definizione / Enunciato formale

Sia $f : A \to \mathbb{R}$ una funzione reale definita in un insieme non vuoto $A$ (con immagine $f(A) = \{f(x) \mid x \in A\} \subset \mathbb{R}$).

**Funzioni reali limitate (Definizione 3.1, Lez. 10).**
- $f$ si dice **limitata superiormente** se $f(A)$ è limitato superiormente in $\mathbb{R}$, cioè se $\exists M \in \mathbb{R}$ tale che:
$$
\forall x \in A : f(x) \le M.
$$
  Ogni tale numero $M$ si dice **maggiorante** di $f$.
- $f$ si dice **limitata inferiormente** se $f(A)$ è limitato inferiormente in $\mathbb{R}$, cioè se $\exists m \in \mathbb{R}$ tale che:
$$
\forall x \in A : m \le f(x).
$$
  Ogni tale numero $m$ si dice **minorante** di $f$.
- $f$ si dice **limitata** se è limitata superiormente e inferiormente, cioè $\exists m, M \in \mathbb{R}$ tali che $\forall x \in A : m \le f(x) \le M$, o equivalentemente:
$$
\exists C \in \mathbb{R}_+ \text{ tale che } \forall x \in A : |f(x)| \le C.
$$
- $f$ è **illimitata superiormente** (risp. **inferiormente**) se $\forall M \in \mathbb{R}\ \exists x \in A : f(x) > M$ (risp. $\forall m \in \mathbb{R}\ \exists x \in A : f(x) < m$).

**Estremo superiore e inferiore di funzioni (Definizione 3.3, Lez. 10).** Se $f$ è limitata superiormente (risp. inferiormente), si definisce **estremo superiore** (risp. **estremo inferiore**) di $f$ su $A$ il numero:
$$
\sup_A f = \sup_{x \in A} f(x) := \sup f(A) \qquad \Big(\text{risp. } \inf_A f = \inf_{x \in A} f(x) := \inf f(A)\Big).
$$
**Proprietà caratteristiche:** Per $\lambda \in \mathbb{R}$:
$$
\sup_A f = \lambda \iff
\begin{cases}
1)\ \forall x \in A : f(x) \le \lambda \\
2)\ \forall \varepsilon > 0\ \exists x \in A \text{ t.c. } f(x) > \lambda - \varepsilon
\end{cases}
\qquad
\inf_A f = \lambda \iff
\begin{cases}
1)\ \forall x \in A : \lambda \le f(x) \\
2)\ \forall \varepsilon > 0\ \exists x \in A \text{ t.c. } f(x) < \lambda + \varepsilon.
\end{cases}
$$
Se $f$ è illimitata superiormente (risp. inferiormente), in $\overline{\mathbb{R}}$ si pone $\sup_A f = +\infty$ (risp. $\inf_A f = -\infty$).

**Massimo e minimo assoluti e punti di massimo/minimo (Definizione 3.8, Lez. 10).**
- Un numero $M \in \mathbb{R}$ è il **massimo assoluto** (o *globale*) di $f$ su $A$, indicato con $\max_A f = \max_{x \in A} f(x) := \max f(A)$, se:
$$
\begin{cases}
\forall x \in A : f(x) \le M \\
\exists \bar{x} \in A \text{ t.c. } f(\bar{x}) = M.
\end{cases}
$$
  Ogni punto $\bar{x} \in A$ tale che $f(\bar{x}) = M$ (ovvero $\forall x \in A : f(x) \le f(\bar{x})$) si chiama **punto di massimo assoluto (o globale)** di $f$; l'insieme di tali punti si indica con $\operatorname{argmax}_A f$.
- Un numero $m \in \mathbb{R}$ è il **minimo assoluto** (o *globale*) di $f$ su $A$, indicato con $\min_A f = \min_{x \in A} f(x) := \min f(A)$, se:
$$
\begin{cases}
\forall x \in A : m \le f(x) \\
\exists \bar{x} \in A \text{ t.c. } f(\bar{x}) = m.
\end{cases}
$$
  Ogni punto $\bar{x} \in A$ tale che $f(\bar{x}) = m$ (ovvero $\forall x \in A : f(\bar{x}) \le f(x)$) si chiama **punto di minimo assoluto (o globale)** di $f$; l'insieme di tali punti si indica con $\operatorname{argmin}_A f$.

### Proprietà e osservazioni essenziali
- **Distinzione fondamentale tra valore e punto:** il massimo/minimo $\max_A f$ / $\min_A f$ è un valore del codominio ed è **unico** (se esiste); i **punti** di massimo/minimo $\bar{x} \in A$ stanno nel dominio e possono essere multipli o addirittura infiniti (es. $\operatorname{sen} x$ ha $\max = 1$ assunto in $\frac{\pi}{2} + 2k\pi$, $k \in \mathbb{Z}$).
- **Caso delle successioni (Osservazione 3.10):** essendo una successione una funzione $a : \mathbb{N} \to \mathbb{R}$, tutte le definizioni si applicano identicamente sostituendo $x \in A$ con $n \in \mathbb{N}$ e $f(x)$ con $a_n$.
- **Condizione di esistenza del minimo/massimo:** se $\exists \bar{x} \in A$ tale che $f(\bar{x}) = \inf_A f$, allora $\inf_A f$ è il minimo assoluto di $f$ e $\bar{x}$ è un punto di minimo assoluto di $f$.

> [!tip] Focus Appelli
> Richiestissimo nelle domande 1.1a e 1.4 (Appelli 12.06.2023, 03.11.2023, 04.11.2024, 03.06.2025, 29.10.2025, 19.02.2026).
> - **Dettaglio decisivo da 30 e lode (`Risposte Appelli`, 03.11.2023 p. 6):** Distinguere sempre chiaramente tra **massimo** $M$ (un numero reale che soddisfa le due condizioni $\forall x \in A : f(x) \le M$ e $\exists \bar{x} \in A : f(\bar{x}) = M$) e **punto di massimo** $\bar{x} \in A$ (ogni punto del dominio in cui tale valore è assunto).
> - **Domande tipiche collegate:**
>   - *Se $f : A \to \mathbb{R}$ è limitata inferiormente ed esiste $x \in A$ con $f(x) < 0$, cosa si può dire su $\inf_A f$?* (Appelli 04.11.2024 e 29.10.2025): per la 1ª proprietà caratteristica, $\inf_A f \le f(x) < 0$, quindi $\inf_A f < 0$.
>   - *Se $(a_n)_{n \in \mathbb{N}}$ è limitata e monotona, qual è $\sup_{n \in \mathbb{N}} a_n$?* (Appello 03.06.2025): se $(a_n)$ è **crescente**, $\sup_n a_n = \lim_{n \to +\infty} a_n$ (per il teorema sui limiti di successioni monotone); se $(a_n)$ è **decrescente**, $\sup_n a_n = \max_n a_n = a_0$.

---

## 8. Funzioni monotone e strettamente monotone (crescenti e decrescenti). Composizione di funzioni monotone e inverse di funzioni monotone

**Riferimento:** Lezione 11, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 93–96).

### Definizione / Enunciato formale

**Funzioni monotone (Definizione 1.1, Lez. 11).** Sia $f : A \subset \mathbb{R} \to \mathbb{R}$ una funzione reale di variabile reale.
- $f$ si dice **crescente** se:
$$
\forall x_1, x_2 \in A : x_1 < x_2 \Rightarrow f(x_1) \le f(x_2).
$$
- $f$ si dice **decrescente** se:
$$
\forall x_1, x_2 \in A : x_1 < x_2 \Rightarrow f(x_1) \ge f(x_2).
$$
- $f$ si dice **strettamente crescente** se:
$$
\forall x_1, x_2 \in A : x_1 < x_2 \Rightarrow f(x_1) < f(x_2).
$$
- $f$ si dice **strettamente decrescente** se:
$$
\forall x_1, x_2 \in A : x_1 < x_2 \Rightarrow f(x_1) > f(x_2).
$$

Una funzione si dice **monotona** se è crescente o decrescente; si dice **strettamente monotona** se è strettamente crescente o strettamente decrescente. Si dice che $f$ è monotona (risp. crescente, decrescente, strettamente crescente, strettamente decrescente, strettamente monotona) in un sottoinsieme $B \subset A$ se lo è la restrizione $f|_B$.

**Composizione di funzioni monotone (Proposizione 1.6, Lez. 11).** Siano $f : A \subset \mathbb{R} \to \mathbb{R}$ e $g : B \subset \mathbb{R} \to \mathbb{R}$ tali che $f(A) \subset B$. Se $f$ e $g$ sono monotone, allora $g \circ f$ è monotona; in particolare:
1. se $f$ e $g$ sono **entrambe crescenti** o **entrambe decrescenti**, allora $g \circ f$ è **crescente**;
2. se una tra $f$ e $g$ è **crescente** e l'altra è **decrescente**, allora $g \circ f$ è **decrescente**.

Se inoltre $f$ e $g$ sono **strettamente monotone**, allora $g \circ f$ è **strettamente monotona** (con la medesima regola dei segni).

**Inverse di funzioni monotone (Proposizione 1.7, Lez. 11).** Ogni funzione $f : A \subset \mathbb{R} \to \mathbb{R}$ **strettamente monotona** è **iniettiva** (quindi invertibile su $f(A)$) e la sua inversa $f^{-1} : f(A) \to \mathbb{R}$ conserva il tipo di monotonia:
- $f$ strettamente crescente $\Rightarrow f^{-1}$ strettamente crescente;
- $f$ strettamente decrescente $\Rightarrow f^{-1}$ strettamente decrescente.

### Proprietà e osservazioni essenziali
- **Estremi su un intervallo chiuso e limitato $[a, b]$:**
  - se $f : [a, b] \to \mathbb{R}$ è (strettamente) crescente, allora $\forall x \in [a, b] : f(a) \le f(x) \le f(b)$, quindi $f$ è **sempre limitata** con $\min_{[a,b]} f = f(a)$ (punto di minimo $a$) e $\max_{[a,b]} f = f(b)$ (punto di massimo $b$);
  - se $f : [a, b] \to \mathbb{R}$ è (strettamente) decrescente, allora $\forall x \in [a, b] : f(b) \le f(x) \le f(a)$, quindi $a$ è punto di massimo assoluto e $b$ è punto di minimo assoluto.
- **Monotonia su unione di intervalli:** una funzione crescente su $I_1$ e crescente su $I_2$ (disgiunti) **non** è necessariamente crescente su $I_1 \cup I_2$! Ad esempio, se $f$ è crescente su $[2, 3]$ e su $[4, 5]$, è crescente su $[2, 3] \cup [4, 5]$ se e solo se $f(3) \le f(4)$ (controesempio classico di funzione crescente sui singoli intervalli ma non sull'unione: $f(x) = -1/x$ su $\mathbb{R}^*$, crescente su $]-\infty, 0[$ e su $]0, +\infty[$, ma non su $\mathbb{R}^*$).
- **Invertibilità:** la sola monotonia (non stretta) **non** garantisce l'iniettività (es. funzioni costanti a tratti).

> [!tip] Focus Appelli
> Argomento **molto frequente** (Appelli 06.04.2023, 05.07.2023, 13.09.2024, 23.01.2025 A/B, 19.02.2026).
> - **Trabocchetto 1 (Appello 19.02.2026, Domanda 1.3a):** *Se $f : [2, 3] \cup [4, 5] \to \mathbb{R}$ è crescente su $[2, 3]$ e su $[4, 5]$, è crescente sull'unione?* **No** (es. $f(x) = x$ su $[2,3]$ e $f(x) = x - 10$ su $[4,5]$). Condizione necessaria e sufficiente: $f(3) \le f(4)$ (poiché per ogni $x_1 \in [2,3]$ e $x_2 \in [4,5]$ si ha $f(x_1) \le f(3) \le f(4) \le f(x_2)$).
> - **Trabocchetto 2 (Appelli 05.07.2023 e 13.09.2024):** *Se $f : [a, b] \to \mathbb{R}$ è strettamente crescente, quanto vale $\lim_{x \to b} f(x)$?* Vale $\sup_{x \in [a, b[} f(x)$ e **non** necessariamente $f(b)$ (perché $f$ non è supposta continua in $b$!). Analogamente, se $f : [0, 1] \to \mathbb{R}$ è strettamente decrescente, $\lim_{x \to 0} f(x) = \sup_{x \in ]0, 1]} f(x)$ e **non** necessariamente $f(0)$.
> - **Trabocchetto 3 (Appello 06.04.2023):** *Esempio di $f : \mathbb{R} \to \mathbb{R}$ derivabile e strettamente decrescente per cui non vale $f'(x) < 0$ per ogni $x \in \mathbb{R}$:* $f(x) = -x^3$ (ha $f'(0) = 0$).

---

## 9. Funzioni pari, dispari e periodiche

**Riferimento:** Lezione 11, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 96–98).

### Definizione / Enunciato formale

Sia $f : \mathbb{R} \to \mathbb{R}$ (più in generale, per pari e dispari, $f : A \to \mathbb{R}$ con $A \subset \mathbb{R}$ dominio **simmetrico rispetto all'origine**, ossia $x \in A \Rightarrow -x \in A$; per periodiche, $x \in A \Rightarrow x \pm p \in A$).

- **Funzione pari (Definizione 2.2, Lez. 11):** $f$ si dice **pari** se coincide con la sua simmetrica rispetto all'asse $y$, cioè:
$$
\forall x \in A : f(-x) = f(x).
$$
- **Funzione dispari (Definizione 2.2, Lez. 11):** $f$ si dice **dispari** se coincide con la sua simmetrica rispetto all'origine, cioè:
$$
\forall x \in A : f(-x) = -f(x).
$$
- **Funzione periodica (Definizione 2.3, Lez. 11):** $f$ si dice **periodica di periodo $p > 0$** se coincide con la sua traslata di ampiezza $(-p, 0)$, cioè:
$$
\forall x \in A : f(x + p) = f(x) \qquad \big(\iff \forall x \in A : f(x - p) = f(x)\big).
$$

### Proprietà e osservazioni essenziali
- **Valore in $0$ per una funzione dispari:** se $f$ è dispari e $0 \in A$, allora $f(0) = -f(0) \implies f(0) = 0$.
- **Simmetria del grafico:** il grafico di una funzione pari è simmetrico rispetto all'asse delle ordinate ($y$); il grafico di una funzione dispari è simmetrico rispetto all'origine $(0,0)$.
- **Multipli del periodo:** se $f$ è periodica di periodo $p > 0$, allora è periodica anche di periodo $kp$ per ogni $k \in \mathbb{N}^*$.
- **Legame con il calcolo integrale (Lez. 45, Sez. 2):** su un intervallo simmetrico $[-a, a]$ (con $f$ integrabile):
  - se $f$ è pari: $\displaystyle \int_{-a}^{a} f(x)\,dx = 2 \int_{0}^{a} f(x)\,dx$;
  - se $f$ è dispari: $\displaystyle \int_{-a}^{a} f(x)\,dx = 0$.

> [!tip] Focus Appelli
> Compare nell'Appello 05.07.2023 (`Domanda 1.3`): per $f : [-1, 1] \to \mathbb{R}$ continua, dispari e non identicamente nulla, $\int_{-1}^{1} f(x)\,dx = 0$, mentre $\int_{-1}^{1} |f(x)|\,dx > 0$ (poiché $|f|$ è continua, pari, $\ge 0$ e strettamente positiva in almeno un punto $x_0$, dunque per permanenza del segno è strettamente positiva su un intero sottointervallo). Negli studi di funzione (es. $f(x) = |x|e^{-x^2}$, Appello 01.09.2023), riconoscere la parità permette di studiare la funzione solo su $[0, +\infty[$ e dedurre derivate/asintoti per simmetria.

---

## 10. Principali proprietà delle funzioni elementari

**Riferimento:** Lezione 11, Sezione 3 (`FdM Lessons 2025.pdf`, pp. 98–102) e Lezione 12, Sezioni 1–4 (`FdM Lessons 2025.pdf`, pp. 103–115).

### Definizione / Enunciato formale

#### 1. Funzione potenza con esponente intero positivo ($p_n(x) = x^n$, $n \in \mathbb{N}^*$)
- **Dominio:** $\mathbb{R}$ (per $n = 0$ si prolunga per continuità ponendo $p_0(0) = 0^0 = 1$).
- **Simmetria:** pari se $n$ è pari; dispari se $n$ è dispari.
- **Monotonia:** strettamente crescente su $\mathbb{R}_+$; se $n$ è pari è strettamente decrescente su $\mathbb{R}_-$; se $n$ è dispari è strettamente crescente su tutto $\mathbb{R}$.
- **Immagine:** $p_n(\mathbb{R}_+) = \mathbb{R}_+$; $p_n(\mathbb{R}) = \mathbb{R}_+$ se $n$ è pari, $p_n(\mathbb{R}) = \mathbb{R}$ se $n$ è dispari.

#### 2. Funzione radice $n$-esima ($\sqrt[n]{\cdot}$, $n \in \mathbb{N}^*$)
- **Definizione:** è l'inversa di $(p_n)|_{\mathbb{R}_+}$ se $n$ è pari, e l'inversa di $p_n : \mathbb{R} \to \mathbb{R}$ se $n$ è dispari:
$$
\begin{aligned}
n \text{ pari:} &\quad \sqrt[n]{\cdot} : \mathbb{R}_+ \to \mathbb{R}_+, && \forall x, y \in \mathbb{R}_+ : x^n = y \iff x = \sqrt[n]{y}; \\
n \text{ dispari:} &\quad \sqrt[n]{\cdot} : \mathbb{R} \to \mathbb{R}, && \forall x, y \in \mathbb{R} : x^n = y \iff x = \sqrt[n]{y}.
\end{aligned}
$$
- **Proprietà:** strettamente crescente sul proprio dominio; se $n$ è dispari è dispari; per $a, b > 0$ e $n, m \in \mathbb{N}^*$:
$$
\sqrt[n]{ab} = \sqrt[n]{a}\sqrt[n]{b}, \qquad (\sqrt[n]{a})^m = \sqrt[n]{a^m}, \qquad \sqrt[m]{\sqrt[n]{a}} = \sqrt[mn]{a}.
$$

#### 3. Funzione potenza con esponente intero negativo ($f(x) = x^{-n} = \frac{1}{x^n}$, $n \in \mathbb{N}^*$)
- **Dominio:** $\mathbb{R}^* = \mathbb{R} \setminus \{0\}$.
- **Simmetria:** pari se $n$ è pari; dispari se $n$ è dispari.
- **Monotonia:** strettamente decrescente su $]0, +\infty[$; su $]-\infty, 0[$ è strettamente crescente se $n$ è pari, strettamente decrescente se $n$ è dispari.
- **Immagine:** $\mathbb{R}_+^*$ se $n$ è pari; $\mathbb{R}^*$ se $n$ è dispari.

#### 4. Funzione potenza con esponente razionale e irrazionale ($p_\alpha(x) = x^\alpha$, $\alpha \in \mathbb{R} \setminus \mathbb{Z}$)
- **Costruzione per $\alpha = q = m/n \in \mathbb{Q}$ ($m \in \mathbb{Z}, n \in \mathbb{N}^*$):** per $x > 0$ si definisce $x^{m/n} := \sqrt[n]{x^m}$ (indipendente dalla rappresentazione di $q$).
- **Estensione a $\alpha \in \mathbb{R} \setminus \mathbb{Z}$ (Definizione 2.1 e Proposizione 2.2, Lez. 12):** tramite $x^\alpha = \exp(\alpha \log x)$ per $x > 0$:
  - se $\alpha > 0$: $p_\alpha : \mathbb{R}_+ \to \mathbb{R}$ (con $0^\alpha = 0$), strettamente crescente, immagine $p_\alpha(\mathbb{R}_+) = \mathbb{R}_+$;
  - se $\alpha < 0$: $p_\alpha : \mathbb{R}_+^* \to \mathbb{R}$, strettamente decrescente, immagine $p_\alpha(\mathbb{R}_+^*) = \mathbb{R}_+^*$.
- **Inversa:** per ogni $\alpha \in \mathbb{R} \setminus \mathbb{Z}$, l'inversa di $p_\alpha$ è $p_{1/\alpha}$.

#### 5. Funzione esponenziale e logaritmo di base qualunque ($a > 0$)
- **Definizione di $a^x$ ($a > 0, x \in \mathbb{R}$, Teorema 1.3 e Definizione 1.4, Lez. 12):** $a^x$ è definito come l'unico elemento separatore degli insiemi contigui $A = \{a^q \mid q \in \mathbb{Q}, q < x\}$ e $B = \{a^q \mid q \in \mathbb{Q}, q > x\}$:
$$
\begin{cases}
\displaystyle a^x = \sup_{q \in \mathbb{Q},\, q < x} a^q = \inf_{q \in \mathbb{Q},\, q > x} a^q & \text{se } a > 1, \\[10pt]
\displaystyle a^x = \inf_{q \in \mathbb{Q},\, q < x} a^q = \sup_{q \in \mathbb{Q},\, q > x} a^q & \text{se } 0 < a < 1,
\end{cases}
$$
  e $1^x = 1$ per $a = 1$.
- **Proprietà fondamentali di $\exp_a : \mathbb{R} \to \mathbb{R}_+^*$ ($a > 0, a \neq 1$, Teorema 1.5, Lez. 12):**
  1. $\exp_a(0) = 1$, $\exp_a(1) = a$, $\forall x_1, x_2 \in \mathbb{R} : a^{x_1 + x_2} = a^{x_1} a^{x_2}$ (omomorfismo da $(\mathbb{R}, +)$ a $(\mathbb{R}_+^*, \cdot)$); inoltre $(ab)^x = a^x b^x$ e $(a^{x_1})^{x_2} = a^{x_1 x_2}$;
  2. strettamente crescente se $a > 1$, strettamente decrescente se $0 < a < 1$;
  3. **bigettiva** da $\mathbb{R}$ su $\mathbb{R}_+^*$ (in particolare $a^x > 0\ \forall x \in \mathbb{R}$);
  4. è l'unica funzione strettamente monotona da $\mathbb{R}$ in $\mathbb{R}_+^*$ che soddisfa la proprietà (1).
- **Funzione logaritmo di base $a > 0, a \neq 1$ (Definizione 1.9, Lez. 12):** è la funzione inversa di $\exp_a$:
$$
\log_a := \exp_a^{-1} : \mathbb{R}_+^* \to \mathbb{R}.
$$
  Per $a = e$ (numero di Nepero) si scrive $\exp$ e $\log$. Valgono:
  - $\forall x \in \mathbb{R} : \log_a(a^x) = x$; $\quad \forall y \in \mathbb{R}_+^* : a^{\log_a y} = y$;
  - $\log_a(1) = 0$, $\log_a(a) = 1$;
  - strettamente crescente se $a > 1$, strettamente decrescente se $0 < a < 1$; bigettiva da $\mathbb{R}_+^*$ su $\mathbb{R}$;
  - $\forall y_1, y_2 \in \mathbb{R}_+^* : \log_a(y_1 y_2) = \log_a y_1 + \log_a y_2$ (isomorfismo da $(\mathbb{R}_+^*, \cdot)$ a $(\mathbb{R}, +)$);
  - $\forall y \in \mathbb{R}_+^*,\, \forall \lambda \in \mathbb{R} : \log_a(y^\lambda) = \lambda \log_a y$;
  - **cambio di base:** $\forall a, b \in \mathbb{R}_+^* \setminus \{1\},\, \forall y \in \mathbb{R}_+^* : \log_b y = \dfrac{\log_a y}{\log_a b}$.

#### 6. Funzioni iperboliche e loro inverse (Sezione 3, Lez. 12)
- **Definizioni:** tutte definite su $\mathbb{R}$:
$$
\cosh x = \frac{e^x + e^{-x}}{2}, \qquad \operatorname{senh} x = \frac{e^x - e^{-x}}{2}, \qquad \operatorname{tgh} x = \frac{\operatorname{senh} x}{\cosh x} = \frac{e^x - e^{-x}}{e^x + e^{-x}}.
$$
- **Proprietà principali (Proposizione 3.2, Lez. 12):**
  - **Identità fondamentale:** $\cosh^2 x - \operatorname{senh}^2 x = 1$.
  - **Simmetrie:** $\cosh$ è pari; $\operatorname{senh}$ e $\operatorname{tgh}$ sono dispari.
  - **Valori e segno:** $\cosh x \ge 1$ ($\cosh 0 = 1$); $\operatorname{senh} x \ge 0 \iff x \ge 0$; $\operatorname{tgh} x \ge 0 \iff x \ge 0$.
  - **Monotonia:** $\cosh$ è strettamente crescente su $\mathbb{R}_+$ e strettamente decrescente su $\mathbb{R}_-$; $\operatorname{senh}$ e $\operatorname{tgh}$ sono strettamente crescenti su tutto $\mathbb{R}$.
  - **Immagini:** $\cosh(\mathbb{R}) = \cosh(\mathbb{R}_+) = [1, +\infty[$, $\operatorname{senh}(\mathbb{R}) = \mathbb{R}$, $\operatorname{tgh}(\mathbb{R}) = ]-1, 1[$.
- **Funzioni inverse iperboliche (Definizione 3.4, Lez. 12):**
$$
\begin{aligned}
\operatorname{settcosh} &= (\cosh|_{\mathbb{R}_+})^{-1} : [1, +\infty[ \to \mathbb{R}_+, && \operatorname{settcosh} x = \log\!\left(x + \sqrt{x^2 - 1}\right), \\
\operatorname{settsenh} &= \operatorname{senh}^{-1} : \mathbb{R} \to \mathbb{R}, && \operatorname{settsenh} x = \log\!\left(x + \sqrt{x^2 + 1}\right), \\
\operatorname{setttgh} &= \operatorname{tgh}^{-1} : ]-1, 1[ \to \mathbb{R}, && \operatorname{setttgh} x = \frac{1}{2}\log\frac{1+x}{1-x}.
\end{aligned}
$$

#### 7. Funzioni trigonometriche e loro inverse (Sezione 4, Lez. 12)
- **Definizioni e proprietà:**
  - $\operatorname{sen} : \mathbb{R} \to \mathbb{R}$: dispari, periodica di periodo $2\pi$, immagine $[-1, 1]$;
  - $\cos : \mathbb{R} \to \mathbb{R}$: pari, periodica di periodo $2\pi$, immagine $[-1, 1]$;
  - $\tan : \mathbb{R} \setminus \{\frac{\pi}{2} + k\pi \mid k \in \mathbb{Z}\} \to \mathbb{R}$, $\tan x = \frac{\operatorname{sen} x}{\cos x}$: dispari, periodica di periodo $\pi$, immagine $\mathbb{R}$.
- **Funzioni inverse trigonometriche:** si ottengono restringendo le funzioni a intervalli di stretta monotonia dove risultano bigettive:

| Funzione inversa | Definizione | Dominio | Codominio (immagine) | Monotonia / Simmetria |
|---|---|---|---|---|
| **Arcoseno** ($\operatorname{arcsen}$) | $(\operatorname{sen}\vert_{[-\pi/2, \pi/2]})^{-1}$ | $[-1, 1]$ | $[-\frac{\pi}{2}, \frac{\pi}{2}]$ | Strett. crescente, dispari |
| **Arcocoseno** ($\arccos$) | $(\cos\vert_{[0, \pi]})^{-1}$ | $[-1, 1]$ | $[0, \pi]$ | Strett. decrescente |
| **Arcotangente** ($\operatorname{arctg}$) | $(\tan\vert_{]-\pi/2, \pi/2[})^{-1}$ | $\mathbb{R}$ | $]-\frac{\pi}{2}, \frac{\pi}{2}[$ | Strett. crescente, dispari |

### Proprietà e osservazioni essenziali
- **Attenzione al dominio di $x^\alpha$ per $\alpha \notin \mathbb{Z}$:** nelle convenzioni del corso, $x^\alpha$ con $\alpha \in \mathbb{R} \setminus \mathbb{Z}$ è definita solo per $x \ge 0$ (se $\alpha > 0$) o $x > 0$ (se $\alpha < 0$), mentre la radice $n$-esima $\sqrt[n]{x}$ con $n$ dispari è definita su tutto $\mathbb{R}$.
- **Limitatezza di $\operatorname{arctg}$:** $\sup_{\mathbb{R}} \operatorname{arctg} = \frac{\pi}{2}$ e $\inf_{\mathbb{R}} \operatorname{arctg} = -\frac{\pi}{2}$, ma non esistono massimo né minimo (esempio classico in Lez. 10, Fig. 10.5).

> [!tip] Focus Appelli
> Le proprietà di dominio, segno e monotonia delle funzioni elementari sono il fulcro degli esercizi sul dominio massimale (`Esercizio 2.3` in quasi tutti gli appelli, es. $\sqrt{\log\cos x}$ il 07.02.2023 A il cui dominio è solo $\{2k\pi \mid k \in \mathbb{Z}\}$ perché $\log\cos x \ge 0 \iff \cos x \ge 1 \iff \cos x = 1$!; oppure $\log\big(\frac{3e^x - 1}{2 - e^x}\big)$ il 22.01.2024 A). Fare sempre massima attenzione al verso delle disequazioni con $\log_a$ ed $\exp_a$ quando $0 < a < 1$ rispetto ad $a > 1$.

---

## 11. Punti di aderenza e punti di accumulazione. Chiusura di un insieme e insiemi chiusi

**Riferimento:** Lezione 13, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 120–125) e Lezione 21, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 211–213).

### Definizione / Enunciato formale

**Retta reale ampliata e intorni (Sez. 1 e Definizione 1.2, Lez. 13).** Si pone $\overline{\mathbb{R}} = \mathbb{R} \cup \{-\infty, +\infty\}$ con $\forall x \in \mathbb{R} : -\infty < x < +\infty$. Gli **intorni** di un punto $x_0 \in \overline{\mathbb{R}}$ sono:
- se $x_0 \in \mathbb{R}$: gli intervalli sferici $B_r(x_0) = ]x_0 - r, x_0 + r[$ con $r > 0$;
- se $x_0 = +\infty$: gli intervalli $]\alpha, +\infty]$ con $\alpha \in \mathbb{R}$ (spesso $\alpha > 0$);
- se $x_0 = -\infty$: gli intervalli $[-\infty, \alpha[$ con $\alpha \in \mathbb{R}$ (spesso $\alpha < 0$, ossia $[-\infty, -\alpha[$ con $\alpha > 0$).

**Punti di accumulazione e punti isolati (Definizione 1.4, Lez. 13).** Sia $A \subset \mathbb{R}$ e $x_0 \in \overline{\mathbb{R}}$.
- $x_0$ si dice **punto di accumulazione** per $A$ (o di $A$) se:
$$
\forall U \text{ intorno di } x_0 : U \cap (A \setminus \{x_0\}) \neq \emptyset,
$$
  cioè se ogni intorno di $x_0$ contiene punti di $A$ *distinti* da $x_0$. L'insieme dei punti di accumulazione **finiti** (in $\mathbb{R}$) di $A$ si chiama **derivato** di $A$ e si denota con $\operatorname{Dr}(A) = \{x \in \mathbb{R} \mid x \text{ è di accumulazione per } A\}$.
- Un punto $x_0 \in A$ che non è di accumulazione per $A$ si dice **punto isolato** di $A$, cioè:
$$
x_0 \in A \text{ è isolato in } A \iff \exists U \text{ intorno di } x_0 \text{ t.c. } U \cap A = \{x_0\}.
$$

**Punti di aderenza, chiusura e insiemi chiusi (Definizioni 1.1 e 1.5, Lez. 21).** Sia $A \subset \mathbb{R}$ e $x \in \mathbb{R}$.
- $x$ si dice **punto aderente** (o *punto di aderenza*) ad $A$ se:
$$
\forall U \text{ intorno di } x : U \cap A \neq \emptyset.
$$
- L'insieme dei punti di aderenza di $A$ si chiama **chiusura** (o *aderenza*) di $A$ e si indica con $\overline{A}$:
$$
\overline{A} = \{x \in \mathbb{R} \mid \forall U \text{ intorno di } x : U \cap A \neq \emptyset\}.
$$
- Un insieme $A \subset \mathbb{R}$ si dice **chiuso** se coincide con la propria chiusura, cioè $A = \overline{A}$.

### Proprietà e osservazioni essenziali
- **Differenze tra aderenza e accumulazione (Osservazioni 1.2–1.3, Lez. 21):**
  1. Un punto di aderenza è sempre **finito** ($x \in \mathbb{R}$), mentre un punto di accumulazione può appartenere a $\overline{\mathbb{R}}$ (in particolare $+\infty$ è di accumulazione per $A \iff A$ è illimitato superiormente; $-\infty$ è di accumulazione per $A \iff A$ è illimitato inferiormente).
  2. Vale sempre $A \subset \overline{A}$, e $\overline{A} = A \cup \operatorname{Dr}(A)$ (unione di $A$ con i suoi punti di accumulazione al finito). Se $x \notin A$, allora $x$ è aderente ad $A \iff x$ è di accumulazione per $A$.
  3. Un insieme chiuso contiene tutti i suoi punti di accumulazione finiti ($\operatorname{Dr}(A) \subset A$).
- **Proprietà della chiusura (Proposizione 1.6, Lez. 21):** $\overline{A}$ è chiuso ed è il più piccolo insieme chiuso contenente $A$.
- **Esempi notevoli:**
  - $\overline{]a, b[} = \overline{[a, b[} = \overline{]a, b]} = [a, b]$; gli intervalli $[a, b]$, $[a, +\infty[$, $]-\infty, b]$ sono chiusi.
  - $\overline{\mathbb{Q}} = \overline{\mathbb{R} \setminus \mathbb{Q}} = \mathbb{R}$ (densità topologica).
  - Per $A = \{1/n \mid n \in \mathbb{N}^*\}$: ogni punto di $A$ è isolato, $\operatorname{Dr}(A) = \{0\}$, $\overline{A} = A \cup \{0\}$.
  - Per $A = \mathbb{N}$: tutti i punti di $\mathbb{N}$ sono isolati, $\operatorname{Dr}(\mathbb{N}) = \emptyset$, ma $+\infty$ è punto di accumulazione in $\overline{\mathbb{R}}$; $\mathbb{N}$ è chiuso in $\mathbb{R}$.
- **Proprietà degli intorni (Proposizione 1.3, Lez. 13):** (i) $x_0 \in U$; (ii) $U, V$ intorni di $x_0 \Rightarrow U \cap V$ intorno di $x_0$; (iii) $x \in U \Rightarrow \exists V$ intorno di $x$ con $V \subset U$; (iv) **separazione (Hausdorff):** $x, y \in \overline{\mathbb{R}}, x \neq y \Rightarrow \exists U$ intorno di $x$ e $V$ intorno di $y$ tali che $U \cap V = \emptyset$.

---

## 12. Definizione di limite: generale (con intorni) e particolare per i vari casi che $x_0$ e $\ell$ siano finiti o $\pm\infty$. Limite di una restrizione di una funzione e criterio per provare che un limite non esiste. Limite destro e limite sinistro

**Riferimento:** Lezione 13, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 125–129) e Lezione 14, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 130–138). ^def-12

### Definizione / Enunciato formale

**Definizione generale di limite (Definizione 2.2, Lez. 13).** Sia $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$, $x_0 \in \overline{\mathbb{R}}$ un **punto di accumulazione** per $A$ ed $\ell \in \overline{\mathbb{R}}$. Posto $A_{x_0} := A \setminus \{x_0\}$, si dice che $\ell$ è il **limite** di $f(x)$ per $x \to x_0$, e si scrive $\displaystyle \lim_{x \to x_0} f(x) = \ell$ (oppure $f(x) \to \ell$ per $x \to x_0$), se:
$$
\forall V \text{ intorno di } \ell,\ \exists U \text{ intorno di } x_0 \text{ t.c. } \forall x \in U \cap A_{x_0} : f(x) \in V \qquad \big(\text{cioè } f(U \cap A_{x_0}) \subset V\big).
$$
- Se $\ell \in \mathbb{R}$ si dice che $f$ **converge** a $\ell$; se $\ell = +\infty$ (risp. $-\infty$) si dice che $f$ **diverge positivamente** (risp. **negativamente**).
- Se esiste $\ell \in \overline{\mathbb{R}}$ tale che $\lim_{x \to x_0} f(x) = \ell$, $f$ si dice **regolare** per $x \to x_0$. Il limite, se esiste, è **unico** (Teorema 2.4, Lez. 13).

**Specializzazione nei vari casi (Sezione 1, Lez. 14):**

| Caso | Scrittura | Formulazione equivalente ($\varepsilon$-$\delta$ / $\alpha$-$\beta$) |
|---|---|---|
| $x_0 \in \mathbb{R},\ \ell \in \mathbb{R}$ | $\lim_{x \to x_0} f(x) = \ell$ | $\forall \varepsilon > 0\ \exists \delta > 0 \text{ t.c. } \forall x \in A : 0 < \lvert x - x_0 \rvert < \delta \Rightarrow \lvert f(x) - \ell \rvert < \varepsilon$ |
| $x_0 \in \mathbb{R},\ \ell = +\infty$ | $\lim_{x \to x_0} f(x) = +\infty$ | $\forall \beta > 0\ \exists \delta > 0 \text{ t.c. } \forall x \in A : 0 < \lvert x - x_0 \rvert < \delta \Rightarrow f(x) > \beta$ |
| $x_0 \in \mathbb{R},\ \ell = -\infty$ | $\lim_{x \to x_0} f(x) = -\infty$ | $\forall \beta > 0\ \exists \delta > 0 \text{ t.c. } \forall x \in A : 0 < \lvert x - x_0 \rvert < \delta \Rightarrow f(x) < -\beta$ |
| $x_0 = +\infty,\ \ell \in \mathbb{R}$ | $\lim_{x \to +\infty} f(x) = \ell$ | $\forall \varepsilon > 0\ \exists \alpha > 0 \text{ t.c. } \forall x \in A : x > \alpha \Rightarrow \lvert f(x) - \ell \rvert < \varepsilon$ |
| $x_0 = -\infty,\ \ell \in \mathbb{R}$ | $\lim_{x \to -\infty} f(x) = \ell$ | $\forall \varepsilon > 0\ \exists \alpha > 0 \text{ t.c. } \forall x \in A : x < -\alpha \Rightarrow \lvert f(x) - \ell \rvert < \varepsilon$ |
| $x_0 = +\infty,\ \ell = +\infty$ | $\lim_{x \to +\infty} f(x) = +\infty$ | $\forall \beta > 0\ \exists \alpha > 0 \text{ t.c. } \forall x \in A : x > \alpha \Rightarrow f(x) > \beta$ |
| $x_0 = -\infty,\ \ell = +\infty$ | $\lim_{x \to -\infty} f(x) = +\infty$ | $\forall \beta > 0\ \exists \alpha > 0 \text{ t.c. } \forall x \in A : x < -\alpha \Rightarrow f(x) > \beta$ |
| $x_0 = +\infty,\ \ell = -\infty$ | $\lim_{x \to +\infty} f(x) = -\infty$ | $\forall \beta > 0\ \exists \alpha > 0 \text{ t.c. } \forall x \in A : x > \alpha \Rightarrow f(x) < -\beta$ |
| $x_0 = -\infty,\ \ell = -\infty$ | $\lim_{x \to -\infty} f(x) = -\infty$ | $\forall \beta > 0\ \exists \alpha > 0 \text{ t.c. } \forall x \in A : x < -\alpha \Rightarrow f(x) < -\beta$ |

**Limite di una restrizione (Teorema 2.1, Lez. 14).** Sia $f : A \to \mathbb{R}$, $B \subset A$, e $x_0 \in \overline{\mathbb{R}}$ punto di accumulazione per $B$ (e quindi anche per $A$). Se $\ell \in \overline{\mathbb{R}}$, allora:
$$
\lim_{x \to x_0} f(x) = \ell \implies \lim_{x \to x_0} f|_B(x) = \ell.
$$

**Criterio per provare che un limite non esiste (Corollario 2.3, Lez. 14).** Sia $f : A \to \mathbb{R}$ e $x_0 \in \overline{\mathbb{R}}$ punto di accumulazione per $A$. Se esistono due sottoinsiemi $B_1, B_2 \subset A$ tali che:
1. $x_0$ è punto di accumulazione sia per $B_1$ sia per $B_2$;
2. $\displaystyle \lim_{x \to x_0} f|_{B_1}(x) = \ell_1$ e $\displaystyle \lim_{x \to x_0} f|_{B_2}(x) = \ell_2$ con $\ell_1 \neq \ell_2$;

allora $f$ **non è regolare** per $x \to x_0$ (il limite non esiste).

**Limite sinistro e limite destro (Definizione 3.1 e Teorema 3.2, Lez. 14).** Sia $A \subset \mathbb{R}$ non vuoto, $x_0 \in \mathbb{R}$, e poniamo $A_{x_0}^- = A \cap ]-\infty, x_0[$ e $A_{x_0}^+ = A \cap ]x_0, +\infty[$.
- $x_0$ è punto di **accumulazione a sinistra** (risp. **a destra**) per $A$ se è di accumulazione per $A_{x_0}^-$ (risp. $A_{x_0}^+$).
- Il **limite sinistro** $\displaystyle \lim_{x \to x_0^-} f(x) = f(x_0^-)$ (risp. **limite destro** $\displaystyle \lim_{x \to x_0^+} f(x) = f(x_0^+)$) è il limite per $x \to x_0$ della restrizione $f|_{A_{x_0}^-}$ (risp. $f|_{A_{x_0}^+}$):
$$
\forall V \text{ intorno di } \ell,\ \exists U \text{ intorno di } x_0 \text{ t.c. } \forall x \in U \cap A_{x_0}^- \ \big(\text{risp. } U \cap A_{x_0}^+\big) : f(x) \in V.
$$
- **Equivalenza con il limite bilaterale (Teorema 3.2, Lez. 14):** Se $x_0 \in \mathbb{R}$ è di accumulazione sia a sinistra sia a destra per $A$ e $\ell \in \overline{\mathbb{R}}$, allora:
$$
\lim_{x \to x_0} f(x) = \ell \iff \lim_{x \to x_0^-} f(x) = \ell \quad \text{e} \quad \lim_{x \to x_0^+} f(x) = \ell.
$$

### Proprietà e osservazioni essenziali
- **Indipendenza dal valore $f(x_0)$ (Osservazione 2.3, Lez. 13):** nella definizione si impone $x \in A_{x_0} = A \setminus \{x_0\}$ (ovvero $0 < |x - x_0| < \delta$). Il limite non dipende dal fatto che $f$ sia definita in $x_0$, né dall'eventuale valore $f(x_0)$.
- **Esempi classici di non esistenza del limite:**
  - $f(x) = \operatorname{sen}(1/x)$ per $x \to 0$: con $B_1 = \{\frac{1}{k\pi} \mid k \in \mathbb{Z}^*\}$ ($f|_{B_1} \equiv 0$) e $B_2 = \{\frac{1}{\pi/2 + 2k\pi} \mid k \in \mathbb{Z}\}$ ($f|_{B_2} \equiv 1$) si ottengono limiti distinti.
  - Funzione di Dirichlet su $[0, 1]$: con $B_1 = [0,1] \cap \mathbb{Q}$ ($f \equiv 1$) e $B_2 = [0,1] \setminus \mathbb{Q}$ ($f \equiv 0$), non è regolare in nessun punto.
  - $\operatorname{sgn}(x)$ e $1/x$ per $x \to 0$: hanno limite sinistro e destro diversi ($-1 \neq 1$ e $-\infty \neq +\infty$).

> [!tip] Focus Appelli
> La definizione di limite è richiesta esplicitamente negli Appelli 06.04.2023 e 03.06.2025 (`Domanda 1.1a`) come prologo al Teorema dei Carabinieri.
> - **Errore fatale da evitare:** non dimenticare $0 < |x - x_0| < \delta$ (escludendo $x = x_0$, cioè $x \in U \cap A_{x_0}$) e non invertire l'ordine dei quantificatori ($\forall \varepsilon > 0\ \exists \delta > 0$, **mai** $\exists \delta\ \forall \varepsilon$!).
> - Inoltre, il Teorema di unicità del limite è il **Teorema 3 della Lista 2**.

---

## 13. Limite di una successione reale: $\ell \in \mathbb{R}$ e $\ell = \pm\infty$. Sottosuccessioni e limiti di sottosuccessioni

**Riferimento:** Lezione 15, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 139–148). ^def-13

### Definizione / Enunciato formale

**Limite di una successione (Definizione 1.1, Lez. 15).** Sia $(a_n)_{n \in \mathbb{N}}$ una successione reale (cioè $a : \mathbb{N} \to \mathbb{R}$; $+\infty$ è l'unico punto di accumulazione di $\mathbb{N}$ in $\overline{\mathbb{R}}$) e $\ell \in \overline{\mathbb{R}}$. Si dice che $\displaystyle \lim_{n \to +\infty} a_n = \ell$ (o $a_n \to \ell$) se:
$$
\forall V \text{ intorno di } \ell,\ \exists \nu \in \mathbb{N} \text{ t.c. } \forall n \in \mathbb{N} : n > \nu \Rightarrow a_n \in V.
$$
Nei tre casi particolari:
- **Convergenza ($\ell \in \mathbb{R}$):** $\forall \varepsilon > 0\ \exists \nu \in \mathbb{N} \text{ t.c. } \forall n \in \mathbb{N} : n > \nu \Rightarrow |a_n - \ell| < \varepsilon$.
  (In particolare, $a_n \to 0 \iff \forall \varepsilon > 0\ \exists \nu \in \mathbb{N} \text{ t.c. } \forall n \in \mathbb{N},\, n > \nu \Rightarrow |a_n| < \varepsilon$.)
- **Divergenza positiva ($\ell = +\infty$):** $\forall \beta > 0\ \exists \nu \in \mathbb{N} \text{ t.c. } \forall n \in \mathbb{N} : n > \nu \Rightarrow a_n > \beta$.
- **Divergenza negativa ($\ell = -\infty$):** $\forall \beta > 0\ \exists \nu \in \mathbb{N} \text{ t.c. } \forall n \in \mathbb{N} : n > \nu \Rightarrow a_n < -\beta$.

Se esiste $\ell \in \overline{\mathbb{R}}$ tale che $a_n \to \ell$, la successione si dice **regolare**; altrimenti **non regolare** (o *indeterminata*).

**Successione limitata (Sezione 2, Lez. 15).** $(a_n)_{n \in \mathbb{N}}$ si dice **limitata** se $\exists m, M \in \mathbb{R}$ tali che $\forall n \in \mathbb{N} : m \le a_n \le M$, equivalentemente $\exists C > 0$ tale che $\forall n \in \mathbb{N} : |a_n| \le C$.
- **Proposizione 2.2 (Lez. 15):** Ogni successione numerica convergente è limitata (ma non vale il viceversa, es. $a_n = (-1)^n$ o $a_n = \operatorname{sen} n$).
- **Proposizione 2.3 (Lez. 15):** Ogni successione divergente positivamente (risp. negativamente) è illimitata superiormente (risp. inferiormente).

**Sottosuccessione (Definizione 3.1, Lez. 15).** Data una successione $(a_n)_{n \in \mathbb{N}}$, si chiama **sottosuccessione** (o *successione estratta*) di $(a_n)_{n \in \mathbb{N}}$ ogni successione del tipo $(a_{n_k})_{k \in \mathbb{N}}$ dove $(n_k)_{k \in \mathbb{N}}$ è una successione **strettamente crescente** di numeri naturali (cioè la composizione $a \circ n$ con $n : \mathbb{N} \to \mathbb{N}$ strettamente crescente; per il Lemma 3.3 vale $\forall k \in \mathbb{N} : n_k \ge k$).

**Teorema sui limiti delle sottosuccessioni (Teorema 3.5, Lez. 15).** Sia $(a_n)_{n \in \mathbb{N}}$ una successione reale, $(a_{n_k})_{k \in \mathbb{N}}$ una sua sottosuccessione ed $\ell \in \overline{\mathbb{R}}$. Allora:
$$
\lim_{n \to +\infty} a_n = \ell \implies \lim_{k \to +\infty} a_{n_k} = \ell.
$$
(Se una successione è regolare, tutte le sue sottosuccessioni sono regolari e hanno lo stesso limite.)

### Proprietà e osservazioni essenziali
- **Carattere locale (Proposizione 2.1, Lez. 15):** modificare un numero finito di termini di una successione non ne altera il limite (se $a_n = b_n$ per $n > \nu_0$, allora $\lim a_n = \ell \iff \lim b_n = \ell$).
- **Criterio di non regolarità tramite sottosuccessioni (Osservazione 3.7):** se $(a_n)$ ammette due sottosuccessioni con limiti diversi, allora $(a_n)$ non è regolare (es. $a_n = (-1)^n$ ha $a_{2k} = 1 \to 1$ e $a_{2k+1} = -1 \to -1$).
- **Criterio pari/dispari (Teorema 3.10, Lez. 15):** se $\lim_{k \to +\infty} a_{2k} = \ell$ e $\lim_{k \to +\infty} a_{2k+1} = \ell$ (con lo stesso $\ell \in \overline{\mathbb{R}}$), allora $\lim_{n \to +\infty} a_n = \ell$.
- **Successione geometrica $(q^n)_{n \in \mathbb{N}}$ (Proposizione 3.9, Lez. 15):**
  - se $q > 1$: $q^n \to +\infty$;
  - se $q = 1$: $q^n \to 1$;
  - se $|q| < 1$: $q^n \to 0$;
  - se $q \le -1$: $(q^n)_{n \in \mathbb{N}}$ **non è regolare**.
- **Altri limiti elementari di successioni (Esempio 1.3, Lez. 15):** per $a > 0$, $\lim_{n \to +\infty} \sqrt[n]{a} = 1$; per $p \in \mathbb{R}$, $\lim_{n \to +\infty} n^p$ vale $+\infty$ se $p > 0$, $1$ se $p = 0$, $0$ se $p < 0$.

> [!tip] Focus Appelli
> Compare continuamente negli Appelli (18.01.2023 B, 07.02.2023 A/B, 19.04.2024, 02.07.2024, 13.09.2024, 23.01.2025 A, 08.04.2025, 17.07.2025, 19.01.2026) sia come definizione propedeutica alla **Lista 1, Teorema 2** (ogni successione convergente è limitata) e al **Teorema 11** ($a_n \to 0$), sia in domande opzionali mirate:
> - *Esempio di successione limitata positiva ma non convergente* (18.01.2023 B): $a_n = 2 + (-1)^n$ (valori $1, 3, 1, 3, \dots$).
> - *Esempio di successione limitata non convergente che non sia a segni alterni* (19.04.2024 e 02.07.2024): $a_n = 2 + (-1)^n$ oppure $a_n = \operatorname{sen}(n\pi/2)$ o $a_n = \operatorname{sen} n$. Ammette una sottosuccessione convergente? **Sì**, per il Teorema di Bolzano-Weierstrass!
> - *Se una successione diverge positivamente, si può estrarre una sottosuccessione limitata?* (19.01.2026): **No!** Per il Teorema 3.5 ogni sottosuccessione diverge anch'essa a $+\infty$, quindi per la Proposizione 2.3 è illimitata superiormente.
> - *La successione $((-1)^n)_{n \in \mathbb{N}}$ è limitata o convergente? Ammette un'estratta convergente?* (08.04.2025): è limitata ($|(-1)^n| = 1 \le 1$), non convergente; ammette le estratte convergenti $a_{2k} = 1 \to 1$ e $a_{2k+1} = -1 \to -1$.

---

## 14. Operazioni con i limiti in $\mathbb{R}$ e in $\overline{\mathbb{R}}$ e forme indeterminate

**Riferimento:** Lezione 16, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 150–155) e Lezione 17, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 163–167). ^def-14

### Definizione / Enunciato formale

Sia $A \subset \mathbb{R}$, $x_0 \in \overline{\mathbb{R}}$ punto di accumulazione per $A$, e $f, g : A \to \mathbb{R}$ tali che $\displaystyle \lim_{x \to x_0} f(x) = \ell$ e $\displaystyle \lim_{x \to x_0} g(x) = m$.

**Operazioni con i limiti finiti in $\mathbb{R}$ (Proposizione 2.1 e Teorema 2.4, Lez. 16).** Siano $\ell, m \in \mathbb{R}$:
1. **Valore assoluto:** $\displaystyle \lim_{x \to x_0} |f(x)| = |\ell|$. (Inoltre $f$ è limitata in un intorno di $x_0$: $|f(x)| \le 1 + |\ell|$ definitivamente, Proposizione 2.2.)
2. **Somma:** $\displaystyle \lim_{x \to x_0} (f(x) + g(x)) = \ell + m$.
3. **Prodotto:** $\displaystyle \lim_{x \to x_0} (f(x) g(x)) = \ell m$.
4. **Quoziente:** se $m \neq 0$ e $g(x) \neq 0$ su $A$ (o definitivamente in un intorno di $x_0$), allora $\displaystyle \lim_{x \to x_0} \frac{f(x)}{g(x)} = \frac{\ell}{m}$.

**Operazioni con i limiti in $\overline{\mathbb{R}}$ (Teoremi 1.2, 1.5, Corollario 1.4 e Osservazioni 1.3, 1.6, Lez. 17).**
- **Somma con limiti infiniti (Teorema 1.2 e Corollario 1.4):**
  - Se $f(x) \to +\infty$ e $g$ è **limitata inferiormente** in un intorno di $x_0$ (in particolare se $g(x) \to m > -\infty$), allora $(f + g)(x) \to +\infty$.
  - Se $f(x) \to -\infty$ e $g$ è **limitata superiormente** in un intorno di $x_0$ (in particolare se $g(x) \to m < +\infty$), allora $(f + g)(x) \to -\infty$.
  - Convenzioni in $\overline{\mathbb{R}}$: $(+\infty) + m = +\infty$ ($\forall m \in \mathbb{R} \cup \{+\infty\}$); $(-\infty) + m = -\infty$ ($\forall m \in \mathbb{R} \cup \{-\infty\}$).
- **Prodotto e reciproco con limiti infiniti (Teorema 1.5 e Osservazione 1.6):**
  - Se $f(x) \to \pm\infty$ e $g(x) \to m \in \overline{\mathbb{R}} \setminus \{0\}$, allora $f(x)g(x) \to \pm\infty$ se $m > 0$, oppure $\mp\infty$ se $m < 0$.
  - Se $f(x) \neq 0$ e $f(x) \to \pm\infty$, allora $\dfrac{1}{f(x)} \to 0$ (e più in generale $\dfrac{m}{\pm\infty} = 0$ per $m \in \mathbb{R}$).
  - Se $f(x) \neq 0$, $f(x) \to 0$ e $f(x) > 0$ (risp. $f(x) < 0$) in un intorno di $x_0$ (notazione $0^+$, risp. $0^-$), allora $\dfrac{1}{f(x)} \to +\infty$ (risp. $-\infty$).
- **Prodotto di infinitesima per limitata (Corollario 3.13, Lez. 16):** se $f(x) \to 0$ e $g$ è limitata in un intorno di $x_0$, allora $f(x)g(x) \to 0$.

**Forme indeterminate (Lez. 17, Sez. 1 e Lez. 20):** Le espressioni algebriche a cui non si possono estendere univocamente le operazioni in $\overline{\mathbb{R}}$ (il risultato può essere finito, $\pm\infty$, oppure il limite può non esistere) sono:
$$
+\infty - \infty, \qquad 0 \cdot (\pm\infty), \qquad \frac{0}{0}, \qquad \frac{\pm\infty}{\pm\infty},
$$
a cui si aggiungono, passando all'esponenziale $f(x)^{g(x)} = e^{g(x)\log f(x)}$, le forme esponenziali indeterminate:
$$
1^{\pm\infty}, \qquad 0^0, \qquad (+\infty)^0.
$$

### Proprietà e osservazioni essenziali
- **Attenzione al segno di $0$ al denominatore:** se $f(x) \to 0$ cambiando segno in ogni intorno di $x_0$ (es. $f(x) = x$ per $x \to 0$), allora $\lim_{x \to x_0} \frac{1}{f(x)}$ **non esiste** ($1/0^-$ dà $-\infty$ e $1/0^+$ dà $+\infty$).
- **Limitatezza locale senza esistenza del limite:** nel Teorema 1.2 (somma $+\infty + g$) e nel Corollario 3.13 ($0 \cdot g$), **non serve** che $g$ ammetta limite (es. $\lim_{x \to 0} \big(\frac{1}{x^2} + \operatorname{sen}(1/x)\big) = +\infty$ e $\lim_{x \to 0} x^2 \operatorname{sen}(1/x) = 0$).
- **Proposizione 1.1 (Lez. 17):** se $\lim_{x \to x_0} f(x) = \ell > -\infty$ (risp. $\ell < +\infty$), allora $f$ è limitata inferiormente (risp. superiormente) in un intorno di $x_0$.

---

## 15. Limiti di funzioni e successioni monotone e numero di Nepero

**Riferimento:** Lezione 17, Sezione 3 (`FdM Lessons 2025.pdf`, pp. 170–175) e Lezione 18, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 176–179).

### Definizione / Enunciato formale

**Teorema sull'esistenza dei limiti unilaterali delle funzioni monotone (Teorema 3.1, Lez. 17).** Sia $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$ **crescente** (risp. **decrescente**) e $x_0 \in \overline{\mathbb{R}}$.
1. Se $x_0$ è punto di accumulazione **a sinistra** per $A$, allora esiste in $\overline{\mathbb{R}}$ il limite sinistro e vale:
$$
\lim_{x \to x_0^-} f(x) = \sup_{\substack{x \in A \\ x < x_0}} f(x) \qquad \left(\text{risp. } \inf_{\substack{x \in A \\ x < x_0}} f(x)\right).
$$
   In particolare, per $x_0 = +\infty$: $\displaystyle \lim_{x \to +\infty} f(x) = \sup_A f$ (risp. $\inf_A f$).
2. Se $x_0$ è punto di accumulazione **a destra** per $A$, allora esiste in $\overline{\mathbb{R}}$ il limite destro e vale:
$$
\lim_{x \to x_0^+} f(x) = \inf_{\substack{x \in A \\ x > x_0}} f(x) \qquad \left(\text{risp. } \sup_{\substack{x \in A \\ x > x_0}} f(x)\right).
$$
   In particolare, per $x_0 = -\infty$: $\displaystyle \lim_{x \to -\infty} f(x) = \inf_A f$ (risp. $\sup_A f$).

**Corollario sui limiti di successioni monotone (Corollario 1.1, Lez. 18).** Ogni successione reale monotona $(a_n)_{n \in \mathbb{N}}$ è **regolare**; in particolare:
1. se $(a_n)_{n \in \mathbb{N}}$ è **crescente**, allora $\displaystyle \lim_{n \to +\infty} a_n = \sup_{n \in \mathbb{N}} a_n \in ]-\infty, +\infty]$ (converge se e solo se è limitata superiormente, altrimenti diverge a $+\infty$);
2. se $(a_n)_{n \in \mathbb{N}}$ è **decrescente**, allora $\displaystyle \lim_{n \to +\infty} a_n = \inf_{n \in \mathbb{N}} a_n \in [-\infty, +\infty[$ (converge se e solo se è limitata inferiormente, altrimenti diverge a $-\infty$).

**Numero di Nepero (Proposizione 1.3, Definizione 1.4 e Proposizione 2.1, Lez. 18).**
- La successione $\left(\left(1 + \frac{1}{n}\right)^n\right)_{n \in \mathbb{N}^*}$ è **strettamente crescente** e **limitata**; inoltre:
$$
\forall n \in \mathbb{N}^* : 2 \le \left(1 + \frac{1}{n}\right)^n \le \sum_{k=0}^{n} \frac{1}{k!} < 3.
$$
- Pertanto essa converge al proprio estremo superiore, che si definisce come **numero di Nepero** (o *di Eulero*) $e \in ]2, 3]$ ($e \approx 2.7182818284\dots$, irrazionale):
$$
e := \lim_{n \to +\infty} \left(1 + \frac{1}{n}\right)^n = \sup_{n \in \mathbb{N}^*} \left(1 + \frac{1}{n}\right)^n = \lim_{n \to +\infty} \sum_{k=0}^{n} \frac{1}{k!}.
$$

### Proprietà e osservazioni essenziali
- **Disuguaglianze nei punti interni (Osservazione 3.2, Lez. 17):** se $f : A \to \mathbb{R}$ è crescente e $x_0 \in A$ è di accumulazione bilaterale per $A$, allora $f(x_0^-)$ e $f(x_0^+)$ sono entrambi **finiti** e vale:
$$
f(x_0^-) \le f(x_0) \le f(x_0^+).
$$
  La quantità $f(x_0^+) - f(x_0^-)$ si dice **salto** di $f$ in $x_0$. Per $f$ decrescente le disuguaglianze si invertono: $f(x_0^-) \ge f(x_0) \ge f(x_0^+)$.
- **Limiti notevoli collegati a $e$ (Sezione 4, Lez. 20):**
$$
\lim_{x \to \pm\infty} \left(1 + \frac{p}{x}\right)^x = e^p, \qquad \lim_{x \to 0} (1 + px)^{1/x} = e^p \qquad (\forall p \in \mathbb{R}).
$$

> [!tip] Focus Appelli
> Il Teorema 3.1 della Lez. 17 (limiti unilaterali delle funzioni monotone) è il **Teorema 5 della Lista 2** (con dimostrazione). Inoltre viene testato a risposta multipla negli Appelli 05.07.2023 (`Domanda 1.4b`) e 13.09.2024 (`Domanda 1.3b`):
> - Se $f : [a, b] \to \mathbb{R}$ è strettamente crescente, allora $\lim_{x \to b} f(x) = \sup_{x \in [a, b[} f(x)$ (attenzione: $x$ varia in $[a, b[$, **escludendo** $b$, quindi il limite può essere strettamente minore di $f(b)$ se $f$ non è continua in $b$!).
> - Se $(a_n)_{n \in \mathbb{N}}$ è limitata e monotona (Appello 03.06.2025, `Domanda 1.3b`), allora $\sup_n a_n = \lim_{n \to +\infty} a_n$ se crescente, e $\sup_n a_n = a_0$ se decrescente.

---

## 16. Limiti delle funzioni composte. Confronto locale tra funzioni (i concetti di trascurabile, stesso ordine e asintotico). Gerarchia degli infinitesimi e infiniti per funzioni e successioni

**Riferimento:** Lezione 18, Sezioni 3–4 (`FdM Lessons 2025.pdf`, pp. 180–187) e Lezione 19, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 188–192).

### Definizione / Enunciato formale

**Teorema sul limite delle funzioni composte (Teorema 3.1, Lez. 18 e Osservazione 1.2, Lez. 20).** Siano $A, B \subset \mathbb{R}$ non vuoti, $f : A \to \mathbb{R}$ e $g : B \to \mathbb{R}$ con $f(A) \subset B$. Siano $x_0 \in \overline{\mathbb{R}}$ di accumulazione per $A$ e $y_0 \in \overline{\mathbb{R}}$ di accumulazione per $B$. Supponiamo che:
1. $\displaystyle \lim_{x \to x_0} f(x) = y_0$ e $\displaystyle \lim_{y \to y_0} g(y) = \ell \in \overline{\mathbb{R}}$;
2. $f(x) \neq y_0$ in un intorno di $x_0$ (cioè definitivamente per $x \to x_0$).

Allora:
$$
\lim_{x \to x_0} (g \circ f)(x) = \ell.
$$
Inoltre, se $y_0 \in B$ e $g$ è **continua** in $y_0$ (cioè $\ell = g(y_0)$), la tesi vale **anche senza** l'ipotesi (2).

**Confronto locale tra funzioni (Definizione 4.1 e Proposizione 4.4, Lez. 18).** Siano $f, g : A \to \mathbb{R}$ e $x_0 \in \overline{\mathbb{R}}$ punto di accumulazione per $A$.
- **$f$ è trascurabile rispetto a $g$** (o *$f$ è un o piccolo di $g$*) per $x \to x_0$, scritto $f \ll g$ oppure $f = o(g)$ per $x \to x_0$, se esiste una funzione $\sigma : A \to \mathbb{R}$ tale che:
$$
f(x) = \sigma(x) g(x) \text{ in un intorno di } x_0 \qquad \text{e} \qquad \lim_{x \to x_0} \sigma(x) = 0.
$$
- **$f$ è dello stesso ordine di $g$** per $x \to x_0$, scritto $f \asymp g$ per $x \to x_0$, se esiste $\sigma : A \to \mathbb{R}$ tale che $f(x) = \sigma(x) g(x)$ in un intorno di $x_0$ e $\displaystyle \lim_{x \to x_0} \sigma(x) = \ell \in \mathbb{R}^*$.
- **$f$ è asintotica a $g$** per $x \to x_0$, scritto $f \sim g$ per $x \to x_0$, se esiste $\sigma : A \to \mathbb{R}$ tale che $f(x) = \sigma(x) g(x)$ in un intorno di $x_0$ e $\displaystyle \lim_{x \to x_0} \sigma(x) = 1$.

**Caratterizzazione tramite rapporto (Proposizione 4.4, Lez. 18):** Se $g(x) \neq 0$ su $A_{x_0}$ (o in un intorno di $x_0$), allora per $x \to x_0$:
$$
f = o(g) \iff \lim_{x \to x_0} \frac{f(x)}{g(x)} = 0, \qquad
f \asymp g \iff \lim_{x \to x_0} \frac{f(x)}{g(x)} = \ell \in \mathbb{R}^*, \qquad
f \sim g \iff \lim_{x \to x_0} \frac{f(x)}{g(x)} = 1.
$$
Inoltre, se $f(x) \neq 0$ in un intorno di $x_0$, $g = o(f) \iff \displaystyle \lim_{x \to x_0} \left|\frac{f(x)}{g(x)}\right| = +\infty$.

**Infinitesimi e infiniti (Definizioni 4.6 e 4.7, Lez. 18):**
- $f$ è un **infinitesimo** per $x \to x_0$ se $\lim_{x \to x_0} f(x) = 0$; è un **infinito** per $x \to x_0$ se $\lim_{x \to x_0} |f(x)| = +\infty$.
- Se $f, g$ sono **infinitesimi** e $f \ll g$ (cioè $f = o(g)$), $f$ è un **infinitesimo di ordine superiore** rispetto a $g$ (e $g$ di ordine inferiore rispetto a $f$).
- Se $f, g$ sono **infiniti** e $f \ll g$ (cioè $f = o(g)$), $f$ è un **infinito di ordine inferiore** rispetto a $g$ (e $g$ di ordine superiore rispetto a $f$).

**Gerarchie di infiniti e infinitesimi (Proposizioni 1.2, 1.6 e Osservazioni 1.3, 1.4, Lez. 19).** Siano $a > 1$ e $\alpha > 0$:
- **Limiti fondamentali per funzioni:**
$$
\lim_{x \to +\infty} \frac{a^x}{x^\alpha} = +\infty, \quad
\lim_{x \to -\infty} |x|^\alpha a^x = 0, \quad
\lim_{x \to +\infty} \frac{\log_a x}{x^\alpha} = 0, \quad
\lim_{x \to 0^+} x^\alpha \log_a x = 0, \quad
\lim_{x \to +\infty} \frac{x^x}{a^x} = +\infty.
$$
- **Gerarchia degli infiniti per funzioni ($x \to +\infty$, con $a > 1, \alpha > 0$):**
$$
\log_a x \ll x^\alpha \ll a^x \ll x^x.
$$
- **Gerarchia degli infiniti per successioni ($n \to +\infty$, con $a > 1, \alpha > 0$):**
$$
\log_a n \ll n^\alpha \ll a^n \ll n! \ll n^n \ll (2n)!.
$$
- **Confronto tra potenze ($\alpha > \beta > 0$):** per $x \to 0$, $|x|^\alpha \ll |x|^\beta$; per $x \to \pm\infty$, $|x|^\beta \ll |x|^\alpha$.
- **Gerarchia degli infinitesimi per successioni ($n \to +\infty$):** prendendo i reciproci si inverte l'ordine (dall'infinitesimo di ordine inferiore a quello di ordine superiore):
$$
\frac{1}{\log_a n} \gg \frac{1}{n^\alpha} \gg \frac{1}{a^n} \gg \frac{1}{n!} \gg \frac{1}{n^n} \gg \frac{1}{(2n)!}.
$$
- **Criterio del rapporto per successioni (Proposizione 1.5, Lez. 19):** se $a_n > 0$ e $\lim_{n \to +\infty} \frac{a_{n+1}}{a_n} = \ell \in [0, +\infty]$, allora $\lim_{n \to +\infty} a_n = +\infty$ se $\ell > 1$, e $\lim_{n \to +\infty} a_n = 0$ se $\ell < 1$.

### Proprietà e osservazioni essenziali
- **Necessità dell'ipotesi $f(x) \neq y_0$ nel teorema sulle composte (Osservazione 3.4, Lez. 18):** controesempio $f(x) = \lfloor x + 1/2 \rfloor$ (vale $0$ su $[-1/2, 1/2[$) e $g(y) = 1$ se $y=0$, $0$ se $y \neq 0$: si ha $\lim_{x \to 0} f(x) = 0$ e $\lim_{y \to 0} g(y) = 0$, ma $\lim_{x \to 0} g(f(x)) = 1 \neq 0$.
- **Proprietà algebriche del confronto locale (Proposizione 4.2, Lez. 18):**
  - $\asymp$ e $\sim$ sono **relazioni di equivalenza** (riflessive, simmetriche, transitive); inoltre $f \asymp g \iff \exists \ell \in \mathbb{R}^* \text{ t.c. } f \sim \ell g$.
  - $\ll$ è **transitiva** e $f \ll f \Rightarrow f(x) = 0$ in un intorno di $x_0$.
- **Attenzione nella gerarchia degli infiniti:** $(2n)!$ è di ordine superiore a $n^n$ ($\lim \frac{(2n)!}{n^n} = +\infty$, Proposizione 1.6(iii)), non inferiore!

> [!tip] Focus Appelli
> Argomento molto gettonato nella `Domanda 1.4`:
> - **Appello 06.04.2023 (`Domanda 1.4`):** chiede definizione di $f = o(g)$ per $x \to x_0$ (in `Risposte Appelli` il docente accetta $\lim_{x \to x_0} \frac{f(x)}{g(x)} = 0$ se $g \neq 0$ in un intorno, ma scrivere anche la definizione generale con $\sigma(x)$ garantisce il massimo rigore), più un esempio di $f = o(\operatorname{sen}(x^2))$ per $x \to 0$ (es. $f(x) = x^3$, poiché $\operatorname{sen}(x^2) \sim x^2$ e $x^3/x^2 \to 0$) e di $g$ tale che $\operatorname{sen}(x^2) = o(g)$ per $x \to 0$ (es. $g(x) = x$).
> - **Appello 19.02.2024 A e B (`Domanda 1.4`):** chiede la definizione di infinitesimo di ordine superiore per successioni ($a_n = o(b_n)$, cioè $\lim_{n \to +\infty} a_n / b_n = 0$), l'**ordinamento completo** dal più lento al più veloce di:
> $$\frac{1}{\log(n^{100})},\ \frac{1}{n^{1/100}},\ \frac{1}{n^e},\ \frac{1}{e^n},\ \frac{1}{n!},\ \frac{1}{n^n},\ \frac{1}{(2n)!}$$
>   *(attenzione alla trappola classica: $n^n$ viene **prima** di $(2n)!$ nella scala degli infiniti, quindi $\frac{1}{n^n}$ è infinitesimo di ordine **inferiore** a $\frac{1}{(2n)!}$!)*, e quali danno serie convergente (tutte a partire da $1/n^e$, poiché $e > 1$, mentre $1/\log(n^{100})$ e $1/n^{1/100}$ divergono).

---

## 17. Funzioni continue e operazioni con le funzioni continue. Funzioni Lipschitziane. Prolungamento di funzioni continue. Composizione di funzioni continue. Punti di discontinuità eliminabili, di prima e di seconda specie. Continuità delle funzioni monotone

**Riferimento:** Lezione 19, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 192–196) e Lezione 20, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 199–206).

### Definizione / Enunciato formale

**Funzione continua (Definizione 2.1, Osservazione 2.2 e Proposizione 2.3, Lez. 19).** Sia $f : A \subset \mathbb{R} \to \mathbb{R}$ e $x_0 \in A$. $f$ si dice **continua in $x_0$** se:
$$
\forall V \text{ intorno di } f(x_0),\ \exists U \text{ intorno di } x_0 \text{ t.c. } f(U \cap A) \subset V,
$$
o equivalentemente (in forma $\varepsilon$-$\delta$):
$$
\forall \varepsilon > 0\ \exists \delta > 0 \text{ t.c. } \forall x \in A : |x - x_0| < \delta \Rightarrow |f(x) - f(x_0)| < \varepsilon.
$$
$f$ si dice **continua su $B \subset A$** se è continua in ogni $x_0 \in B$; **continua** (su $A$) se è continua in ogni punto di $A$. L'insieme delle funzioni continue su $A$ si indica con $C(A)$.
- **Caratterizzazione puntuale (Proposizione 2.3, Lez. 19):**
  1. Se $x_0 \in A$ è **punto isolato** di $A$, allora $f$ è **sempre continua** in $x_0$.
  2. Se $x_0 \in A$ è **punto di accumulazione** per $A$, allora:
$$
f \text{ è continua in } x_0 \iff \lim_{x \to x_0} f(x) = f(x_0).
$$

**Operazioni con le funzioni continue (Teorema 2.5, Lez. 19).** Siano $f, g : A \to \mathbb{R}$ continue in $x_0 \in A$. Allora sono continue in $x_0$:
1. $f + g$ e $\lambda f$ ($\lambda \in \mathbb{R}$);
2. $fg$;
3. $f/g$ (se $g(x) \neq 0\ \forall x \in A$, o comunque $g(x_0) \neq 0$ sul dominio di $f/g$);
4. $|f|$;
5. $f \vee g = \max\{f, g\} = \frac{f + g + |f - g|}{2}$ e $f \wedge g = \min\{f, g\} = \frac{f + g - |f - g|}{2}$;
6. la restrizione $f|_B$ per ogni $B \subset A$ con $x_0 \in B$.

**Funzioni Lipschitziane (Definizione 2.9 e Proposizione 2.10, Lez. 19).** Una funzione $f : A \to \mathbb{R}$ si dice **Lipschitziana** se esiste $L > 0$ (*costante di Lipschitz*) tale che:
$$
\forall x, y \in A : |f(x) - f(y)| \le L |x - y|.
$$
**Proposizione 2.10:** Ogni funzione Lipschitziana è continua (anzi, uniformemente continua; esempi con $L = 1$: $\operatorname{sen} x$, $\cos x$, $|x|$).

**Composizione di funzioni continue (Teorema 1.1, Lez. 20).** Siano $A, B \subset \mathbb{R}$ non vuoti, $f : A \to B$, $g : B \to \mathbb{R}$ e $x_0 \in A$. Se $f$ è continua in $x_0$ e $g$ è continua in $f(x_0)$, allora $g \circ f$ è continua in $x_0$. In particolare la composta di due funzioni continue è continua.

**Prolungamento per continuità (Teorema 1.3, Lez. 20).** Sia $A \subset \mathbb{R}$ non vuoto, $f : A \to \mathbb{R}$ continua, e $B \subset \mathbb{R}$ tale che:
1. $A \subset B \subset A \cup \operatorname{Dr}(A)$ (cioè $A \subset B \subset \overline{A}$);
2. $\forall x_0 \in B \setminus A$ esiste **finito** $\displaystyle \lim_{x \to x_0} f(x)$.

Allora esiste **uno e un solo** prolungamento continuo $\bar{f} : B \to \mathbb{R}$ di $f$ a $B$ (cioè $\bar{f}$ continua con $\bar{f}|_A = f$), definito da:
$$
\bar{f}(x) =
\begin{cases}
f(x) & \text{se } x \in A, \\
\displaystyle \lim_{y \to x} f(y) & \text{se } x \in B \setminus A.
\end{cases}
$$

**Punti di discontinuità (Definizione 2.1, Lez. 20).** Sia $f : A \to \mathbb{R}$ e $x_0 \in A$ punto in cui $f$ **non** è continua (quindi necessariamente $x_0$ è punto di accumulazione per $A$). Si distinguono tre specie:
1. **Discontinuità eliminabile:** esiste finito $\displaystyle \lim_{x \to x_0} f(x) = \ell \in \mathbb{R}$, ma $\ell \neq f(x_0)$ (modificando il solo valore in $x_0$ ponendolo uguale a $\ell$, $f$ diventa continua in $x_0$).
2. **Discontinuità di prima specie (o di salto):** $x_0$ è di accumulazione sia a destra sia a sinistra per $A$, esistono **finiti** entrambi i limiti unilaterali $\displaystyle \lim_{x \to x_0^-} f(x) = \ell^- \in \mathbb{R}$ e $\displaystyle \lim_{x \to x_0^+} f(x) = \ell^+ \in \mathbb{R}$, ma $\ell^- \neq \ell^+$. La quantità $\ell^+ - \ell^-$ si chiama **salto** di $f$ in $x_0$.
3. **Discontinuità di seconda specie:** tutti gli altri casi (almeno uno dei limiti destro/sinistro non esiste oppure è infinito).

**Continuità delle funzioni monotone (Sezione 3 e Teorema 3.4, Lez. 20).**
- Per una funzione monotona $f : A \to \mathbb{R}$, i limiti unilaterali in ogni punto di accumulazione $x_0 \in A$ esistono sempre e sono finiti; pertanto i punti di discontinuità di una funzione monotona possono essere **solo eliminabili o di prima specie** (mai di seconda specie!) e formano un insieme al più numerabile (Osservazioni 3.1–3.2).
- **Teorema 3.4 (Lez. 20):** Sia $f : A \to \mathbb{R}$ monotona. Se l'immagine $f(A)$ è un **intervallo**, allora $f$ è **continua** su $A$. (Usato per dimostrare la continuità di $\exp_a$, $\log_a$, $p_\alpha$, $\operatorname{senh}$, $\cosh$, $\operatorname{tgh}$.)

### Proprietà e osservazioni essenziali
- **Appartenenza al dominio (Osservazione 2.2, Lez. 20):** un punto di discontinuità **deve appartenere al dominio $A$**! Ad esempio, $f(x) = 1/x$ definita su $\mathbb{R}^*$ è continua su tutto il suo dominio; **non** ha senso dire che è discontinua in $0$ perché $0 \notin \mathbb{R}^*$.
- **Esempi standard di punti di discontinuità (da ricordare per gli appelli):**
  - *Eliminabile:* $f(x) = \frac{\operatorname{sen} x}{x}$ per $x \neq 0$, $f(0) = 0$ (limite $1 \neq 0$).
  - *Prima specie (di salto):* $f(x) = \operatorname{sgn}(x)$ in $0$ (salto $2$), oppure $f(x) = \lfloor x \rfloor$ in ogni $k \in \mathbb{Z}$ (salto $1$).
  - *Seconda specie:* $f(x) = \operatorname{sen}(1/x)$ per $x \neq 0$ e $f(0) = 0$; $f(x) = e^{1/x}$ per $x \neq 0$ e $f(0) = 0$ ($\lim_{0^+} = +\infty$); funzione di Dirichlet (discontinua di seconda specie in ogni $x \in \mathbb{R}$).
- **Attenzione a $|f|$ continua $\not\Rightarrow f$ continua:** se $f$ è continua allora $|f|$ è continua, ma **non** vale il viceversa! Controesempio: $f(x) = 1$ per $x \ge 0$ e $f(x) = -1$ per $x < 0$ (ha $|f(x)| \equiv 1$ continua, ma $f$ è discontinua in $0$).

> [!tip] Focus Appelli
> Compare continuamente:
> - **Appello 01.09.2023 (`Domanda 1.1a`) e 05.07.2023 (`Domanda 1.1a`):** chiedono la definizione di continuità in $x_0$ (in particolare **con gli intorni**).
> - **Appello 12.06.2024 (`Domanda 1.4`):** chiede definizione di continuità in $x_0$ + classificazione completa dei punti di discontinuità con **esempi analitici** per ciascuna delle tre specie.
> - **Appelli 19.02.2024 A/B (`Esercizio 2.1` opzionale):** per una funzione a tratti definita anche in $0$ con $f(0) = a$, si ha discontinuità eliminabile in $0$ quando $\lim_{x \to 0^-} f(x) = \lim_{x \to 0^+} f(x) = \ell \in \mathbb{R}$ ma $a \neq \ell$!
> - **Appelli 07.02.2023 A/B e 02.07.2024 (`Domanda 1.3`/`1.4`):** se $f$ è derivabile in $x_0$, allora $f$ è continua in $x_0$, e per composizione di funzioni continue sia $|f|$ sia $\sqrt[3]{f}$ sono continue in $x_0$ (ma $|f|$ continua **non** implica $f$ continua!).
> - Inoltre, **Lista 2, Teorema 7** (continuità delle Lipschitziane) e **Teorema 8** (continuità delle composte) sono richiesti con dimostrazione.

---

## 18. Proprietà topologiche per successioni: caratterizzazione dei limiti, della continuità di funzioni e della chiusura di un insieme mediante successioni

**Riferimento:** Lezione 21, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 213–216).

### Definizione / Enunciato formale

**Caratterizzazione dei limiti mediante successioni — Teorema Ponte (Teorema 2.1, Lez. 21).** Sia $f : A \to \mathbb{R}$, $\ell \in \overline{\mathbb{R}}$ e $x_0 \in \overline{\mathbb{R}}$ punto di accumulazione per $A$. Sono equivalenti:
1. $\displaystyle \lim_{x \to x_0} f(x) = \ell$;
2. per ogni successione $(a_n)_{n \in \mathbb{N}}$ di punti di $A_{x_0} = A \setminus \{x_0\}$ si ha:
$$
\lim_{n \to +\infty} a_n = x_0 \implies \lim_{n \to +\infty} f(a_n) = \ell.
$$

**Caratterizzazione della continuità mediante successioni (Teorema 2.2, Lez. 21).** Sia $f : A \to \mathbb{R}$ e $x_0 \in A$. Sono equivalenti:
1. $f$ è continua in $x_0$;
2. per ogni successione $(a_n)_{n \in \mathbb{N}}$ di punti di $A$ si ha:
$$
\lim_{n \to +\infty} a_n = x_0 \implies \lim_{n \to +\infty} f(a_n) = f(x_0).
$$

**Caratterizzazione della chiusura e degli insiemi chiusi mediante successioni (Proposizioni 2.3 e 2.4, Lez. 21).** Sia $A \subset \mathbb{R}$ e $x \in \mathbb{R}$.
- **Chiusura (Proposizione 2.3):**
$$
x \in \overline{A} \iff \exists (a_n)_{n \in \mathbb{N}} \text{ successione di elementi di } A \text{ tale che } \lim_{n \to +\infty} a_n = x.
$$
- **Insiemi chiusi (Proposizione 2.4):** Sono equivalenti:
  1. $A$ è chiuso ($A = \overline{A}$);
  2. il limite (finito) di ogni successione convergente di elementi di $A$ appartiene ad $A$:
$$
\forall (a_n)_{n \in \mathbb{N}} \in A^{\mathbb{N}},\ \forall x \in \mathbb{R} : a_n \to x \implies x \in A.
$$

### Proprietà e osservazioni essenziali
- **Differenza cruciale tra Teorema 2.1 e Teorema 2.2:** nella caratterizzazione del **limite**, la successione $(a_n)$ deve prendere valori in $A_{x_0} = A \setminus \{x_0\}$ (cioè $a_n \neq x_0$ per ogni $n$); nella caratterizzazione della **continuità**, $(a_n)$ prende valori in $A$ (può assumere anche il valore $x_0$).
- **Uso tipico della Proposizione 2.4:** se $a_n \in [c, d]$ per ogni $n$ e $a_n \to \ell \in \mathbb{R}$, poiché $[c, d]$ è chiuso, necessariamente $\ell \in [c, d]$.
- **Uso del Teorema Ponte in negativo:** per mostrare che $\lim_{x \to x_0} f(x)$ non esiste, basta esibire due successioni $(a_n), (b_n)$ in $A_{x_0}$ tendenti entrambe a $x_0$ tali che $\lim f(a_n) \neq \lim f(b_n)$.

> [!tip] Focus Appelli
> I Teoremi 2.1 e 2.2 costituiscono il **Teorema 9 della Lista 2** (con dimostrazione). La Proposizione 2.4 sulla chiusura viene usata dal docente nelle soluzioni dell'Appello 01.09.2023 (`Domanda 1.4a`, `Risposte Appelli Part 2`, p. 39) per giustificare che il limite della sottosuccessione estratta da una successione in $[0, 2]$ appartiene a $[0, 2]$ perché $[0, 2]$ è chiuso.

---

## 19. Significato e applicazione del teorema degli zeri e dei valori intermedi di Bolzano. Conseguenze dei teoremi di Bolzano

**Riferimento:** Lezione 21, Sezione 3 (`FdM Lessons 2025.pdf`, pp. 216–221) e Lezione 22, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 222–224).

### Definizione / Enunciato formale

**Teorema degli zeri di Bolzano (Teorema 3.1, Lez. 21).** Sia $I \subset \mathbb{R}$ un **intervallo**, $f : I \to \mathbb{R}$ **continua**, e siano $a, b \in I$ con $a < b$ tali che $f(a)f(b) < 0$ (cioè $f(a)$ e $f(b)$ hanno segno discorde). Allora esiste $x_0 \in ]a, b[$ tale che $f(x_0) = 0$. *(Equivalentemente: $f : [a, b] \to \mathbb{R}$ continua con $f(a)f(b) < 0 \implies \exists x_0 \in ]a, b[ \text{ t.c. } f(x_0) = 0$.)*

**Teorema dei valori intermedi di Bolzano — 1ª forma (Teorema 3.6, Lez. 21).** Sia $f : I \to \mathbb{R}$ **continua** definita in un **intervallo** $I \subset \mathbb{R}$ (qualunque: chiuso, aperto, semiaperto, limitato o illimitato).
- Se $a, b \in I$ e $f(a) < f(b)$, allora $[f(a), f(b)] \subset f(I)$ (cioè $f$ assume tutti i valori compresi tra $f(a)$ e $f(b)$).
- Inoltre, posti $m = \inf_I f \in [-\infty, +\infty[$ e $M = \sup_I f \in ]-\infty, +\infty]$, risulta $]m, M[ \subset f(I)$, ossia:
$$
\forall y \in ]m, M[\ \exists x \in I \text{ tale che } f(x) = y.
$$

**Teorema dei valori intermedi di Bolzano — 2ª forma (Teorema 3.8, Lez. 21).** Sia $f : I \to \mathbb{R}$ **continua** su un **intervallo** $I \subset \mathbb{R}$. Allora l'immagine $f(I)$ è un **intervallo** (di estremi $\inf_I f$ e $\sup_I f$). In particolare, se $I = [a, b]$ è chiuso e limitato, combinando con Weierstrass si ottiene $f([a, b]) = [\min_{[a,b]} f, \max_{[a,b]} f]$ (Osservazione 2.8, Lez. 22).

**Conseguenze dei teoremi di Bolzano:**
1. **Esistenza della radice $n$-esima (Corollario 3.9, Lez. 21):** $\forall n \in \mathbb{N}^*,\, \forall y \in \mathbb{R}_+\ \exists !\, x \in \mathbb{R}_+ \text{ t.c. } x^n = y$.
2. **Teorema del punto fisso (Teorema 1.1, Lez. 22):** Se $g : [a, b] \to [a, b]$ è continua, allora esiste $x_0 \in [a, b]$ tale che $g(x_0) = x_0$.
3. **Caratterizzazione dell'iniettività su un intervallo (Teorema 1.2, Lez. 22):** Sia $I \subset \mathbb{R}$ un intervallo e $f : I \to \mathbb{R}$ continua. Allora:
$$
f \text{ è iniettiva} \iff f \text{ è strettamente monotona.}
$$
4. **Continuità della funzione inversa (Teorema 1.4, Lez. 22):** Sia $f : I \to \mathbb{R}$ continua e iniettiva definita in un intervallo $I \subset \mathbb{R}$. Allora la funzione inversa $f^{-1} : f(I) \to \mathbb{R}$ è **continua**.

### Proprietà e osservazioni essenziali
- **Necessità delle ipotesi del Teorema degli zeri (Osservazione 3.3, Lez. 21):**
  1. *Continuità necessaria:* $f : [-1, 1] \to \mathbb{R}$, $f(x) = \operatorname{sgn}(x) + \frac{1}{2}$ ha $f(-1) = -1/2 < 0$, $f(1) = 3/2 > 0$, ma $f(x) \neq 0\ \forall x \in [-1, 1]$.
  2. *Dominio intervallo necessario:* $f : [-1, -0.1] \cup [0.1, 1] \to \mathbb{R}$, $f(x) = x^3$ è continua, cambia segno, ma non si annulla nel dominio.
  3. *Completezza di $\mathbb{R}$ necessaria:* $f : [0, 2] \cap \mathbb{Q} \to \mathbb{Q}$, $f(x) = x^2 - 2$ è continua e cambia segno, ma non ha zeri in $\mathbb{Q}$.
- **Stima dell'errore nel metodo di bisezione (Osservazione 3.2, Lez. 21):** dopo $n$ suddivisioni di $[a, b]$, gli estremi $a_n, b_n$ approssimano lo zero $x_0$ con errore $b_n - x_0,\ x_0 - a_n \le \dfrac{b - a}{2^n}$. Per garantire errore $< \varepsilon$ servono $n = \lfloor \log_2((b-a)/\varepsilon) \rfloor + 1$ suddivisioni (con il punto medio $c_n = (a_n+b_n)/2$ l'errore è $\le (b-a)/2^{n+1}$).
- **Necessità delle ipotesi nelle conseguenze:** se $f$ non è continua, iniettiva $\not\Rightarrow$ strettamente monotona (Osservazione 1.3, Lez. 22); se il dominio non è un intervallo, l'inversa di una funzione continua e iniettiva può essere discontinua (Osservazione 1.5, Lez. 22).
- **Unicità dello zero:** il Teorema degli zeri garantisce solo l'*esistenza* di almeno uno zero; per l'*unicità* occorre verificare la **stretta monotonia** di $f$.

> [!tip] Focus Appelli
> Argomento centralissimo (**Lista 1, Teoremi 6 e 7**; **Lista 2, Teorema 6**; Appelli 18.01.2023 A/B, 05.07.2023, 03.11.2023, 22.01.2024 A, 12.06.2024, 17.07.2025, 29.10.2025, 19.02.2026).
> - **Schema d'oro per le domande a risposta multipla (`Risposte Appelli`, 18.01.2023 A/B):** Sia $f : [0, +\infty[ \to \mathbb{R}$ continua.
>   - Se $f(0) = -2$ e $\sup f = 1$: poiché $\sup f = 1 > 0$, per la 2ª proprietà dell'estremo superiore $\exists b \in ]0, +\infty[$ t.c. $f(b) > 0$; per Bolzano su $[0, b]$, $\exists c \in ]0, b[$ t.c. $f(c) = 0$. (Stesso ragionamento per $f(0) = 2$ e $\inf f = -1$ nell'Appello 19.02.2026!)
>   - **Attenzione agli estremi $\inf f$ e $\sup f$:** se $f(0) = -1$ e $\sup f = 0$, oppure $\inf f = 0$ e $\sup f = 1$, **non** è garantito uno zero, perché $0$ è estremo dell'intervallo immagine $]\inf f, \sup f[$ e può non essere mai assunto (es. $f(x) = -e^{-x}$ ha $f(0) = -1, \sup f = 0$ ma nessun zero!).
>   - Analogamente, se $f(0) = 2$ e $\inf f = -1$ (Appello 18.01.2023 B): è **certamente** assunto ogni valore strettamente compreso tra $-1$ e $2$ (es. $f(x) = 1$), mentre **non** è garantito che siano assunti $-1$ (estremo inferiore), $2$ in $]0, +\infty[$ (potrebbe essere assunto solo in $0$), né uno zero in $]1, +\infty[$ (lo zero potrebbe stare in $]0, 1[$).
> - **Bisezioni (Appello 17.07.2025):** per $[0, 1]$ ed errore $< 8^{-6} = 2^{-18}$, imporre $\frac{1 - 0}{2^n} < 2^{-18} \iff n > 18$, quindi $n = 19$ suddivisioni.

---

## 20. Insiemi compatti. Teorema di Bolzano-Weierstrass sulle successioni limitate e teorema di Heine-Borel

**Riferimento:** Lezione 22, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 224–227).

### Definizione / Enunciato formale

**Teorema di Bolzano–Weierstrass (Teorema 2.1, Lez. 22).** Da ogni successione numerica **limitata** $(a_n)_{n \in \mathbb{N}}$ si può estrarre una **sottosuccessione convergente** (in $\mathbb{R}$).

**Insieme compatto per successioni (Definizione 2.2, Lez. 22).** Un insieme **non vuoto** $A \subset \mathbb{R}$ si dice **compatto** (o *compatto per successioni*) se da ogni successione $(a_n)_{n \in \mathbb{N}}$ di elementi di $A$ si può estrarre una sottosuccessione $(a_{n_k})_{k \in \mathbb{N}}$ convergente ad un punto **di $A$** (cioè $\exists x_0 \in A$ tale che $\lim_{k \to +\infty} a_{n_k} = x_0$).

**Teorema di Heine–Borel (Teorema 2.3, Lez. 22).** Sia $A \subset \mathbb{R}$ (non vuoto). Sono equivalenti:
1. $A$ è **compatto**;
2. $A$ è **chiuso e limitato**.

### Proprietà e osservazioni essenziali
- **Esempi di insiemi compatti:**
  - Ogni intervallo chiuso e limitato $[a, b]$ ($a, b \in \mathbb{R}, a \le b$).
  - **Compatti che NON sono intervalli:** ogni insieme finito non vuoto (es. $\{0, 1\}$); unioni finite di intervalli chiusi e limitati disgiunti (es. $[0, 1] \cup [2, 3]$); l'insieme $A = \{0\} \cup \{1/n \mid n \in \mathbb{N}^*\}$ (chiuso perché contiene il suo unico punto di accumulazione $0$, e limitato in $[0, 1]$).
- **Esempi di insiemi NON compatti:** $]0, 1]$ (limitato ma non chiuso: $a_n = 1/n \to 0 \notin ]0, 1]$); $[0, +\infty[$ (chiuso ma non limitato: $a_n = n$ non ha estratte convergenti); $\{1/n \mid n \in \mathbb{N}^*\}$ (limitato ma non chiuso perché manca $0$).
- **Proposizione 3.1 (Lez. 22):** ogni insieme chiuso e limitato (quindi compatto) non vuoto di $\mathbb{R}$ è dotato di massimo e minimo (poiché $\sup A, \inf A \in \overline{A} = A$).
- **Immagine continua di un compatto (Teorema 3.2, Lez. 22 — Weierstrass 2ª forma):** se $A \subset \mathbb{R}$ è compatto e $f : A \to \mathbb{R}$ è continua, allora $f(A)$ è compatto.

> [!tip] Focus Appelli
> La definizione di insieme compatto è chiesta spessissimo prima del Teorema di Weierstrass (Appelli 22.01.2024 B, 04.11.2024, 13.02.2025, 19.01.2026).
> - **Dettaglio da 30 e lode:** Nella definizione di insieme compatto scrivere la **definizione per successioni** (da ogni successione in $A$ si può estrarre una sottosuccessione convergente a un punto **di $A$** — mai dimenticare "di $A$"!), e poi citare **Heine–Borel** (in $\mathbb{R}$, compatto $\iff$ chiuso e limitato).
> - **Domanda ricorrente (13.02.2025 e 19.01.2026):** *Fornire un esempio di insieme compatto che non sia un intervallo.* Esempi perfetti e immediati da giustificare con Heine–Borel: $[0, 1] \cup [2, 3]$ oppure $\{0, 1\}$ oppure $\{0\} \cup \{1/n \mid n \in \mathbb{N}^*\}$.
> - **Appello 01.09.2023 (`Domanda 1.4a`):** se $\forall n \in \mathbb{N} : 0 \le a_n \le 2$, allora esiste certamente una sottosuccessione convergente ad un punto $\ell \in [0, 2]$ (per compattezza di $[0, 2]$ via Heine–Borel, oppure Bolzano–Weierstrass + chiusura di $[0, 2]$).

---

## 21. Massimo e minimo e punti di massimo e punti di minimo di una funzione

**Riferimento:** Lezione 22, Sezione 2, Definizione 2.4 e Teorema 2.5 (`FdM Lessons 2025.pdf`, pp. 227–230; cfr. anche Lezione 10, Definizione 3.8).

### Definizione / Enunciato formale

**Massimo, minimo e punti di massimo/minimo (Definizione 2.4, Lez. 22).** Sia $f : A \subset \mathbb{R} \to \mathbb{R}$ ($A \neq \emptyset$).
- Si dice che $f$ **ammette massimo** (risp. **minimo**) in $A$ se l'insieme immagine $f(A)$ è dotato di massimo (risp. minimo), indicato con:
$$
\max_A f = \max_{x \in A} f(x) \qquad \left(\text{risp. } \min_A f = \min_{x \in A} f(x)\right).
$$
- Un punto $x_0 \in A$ si dice **punto di massimo assoluto (o globale)** per $f$ se $f(x_0) = \max_A f$, cioè:
$$
x_0 \in A \qquad \text{e} \qquad \forall x \in A : f(x) \le f(x_0).
$$
- Un punto $x_0 \in A$ si dice **punto di minimo assoluto (o globale)** per $f$ se $f(x_0) = \min_A f$, cioè:
$$
x_0 \in A \qquad \text{e} \qquad \forall x \in A : f(x_0) \le f(x).
$$

**Teorema di Weierstrass (Teorema 2.5, Lez. 22).** Sia $A \subset \mathbb{R}$ un insieme **compatto** (cioè non vuoto, chiuso e limitato) e sia $f : A \to \mathbb{R}$ una funzione **continua**. Allora $f$ ammette minimo e massimo assoluti in $A$ (ossia esistono $x_1, x_2 \in A$ tali che $\forall x \in A : f(x_1) \le f(x) \le f(x_2)$). In particolare $f$ è limitata.

### Proprietà e osservazioni essenziali
- **Necessità delle ipotesi del Teorema di Weierstrass (Osservazione 2.7, Lez. 22):** tutte e tre le condizioni ($A$ chiuso, $A$ limitato, $f$ continua) sono necessarie:
  - *$A$ non chiuso:* $f : ]0, 1] \to \mathbb{R}$, $f(x) = x^2$ (continua su insieme limitato non chiuso, non ha minimo).
  - *$A$ non limitato:* $f : [0, +\infty[ \to \mathbb{R}$, $f(x) = e^{-x}$ (continua su insieme chiuso non limitato, non ha minimo).
  - *$f$ non continua:* $f : [0, 1] \to \mathbb{R}$ con $f(x) = x^2$ se $x > 0$ e $f(0) = 1$ (su compatto, discontinua in $0$, non ha minimo).
- **Estensioni pratiche di Weierstrass a domini non compatti (richieste negli appelli!):**
  - *Prolungamento continuo su un compatto:* se $f : ]0, 1] \to \mathbb{R}$ è continua con $\lim_{x \to 0^+} f(x) = 0$ e assume valori negativi in $]0, 1[$ (es. $f(x) = x \log x$ oppure $f(x) = (x-1)e^{-1/x}$), prolungandola con $\bar{f}(0) = 0$ su $[0, 1]$ si applica Weierstrass a $\bar{f}$; poiché $\min_{[0,1]} \bar{f} < 0 = \bar{f}(0)$, il punto di minimo cade in $]0, 1[$ ed è quindi minimo assoluto di $f$!
  - *Funzione continua e coerciva su $\mathbb{R}$:* se $f : \mathbb{R} \to \mathbb{R}$ è continua e $\lim_{x \to \pm\infty} f(x) = +\infty$, fissato $f(0)$, per definizione di limite esiste $M > 0$ tale che $f(x) > f(0)$ per $|x| > M$; applicando Weierstrass a $f|_{[-M, M]}$ si trova un minimo $x_0 \in [-M, M]$ con $f(x_0) \le f(0) < f(x)$ per ogni $|x| > M$, dunque $x_0$ è minimo assoluto su tutto $\mathbb{R}$.

> [!tip] Focus Appelli
> Il Teorema di Weierstrass con la necessità delle ipotesi è il **Teorema 8 della Lista 1** (richiesto negli Appelli 12.06.2023, 22.01.2024 B, 04.11.2024, 13.02.2025, 19.01.2026). Le tre applicazioni opzionali appena illustrate ($x \log x$ su $]0, 1]$, $(x-1)e^{-1/x}$ su $]0, 1]$, e $f : \mathbb{R} \to \mathbb{R}$ continua coerciva) sono state chieste esattamente in questi appelli come domande bonus da 2–4 punti!

---

## 22. Successioni definite per ricorrenza

**Riferimento:** Lezione 23, Sezioni 2–5 (`FdM Lessons 2025.pdf`, pp. 233–239; cfr. anche Principio di definizione per ricorrenza, Teorema 2.4, Lez. 7).

### Definizione / Enunciato formale

**Iterazione di Picard / definizione per ricorrenza (Sezione 2, Lez. 23).** Sia $A \subset \mathbb{R}$, $f : A \to A$ e $x_0 \in A$. Per il principio di definizione per ricorrenza esiste un'unica successione $(a_n)_{n \in \mathbb{N}}$ di elementi di $A$ tale che:
$$
\begin{cases}
a_0 = x_0, \\
a_{n+1} = f(a_n) & \forall n \in \mathbb{N}.
\end{cases}
$$
In termini dell'iterata $n$-esima $f^{(n)} = \underbrace{f \circ f \circ \dots \circ f}_{n \text{ volte}}$ (con $f^{(0)} = i_A$), si ha $a_n = f^{(n)}(x_0)$. Un punto $\bar{x} \in A$ tale che $f(\bar{x}) = \bar{x}$ si chiama **punto fisso** (o *punto di equilibrio*) di $f$ (se $x_0 = \bar{x}$, la successione è costante $a_n = \bar{x}$).

**Condizione necessaria sul limite (Proposizione 2.1, Lez. 23).** Sia $A \subset \mathbb{R}$, $f : A \to A$ **continua** su $A$, e $(a_n)_{n \in \mathbb{N}}$ definita da $a_0 = x_0$, $a_{n+1} = f(a_n)$. Se $\displaystyle \lim_{n \to +\infty} a_n = \bar{x} \in A$, allora $\bar{x}$ è un **punto fisso** di $f$, ossia $f(\bar{x}) = \bar{x}$.

### Proprietà e osservazioni essenziali
- **Attenzione:** la Proposizione 2.1 afferma che *se* $(a_n)$ converge a $\bar{x} \in A$, *allora* $\bar{x}$ risolve $f(\bar{x}) = \bar{x}$, ma **non** garantisce di per sé la convergenza! Prima di passare al limite nella ricorrenza occorre dimostrare che il limite esiste (ad esempio provando monotonia + limitatezza, oppure una stima contrattiva $|a_{n+1} - \bar{x}| \le q |a_n - \bar{x}|$ con $0 < q < 1$).
- **Tre esempi canonici del corso (Sezioni 3–5, Lez. 23):**
  1. **Metodo di Erone** per $\sqrt{b}$ ($b > 0$): $a_0 > 0$, $a_{n+1} = \frac{1}{2}\big(a_n + \frac{b}{a_n}\big)$, con $f(x) = \frac{1}{2}(x + b/x)$ su $\mathbb{R}_+^*$. Unico punto fisso $\sqrt{b}$; $\forall n \ge 1 : a_n \ge \sqrt{b}$, $a_{n+1} - \sqrt{b} \le \frac{1}{2}(a_n - \sqrt{b})$ e quindi $0 \le a_n - \sqrt{b} \le \frac{1}{2^n}\frac{(a_0 - \sqrt{b})^2}{a_0} \to 0$.
  2. **Modello logistico:** $a_{n+1} = r a_n (1 - a_n)$ con $r \in ]0, 4]$ e $x_0 \in [0, 1]$. Punti fissi: $\lambda_1 = 0$ per $r \le 1$; $\lambda_1 = 0$ e $\lambda_2 = 1 - 1/r$ per $r > 1$. Per $0 < r \le 1$, $a_n \to 0$; per $1 < r \le 3$ e $x_0 \in ]0, 1[$, $a_n \to 1 - 1/r$; per $r > 3$ compaiono biforcazioni (cicli di periodo $2, 4, 8, \dots$) fino al regime caotico per $r_\infty < r \le 4$.
  3. **Successione di Fibonacci:** $a_0 = 1, a_1 = 1, a_{n+2} = a_{n+1} + a_n$. I rapporti $x_n = \frac{a_{n+1}}{a_n}$ soddisfano $x_0 = 1$, $x_{n+1} = 1 + \frac{1}{x_n}$ su $[1, +\infty[$ e convergono alla **sezione aurea** $\bar{x} = \frac{1 + \sqrt{5}}{2}$ (con $|x_n - \bar{x}| \le (1/\bar{x})^{n+1} \to 0$).
- **Criterio di Cauchy (Sezione 1, Lez. 23):** $(a_n)_{n \in \mathbb{N}}$ è **di Cauchy** se $\forall \varepsilon > 0\ \exists \nu \in \mathbb{N}$ t.c. $\forall n, m > \nu : |a_n - a_m| < \varepsilon$. In $\mathbb{R}$, una successione è convergente $\iff$ è di Cauchy (Teorema 1.3, Lez. 23).

---

## 23. Convergenza, divergenza e regolarità di serie numeriche. Condizione necessaria per la convergenza di una serie e controesempi. Serie resto di ordine $m$, stabilità del carattere di una serie, proprietà associativa delle serie regolari

**Riferimento:** Lezione 24, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 242–248) e Lezione 25, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 249–250). ^def-23

### Definizione / Enunciato formale

**Serie numerica, somme parziali e carattere (Definizione 2.2, Lez. 24).** Data una successione reale $(a_n)_{n \in \mathbb{N}}$, si definisce la successione delle **somme parziali** $(s_n)_{n \in \mathbb{N}}$ come:
$$
\forall n \in \mathbb{N} : s_n = \sum_{k=0}^{n} a_k = a_0 + a_1 + \dots + a_n.
$$
Si chiama **serie numerica** la coppia $\big((a_n)_{n \in \mathbb{N}}, (s_n)_{n \in \mathbb{N}}\big)$, denotata con $\displaystyle \sum_{n=0}^{+\infty} a_n$ (o $\sum a_n$).
- La serie si dice **convergente**, **divergente positivamente**, **divergente negativamente**, **regolare** o **irregolare** (o *indeterminata*) se tale è la successione $(s_n)_{n \in \mathbb{N}}$ delle sue somme parziali.
- Se la serie è regolare, il limite $\displaystyle s = \lim_{n \to +\infty} s_n \in \overline{\mathbb{R}}$ si chiama **somma della serie** e si scrive $\displaystyle \sum_{n=0}^{+\infty} a_n = s$.
- **Linearità (Proposizione 2.7, Lez. 24):** se $\sum a_n$ e $\sum b_n$ sono convergenti e $\lambda \in \mathbb{R}$, allora $\sum (a_n + b_n)$ e $\sum \lambda a_n$ sono convergenti e $\sum (a_n + b_n) = \sum a_n + \sum b_n$, $\sum \lambda a_n = \lambda \sum a_n$.

**Condizione necessaria per la convergenza (Teorema 2.8, Lez. 24).**
$$
\sum_{n=0}^{+\infty} a_n \text{ è convergente} \implies \lim_{n \to +\infty} a_n = 0.
$$
**Controesempi al viceversa (Osservazione 2.10, Lez. 24 e Esempio 2.4, Lez. 25):** la condizione $a_n \to 0$ **non** è sufficiente per la convergenza:
- $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{\sqrt{n}}$ ha $a_n = \frac{1}{\sqrt{n}} \to 0$, ma $s_n = \sum_{k=1}^n \frac{1}{\sqrt{k}} \ge \frac{n}{\sqrt{n}} = \sqrt{n} \to +\infty$ (diverge);
- la **serie armonica** $\displaystyle \sum_{n=1}^{+\infty} \frac{1}{n}$ ha $\frac{1}{n} \to 0$, ma diverge positivamente.

**Serie resto di ordine $m$ (Proposizione 2.11, Lez. 24).** Dato $m \in \mathbb{N}$, la serie $\displaystyle \sum_{n=m+1}^{+\infty} a_n$ si chiama **serie resto** (o *coda*) **di ordine $m$** di $\sum_{n=0}^{+\infty} a_n$.
- $\sum_{n=0}^{+\infty} a_n$ e $\sum_{n=m+1}^{+\infty} a_n$ hanno **lo stesso carattere**.
- Se regolari, detta $R_m = \sum_{n=m+1}^{+\infty} a_n$ la somma della coda (*resto di ordine $m$*), vale:
$$
\sum_{n=0}^{+\infty} a_n = \sum_{k=0}^{m} a_k + R_m.
$$
- Se $\sum_{n=0}^{+\infty} a_n$ è convergente, allora $\displaystyle \lim_{m \to +\infty} R_m = 0$.

**Stabilità del carattere (Proposizione 2.12, Lez. 24).** Il carattere di una serie **non** si altera se si modifica (o si aggiunge/rimuove) un numero finito di termini della serie (la somma invece può cambiare!).

**Proprietà associativa per le serie regolari (Teorema 1.1, Lez. 25).** Sia $\sum_{n=0}^{+\infty} a_n$ una serie **regolare** e sia $(n_k)_{k \in \mathbb{N}}$ una successione strettamente crescente di numeri naturali con $n_0 = 0$. Posto $\displaystyle b_k = \sum_{i=n_k}^{n_{k+1}-1} a_i$, allora anche la serie $\sum_{k=0}^{+\infty} b_k$ è regolare e ha la **stessa somma**: $\displaystyle \sum_{k=0}^{+\infty} b_k = \sum_{n=0}^{+\infty} a_n$.

### Proprietà e osservazioni essenziali
- **Necessità della regolarità nella proprietà associativa:** per una serie *irregolare*, raggruppare i termini può produrre somme diverse! Esempio classico: $\sum_{n=0}^{+\infty} (-1)^n$ è irregolare ($s_n = 1, 0, 1, 0, \dots$), ma $(1-1)+(1-1)+\dots = 0$ mentre $1+(-1+1)+(-1+1)+\dots = 1$.
- **Serie notevoli calcolabili direttamente (Esempi 2.5–2.6, Lez. 24):**
  - *Telescopica* $\sum_{n=0}^{+\infty} (b_n - b_{n+1})$: $s_n = b_0 - b_{n+1}$, quindi converge se e solo se $(b_n)$ converge, con somma $b_0 - \lim b_n$. Caso particolare: **serie di Mengoli** $\sum_{n=1}^{+\infty} \frac{1}{n(n+1)} = 1$.
  - *Serie geometrica* $\sum_{n=0}^{+\infty} q^n$ ($q \in \mathbb{R}$): converge a $\frac{1}{1-q}$ se $|q| < 1$, diverge a $+\infty$ se $q \ge 1$, è indeterminata se $q \le -1$.

> [!tip] Focus Appelli
> La definizione di serie convergente è tra le domande più frequenti (Appelli 18.01.2023 A/B, 22.01.2024 A/B, 23.01.2025 B, 08.04.2025), e i risultati su Mengoli/telescopiche, serie geometrica e condizione necessaria con controesempio sono i **Teoremi 9, 10 e 11 della Lista 1**.
> - **Uso della condizione necessaria negli appelli:**
>   - Appello 13.09.2024 (`Domanda 1.2c`): $\sum_{n=0}^{+\infty} \operatorname{sen}(n)$ **non** converge perché $\operatorname{sen}(n) \not\to 0$.
>   - Appello 17.07.2025 (`Domanda 1.2c`): $\sum_{n=0}^{+\infty} (-1)^n \frac{n+1}{2n+1}$ **non** converge perché $\left|(-1)^n \frac{n+1}{2n+1}\right| \to \frac{1}{2} \neq 0$, quindi $a_n \not\to 0$.
> - **Standard da 30 e lode:** scrivere esplicitamente la successione delle somme parziali $s_n = \sum_{k=0}^{n} a_k$ (non omettere l'indice muto $k$!).

---

## 24. Serie a termini positivi: criteri del confronto e confronto asintotico; criteri del rapporto e della radice; criterio di condensazione di Cauchy. Carattere della serie armonica generalizzata

**Riferimento:** Lezione 25, Sezioni 2–3 (`FdM Lessons 2025.pdf`, pp. 250–257) e Lezione 26, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 258–264).

### Definizione / Enunciato formale

**Serie a termini positivi e regolarità (Definizione 2.1 e Teorema 2.2, Lez. 25).** Una serie $\sum_{n=0}^{+\infty} a_n$ si dice **a termini positivi** se $\forall n \in \mathbb{N} : a_n \ge 0$. Ogni serie a termini positivi è **sempre regolare** (non può mai essere indeterminata né divergere a $-\infty$) e $\sum_{n=0}^{+\infty} a_n \in [0, +\infty]$: o converge oppure diverge a $+\infty$.

**1. Criterio del confronto (Teorema 3.1 e Osservazione 3.2, Lez. 25).** Siano $\sum a_n$ e $\sum b_n$ due serie a termini positivi tali che $0 \le a_n \le b_n$ per ogni $n \in \mathbb{N}$ (oppure definitivamente per $n > \nu$). Allora $\sum_{n=0}^{+\infty} a_n \le \sum_{n=0}^{+\infty} b_n$ (se vale $\forall n$), e in ogni caso:
- $\sum b_n$ convergente $\implies \sum a_n$ convergente;
- $\sum a_n$ divergente $\implies \sum b_n$ divergente.

**2. Criterio del confronto asintotico (Teorema 3.5 e Osservazione 3.6, Lez. 25).** Siano $\sum a_n$ e $\sum b_n$ due serie a termini **strettamente positivi** ($a_n > 0, b_n > 0$ definitivamente) e supponiamo che $\displaystyle \lim_{n \to +\infty} \frac{a_n}{b_n} = \ell \in [0, +\infty]$. Allora:
1. se $\ell \in \mathbb{R}_+^*$ (cioè $a_n \asymp b_n$, in particolare $a_n \sim b_n$), le due serie hanno **lo stesso carattere**;
2. se $\ell = 0$ (cioè $a_n \ll b_n$): $\sum b_n$ convergente $\implies \sum a_n$ convergente (e $\sum a_n$ divergente $\implies \sum b_n$ divergente);
3. se $\ell = +\infty$ (cioè $b_n \ll a_n$): $\sum a_n$ convergente $\implies \sum b_n$ convergente (e $\sum b_n$ divergente $\implies \sum a_n$ divergente).

**3. Criterio della radice (Teorema 3.8, Lez. 25).** Sia $\sum a_n$ una serie a termini positivi ($a_n \ge 0$) e supponiamo che $\displaystyle \lim_{n \to +\infty} \sqrt[n]{a_n} = \ell \in [0, +\infty]$. Allora:
1. se $\ell < 1$, la serie **converge**;
2. se $\ell > 1$, la serie **diverge** (positivamente);
3. se $\ell = 1$, il criterio è **inconclusivo** (la serie può convergere o divergere).

**4. Criterio del rapporto (Teorema 3.9, Lez. 25).** Sia $\sum a_n$ una serie a termini (strettamente) positivi e supponiamo che $\displaystyle \lim_{n \to +\infty} \frac{a_{n+1}}{a_n} = \ell \in [0, +\infty]$. Allora:
1. se $\ell < 1$, la serie **converge**;
2. se $\ell > 1$, la serie **diverge** (positivamente);
3. se $\ell = 1$, il criterio è **inconclusivo** (la serie può convergere o divergere).

**5. Criterio di condensazione di Cauchy (Teorema 2.1, Lez. 26).** Sia $(a_n)_{n \in \mathbb{N}^*}$ una successione **positiva** ($a_n \ge 0$) e **decrescente** ($a_{n+1} \le a_n$). Allora la serie $\displaystyle \sum_{n=1}^{+\infty} a_n$ e la sua **serie condensata** $\displaystyle \sum_{n=0}^{+\infty} 2^n a_{2^n}$ hanno **lo stesso carattere**, e vale la doppia stima:
$$
\frac{1}{2} \sum_{n=0}^{+\infty} 2^n a_{2^n} \le \sum_{n=1}^{+\infty} a_n \le \sum_{n=0}^{+\infty} 2^n a_{2^n}.
$$

**Carattere della serie armonica generalizzata (Sezione 1 e Esempio 2.2, Lez. 26).** Per $p > 0$ (e più in generale $p \in \mathbb{R}$):
$$
\sum_{n=1}^{+\infty} \frac{1}{n^p} \quad \text{è} \quad
\begin{cases}
\text{convergente} & \text{se } p > 1, \\
\text{divergente positivamente} & \text{se } p \le 1.
\end{cases}
$$
**Estensione logaritmica (Esempio 2.2(iii), Lez. 26):** per $p, q \ge 0$, la serie $\displaystyle \sum_{n=2}^{+\infty} \frac{1}{n^p (\log n)^q}$ converge $\iff (p > 1) \lor (p = 1 \land q > 1)$.

### Proprietà e osservazioni essenziali
- **Controesempi per $\ell = 1$ nei criteri della radice e del rapporto:** le due serie $\sum_{n=1}^{+\infty} \frac{1}{n}$ (divergente) e $\sum_{n=1}^{+\infty} \frac{1}{n^2}$ (convergente) danno entrambe $\ell = 1$ sia col criterio del rapporto sia col criterio della radice (infatti $\sqrt[n]{1/n} = e^{-\frac{\log n}{n}} \to 1$ e $\sqrt[n]{1/n^2} = e^{-\frac{2\log n}{n}} \to 1$).
- **Rapporto vs Radice (Teorema di Cesàro, Lez. 19 Sez. 3 e Lez. 26 Sez. 4):** se $a_{n+1}/a_n \to \ell$, allora anche $\sqrt[n]{a_n} \to \ell$. Dunque se il criterio del rapporto dà $\ell = 1$, è inutile provare il criterio della radice!
- **Ipotesi critica del Criterio di condensazione di Cauchy:** la successione $(a_n)$ deve essere **positiva e decrescente** (non basta positiva!).

> [!tip] Focus Appelli
> **Lista 1, Teorema 12** (regolarità serie positive) e **Lista 2, Teoremi 10 e 11** (convergenza di $\sum 1/n!$, $\sum 1/n^2$ e criteri della radice e del rapporto).
> - **Appelli 22.01.2024 A/B e 02.09.2025 (`Domanda 1.2`):** chiedono l'enunciato e la dimostrazione del **criterio della radice** + la domanda opzionale sugli esempi di non applicabilità ($\ell = 1$: $\sum 1/n$ e $\sum 1/n^2$, mostrando esplicitamente il calcolo $\sqrt[n]{1/n} = e^{-(\log n)/n} \to e^0 = 1$ come fatto dal docente in `Risposte Appelli`, Jan 22 2024 p. 5!).
> - **Negli `Esercizio 2.2` degli appelli:** verificare sempre che la serie sia **definitivamente a termini positivi** prima di applicare qualsiasi criterio per serie positive (es. Appello 22.01.2024 A/B chiede espressamente di trovare l'indice $n$ dopo il quale $n^3 - n - 8 > 0$ o $n^4 - n - 12 > 0$!).

---

## 25. Serie numeriche a segno alterno e criterio di Leibniz. Serie a termini di segno qualunque: serie assolutamente convergenti e disuguaglianza triangolare generalizzata

**Riferimento:** Lezione 27, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 273–278).

### Definizione / Enunciato formale

**Serie a segno alterno (Definizione 1.1, Lez. 27).** Data una successione $(a_n)_{n \in \mathbb{N}}$ a termini positivi ($a_n \ge 0$), si chiama **serie a segno alterno** (o *alternante*) una serie della forma:
$$
\sum_{n=0}^{+\infty} (-1)^n a_n \qquad \text{oppure} \qquad \sum_{n=0}^{+\infty} (-1)^{n+1} a_n.
$$

**Criterio di Leibniz (Teorema 1.4, Lez. 27).** Sia $(a_n)_{n \in \mathbb{N}}$ una successione a termini positivi ($a_n \ge 0$) tale che:
1. $\displaystyle \lim_{n \to +\infty} a_n = 0$;
2. $\forall n \in \mathbb{N} : a_{n+1} \le a_n$ (cioè $(a_n)_{n \in \mathbb{N}}$ è **decrescente**, almeno definitivamente).

Allora la serie $\displaystyle \sum_{n=0}^{+\infty} (-1)^n a_n$ è **convergente**. Inoltre, dette $(s_n)_{n \in \mathbb{N}}$ le sue somme parziali e $s \in \mathbb{R}$ la sua somma, vale l'incapsulamento $\forall n \in \mathbb{N} : s_{2n+1} \le s \le s_{2n}$ e la **stima dell'errore (resto)**:
$$
\forall n \in \mathbb{N} : |s - s_n| \le a_{n+1}.
$$

**Serie assolutamente convergente (Definizione 2.1, Lez. 27).** Una serie a termini di segno qualunque $\displaystyle \sum_{n=0}^{+\infty} a_n$ si dice **assolutamente convergente** se la serie dei valori assoluti $\displaystyle \sum_{n=0}^{+\infty} |a_n|$ è convergente.

**Teorema sulle serie assolutamente convergenti e disuguaglianza triangolare generalizzata (Teorema 2.2, Lez. 27).** Sia $\sum_{n=0}^{+\infty} a_n$ una serie numerica, e siano $a_n^+ = \max\{a_n, 0\}$ e $a_n^- = \max\{-a_n, 0\}$ le parti positive e negative dei suoi termini. Sono equivalenti:
1. $\displaystyle \sum_{n=0}^{+\infty} a_n$ è **assolutamente convergente**;
2. le serie $\displaystyle \sum_{n=0}^{+\infty} a_n^+$ e $\displaystyle \sum_{n=0}^{+\infty} a_n^-$ sono entrambe **convergenti**.

Inoltre, se vale (1) (e quindi (2)), allora $\displaystyle \sum_{n=0}^{+\infty} a_n$ è **convergente** (cioè *convergenza assoluta $\Rightarrow$ convergenza semplice*) e vale la **disuguaglianza triangolare generalizzata**:
$$
\left|\sum_{n=0}^{+\infty} a_n\right| \le \sum_{n=0}^{+\infty} |a_n|.
$$

### Proprietà e osservazioni essenziali
- **Convergenza semplice $\not\Rightarrow$ convergenza assoluta (Osservazione 2.3, Lez. 27):** controesempio canonico è la **serie armonica a segni alterni** $\displaystyle \sum_{n=1}^{+\infty} (-1)^n \frac{1}{n}$:
  - è **convergente** per il criterio di Leibniz ($a_n = 1/n \ge 0$, $1/n \to 0$, decrescente);
  - **non** è assolutamente convergente perché $\displaystyle \sum_{n=1}^{+\infty} \left|(-1)^n \frac{1}{n}\right| = \sum_{n=1}^{+\infty} \frac{1}{n} = +\infty$ (serie armonica divergente).
- **Necessità della decrescenza in Leibniz:** non basta $a_n \ge 0$ e $a_n \to 0$ affinché $\sum (-1)^n a_n$ converga; occorre verificare esplicitamente la monotonia decrescente (eventualmente definitiva).
- **Serie esponenziale (Esempio 2.4, Lez. 27):** per ogni $x \in \mathbb{R}$, la serie $\displaystyle \sum_{n=0}^{+\infty} \frac{x^n}{n!}$ è assolutamente convergente e ha somma $e^x$.

> [!tip] Focus Appelli
> Compare testualmente negli Appelli 18.01.2023 A/B e 08.04.2025 (`Domanda 1.4`: definizione di serie convergente, definizione di serie assolutamente convergente + esempio extra di serie convergente ma non assolutamente convergente $\to \sum_{n=1}^{+\infty} (-1)^n \frac{1}{n}$, citando esplicitamente il criterio di Leibniz per la convergenza e la divergenza della serie armonica per la non assoluta convergenza!). Inoltre il Teorema 2.2 della Lez. 27 è il **Teorema 12 della Lista 2** (con dimostrazione).

---

## 26. Definizione di derivata e esempi di calcolo diretto della derivata mediante il rapporto incrementale. Esempi di funzioni non derivabili in qualche punto. Significato geometrico della derivata e equazione della retta tangente ad un grafico. Regole di derivazione per somma e prodotto. Regole di derivazione per le funzioni composte e le funzioni inverse. Derivata destra e sinistra: punti angolosi e cuspidi

**Riferimento:** Lezione 28, Sezioni 2–3 (`FdM Lessons 2025.pdf`, pp. 292–299), Lezione 29, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 300–308) e Lezione 30, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 309–310).

### Definizione / Enunciato formale

**Rapporto incrementale e derivata (Definizione 2.1, Lez. 28).** Sia $A \subset \mathbb{R}$, $f : A \to \mathbb{R}$ e $x_0 \in A$ un **punto di accumulazione** per $A$.
- La funzione $A_{x_0} \to \mathbb{R}$, $x \mapsto \dfrac{f(x) - f(x_0)}{x - x_0}$ si chiama **rapporto incrementale** di $f$ relativo a $x_0$.
- $f$ si dice **derivabile in $x_0$** se esiste **finito** il limite:
$$
\lim_{x \to x_0} \frac{f(x) - f(x_0)}{x - x_0} = \ell \in \mathbb{R} \qquad \left(\text{equivalentemente } \lim_{h \to 0} \frac{f(x_0 + h) - f(x_0)}{h} = \ell \in \mathbb{R}\right).
$$
  Il limite $\ell$ si chiama **derivata** di $f$ in $x_0$ e si indica con $f'(x_0)$, $Df(x_0)$, $\frac{df}{dx}(x_0)$ o $\dot{f}(x_0)$.
- **Derivabilità $\Rightarrow$ continuità (Proposizione 2.6, Lez. 28):** se $f$ è derivabile in $x_0$, allora $f$ è continua in $x_0$. (Il viceversa è falso!)

**Significato geometrico e retta tangente (Osservazione 2.4, Lez. 28).** Il rapporto incrementale è il coefficiente angolare $\operatorname{tg}\alpha_h$ della retta secante passante per $P_0 = (x_0, f(x_0))$ e $Q_h = (x_0 + h, f(x_0 + h))$. Se $f$ è derivabile in $x_0$, al tendere di $h \to 0$ le secanti tendono alla **retta tangente** al grafico di $f$ nel punto $P_0$, di pendenza $f'(x_0) = \operatorname{tg}\alpha$ ed equazione:
$$
y = f(x_0) + f'(x_0)(x - x_0).
$$

**Esempi di calcolo diretto tramite rapporto incrementale (Esempio 2.5 e Sez. 3, Lez. 28):**
- $f(x) = c \implies \frac{c - c}{h} = 0 \implies Dc = 0$;
- $f(x) = ax + b \implies \frac{a(x+h) + b - (ax+b)}{h} = a \implies D(ax+b) = a$;
- $f(x) = x^2 \implies \frac{(x+h)^2 - x^2}{h} = 2x + h \xrightarrow{h \to 0} 2x$;
- $f(x) = x^3 \implies \frac{(x+h)^3 - x^3}{h} = 3x^2 + 3xh + h^2 \xrightarrow{h \to 0} 3x^2$;
- $f(x) = 1/x$ ($x \neq 0$) $\implies \frac{1}{h}\big(\frac{1}{x+h} - \frac{1}{x}\big) = -\frac{1}{x(x+h)} \xrightarrow{h \to 0} -\frac{1}{x^2}$;
- $f(x) = 1/x^2$ ($x \neq 0$) $\implies \frac{1}{h}\big(\frac{1}{(x+h)^2} - \frac{1}{x^2}\big) = -\frac{2x + h}{x^2(x+h)^2} \xrightarrow{h \to 0} -\frac{2}{x^3}$;
- $f(x) = \sqrt{x}$ ($x > 0$) $\implies \frac{\sqrt{x+h} - \sqrt{x}}{h} = \frac{1}{\sqrt{x+h} + \sqrt{x}} \xrightarrow{h \to 0} \frac{1}{2\sqrt{x}}$ (in $x = 0$ il limite vale $+\infty$, non derivabile).

**Esempi di funzioni continue ma non derivabili in qualche punto (Esempio 2.8, Lez. 28):**
- $f(x) = |x|$ in $x_0 = 0$: $\frac{|x|}{x} = \operatorname{sgn}(x)$ non ha limite per $x \to 0$ ($f'_-(0) = -1 \neq 1 = f'_+(0)$, punto angoloso).
- $f(x) = \sqrt{x}$ (su $\mathbb{R}_+$) in $x_0 = 0$: $\frac{\sqrt{x}}{x} = \frac{1}{\sqrt{x}} \xrightarrow{x \to 0^+} +\infty$.
- $f(x) = \sqrt[3]{x}$ (su $\mathbb{R}$) in $x_0 = 0$: $\frac{\sqrt[3]{x}}{x} = \frac{1}{\sqrt[3]{x^2}} \xrightarrow{x \to 0} +\infty$ (tangente verticale / flesso a tangente verticale).
- $f(x) = x \operatorname{sen}(1/x)$ ($x \neq 0$), $f(0) = 0$: continua in $0$, ma il rapporto incrementale in $0$ è $\operatorname{sen}(1/x)$, che non ammette limite.
- $f(x) = \operatorname{sgn}(x)$ in $0$: rapporto incrementale $\frac{1}{|x|} \to +\infty$ (qui $f$ non è nemmeno continua in $0$).

**Regole di derivazione (Teoremi 1.1, 1.4, 1.7 e Corollario 1.8, Lez. 29):**
1. **Linearità (somma e prodotto per scalare):** Se $f, g : A \to \mathbb{R}$ sono derivabili in $x_0$ e $\alpha, \beta \in \mathbb{R}$, allora $\alpha f + \beta g$ è derivabile in $x_0$ e:
$$
(\alpha f + \beta g)'(x_0) = \alpha f'(x_0) + \beta g'(x_0).
$$
2. **Prodotto (regola di Leibniz):** $fg$ è derivabile in $x_0$ e:
$$
(fg)'(x_0) = f'(x_0)g(x_0) + f(x_0)g'(x_0).
$$
3. **Quoziente:** Se $g(x) \neq 0$ su $A$ (o in un intorno di $x_0$), $f/g$ è derivabile in $x_0$ e:
$$
\left(\frac{f}{g}\right)'(x_0) = \frac{f'(x_0)g(x_0) - f(x_0)g'(x_0)}{[g(x_0)]^2}.
$$
4. **Funzioni composte (Teorema 1.4, Lez. 29):** Siano $f : A \to \mathbb{R}$, $g : B \to \mathbb{R}$ con $f(A) \subset B$. Se $x_0 \in A$ è di accumulazione per $A$, $f$ è derivabile in $x_0$, $f(x_0)$ è di accumulazione per $B$ e $g$ è derivabile in $f(x_0)$, allora $g \circ f$ è derivabile in $x_0$ e:
$$
(g \circ f)'(x_0) = g'(f(x_0))\,f'(x_0).
$$
5. **Funzioni inverse (Teorema 1.7 e Corollario 1.8, Lez. 29):** Sia $f : A \to \mathbb{R}$ iniettiva, $x_0 \in A$ di accumulazione per $A$ e $g = f^{-1} : f(A) \to \mathbb{R}$. Se $f$ è derivabile in $x_0$ con **$f'(x_0) \neq 0$** e $g$ è continua in $y_0 = f(x_0)$ (condizione automatica se $f$ è continua su un intervallo $I$), allora $g$ è derivabile in $y_0$ e:
$$
g'(y_0) = \frac{1}{f'(x_0)} = \frac{1}{f'(g(y_0))}.
$$

**Derivata destra e sinistra, punti angolosi e cuspidi (Definizioni 1.1, 1.4 e Osservazione 1.3, Lez. 30).** Sia $x_0 \in A$ di accumulazione a sinistra (risp. a destra) per $A$:
- La **derivata sinistra** (risp. **destra**) di $f$ in $x_0$ è, se esiste finito:
$$
f'_-(x_0) = \lim_{x \to x_0^-} \frac{f(x) - f(x_0)}{x - x_0} \qquad \left(\text{risp. } f'_+(x_0) = \lim_{x \to x_0^+} \frac{f(x) - f(x_0)}{x - x_0}\right).
$$
  (Se il limite è $\pm\infty$, con abuso di notazione si scrive ancora $f'_-(x_0) = \pm\infty$, risp. $f'_+(x_0) = \pm\infty$.)
- Se $x_0$ è di accumulazione bilaterale per $A$: $f$ è derivabile in $x_0 \iff f'_-(x_0) = f'_+(x_0) \in \mathbb{R}$.
- **Punto angoloso (Definizione 1.4, Lez. 30):** $x_0 \in A$ (di accumulazione bilaterale) tale che $f$ è **continua in $x_0$**, esistono $f'_-(x_0)$ e $f'_+(x_0)$ con $f'_-(x_0) \neq f'_+(x_0)$, e **non sono entrambe infinite** (cioè almeno una delle due è finita).
- **Punto di cuspide (Definizione 1.4, Lez. 30):** $x_0 \in A$ (di accumulazione bilaterale) tale che $f$ è **continua in $x_0$** e $f'_-(x_0) = +\infty,\, f'_+(x_0) = -\infty$ oppure $f'_-(x_0) = -\infty,\, f'_+(x_0) = +\infty$ (es. $f(x) = \sqrt{|x|}$ in $0$).

### Proprietà e osservazioni essenziali
- **Derivate elementari principali (Lez. 28–29):**
  $Dx^\alpha = \alpha x^{\alpha-1}$; $D\operatorname{sen} x = \cos x$; $D\cos x = -\operatorname{sen} x$; $D\operatorname{tg} x = \frac{1}{\cos^2 x} = 1 + \operatorname{tg}^2 x$; $Da^x = a^x \log a$; $De^x = e^x$; $D\log x = \frac{1}{x}$; $D\operatorname{senh} x = \cosh x$; $D\cosh x = \operatorname{senh} x$; $D\operatorname{tgh} x = \frac{1}{\cosh^2 x} = 1 - \operatorname{tgh}^2 x$; $D\operatorname{arcsen} x = \frac{1}{\sqrt{1 - x^2}}$; $D\arccos x = -\frac{1}{\sqrt{1 - x^2}}$; $D\operatorname{arctg} x = \frac{1}{1 + x^2}$.
- **Attenzione:** se $f'(x_0) = \pm\infty$, $f$ **non** è derivabile in $x_0$, e non è neppure garantito che sia continua in $x_0$ (Osservazione 2.7, Lez. 28).
- **Derivabilità unilaterale $\Rightarrow$ continuità unilaterale (Proposizione 1.6, Lez. 30).**

> [!tip] Focus Appelli
> Compare in **quasi tutti gli appelli** nella `Domanda 1.3` / `3.3` (07.02.2023 A/B, 12.06.2023, 01.09.2023, 22.01.2024 A/B, 12.06.2024, 02.07.2024, 04.11.2024, 13.02.2025, 17.07.2025, 19.01.2026)!
> - **Standard da 30 e lode (`Risposte Appelli`, 22.01.2024 p. 5):** nella definizione di derivata scrivere *sempre* "$x_0 \in A$ punto di accumulazione per $A$", scrivere il limite del rapporto incrementale e aggiungere **"a patto che il limite esista finito"** (o $\exists \ell \in \mathbb{R}$).
> - **Calcoli diretti chiesti negli appelli:** $x^3$, $1/x$, $1/x^2$, $1/(x-1)$, $\sqrt{x}$, $\sqrt[3]{x}$ in $0$ (non derivabile, limite $+\infty$), $x \log x$ prolungata con $0$ in $0$ (rapporto incrementale $\frac{x \log x}{x} = \log x \xrightarrow{x \to 0^+} -\infty$, quindi **non** derivabile in $0$, ma continua in $0$!).
> - **Equazione retta tangente spesso combinata con la funzione integrale:** es. $F(x) = \int_e^x \frac{t}{\log t}\,dt$ in $(e, F(e))$ (01.09.2023) o $F(x) = \int_1^x \frac{1}{t^2}\,dt$ in $(1, F(1))$ (19.01.2026): si calcola $F(x_0) = 0$ e $F'(x_0) = f(x_0)$ tramite il 1° Teorema Fondamentale del Calcolo, e si scrive $y = F(x_0) + F'(x_0)(x - x_0)$.

---

## 27. Punti interni e di frontiera ad un insieme, punti di massimo e minimo locale di una funzione, punti critici di una funzione. Teorema di Fermat. Teoremi di Rolle e Lagrange. Conseguenze del teorema di Lagrange: teorema degli accrescimenti finiti, criteri di costanza e monotonia per funzioni derivabili, punti di minimo e massimo locali, criterio per estremi locali, criterio di derivabilità

**Riferimento:** Lezione 30, Sezioni 2–3 (`FdM Lessons 2025.pdf`, pp. 311–317) e Lezione 31, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 318–326).

### Definizione / Enunciato formale

**Punti interni, esterni e di frontiera (Definizione 2.3, Lez. 30).** Sia $A \subset \mathbb{R}$ e $x_0 \in \mathbb{R}$:
- $x_0$ è **punto interno** ad $A$ se $\exists U$ intorno di $x_0$ tale che $U \subset A$ (in tal caso $x_0 \in A$ ed è di accumulazione bilaterale per $A$). L'insieme dei punti interni si chiama **interno** di $A$ e si denota con $\mathring{A}$.
- $x_0$ è **punto esterno** ad $A$ se $\exists U$ intorno di $x_0$ tale che $U \cap A = \emptyset$.
- $x_0$ è **punto di frontiera** di $A$ se non è né interno né esterno, ossia:
$$
\forall U \text{ intorno di } x_0 : U \cap A \neq \emptyset \quad \text{e} \quad U \cap (\mathbb{R} \setminus A) \neq \emptyset.
$$
  (La frontiera di $A$ è $\overline{A} \setminus \mathring{A}$.)

**Punti di estremo locale e punti critici (Definizione 2.1, Lez. 30).** Sia $f : A \to \mathbb{R}$ e $x_0 \in A$ (di accumulazione per $A$):
- $x_0$ è **punto di minimo locale (o relativo)** per $f$ se $\exists U$ intorno di $x_0$ tale che $\forall x \in U \cap A_{x_0} : f(x_0) \le f(x)$ (*proprio* se vale $<$).
- $x_0$ è **punto di massimo locale (o relativo)** per $f$ se $\exists U$ intorno di $x_0$ tale che $\forall x \in U \cap A_{x_0} : f(x) \le f(x_0)$ (*proprio* se vale $<$).
- $x_0$ è **punto critico (o stazionario)** per $f$ se $f$ è derivabile in $x_0$ e $f'(x_0) = 0$.

**Teorema di Fermat (Teorema 2.6, Lez. 30).** Sia $f : A \to \mathbb{R}$ derivabile in un punto $x_0 \in \mathring{A}$ (**interno** ad $A$). Se $x_0$ è un punto di minimo o massimo locale per $f$, allora $f'(x_0) = 0$.

**Teorema di Rolle (Teorema 2.8, Lez. 30).** Sia $f : [a, b] \to \mathbb{R}$ **continua** su $[a, b]$ e **derivabile** su $]a, b[$, tale che $f(a) = f(b)$. Allora esiste $c \in ]a, b[$ tale che $f'(c) = 0$.

**Teorema di Lagrange o del valor medio (Teorema 2.10, Lez. 30).** Sia $f : [a, b] \to \mathbb{R}$ **continua** su $[a, b]$ e **derivabile** su $]a, b[$. Allora esiste $c \in ]a, b[$ tale che:
$$
f'(c) = \frac{f(b) - f(a)}{b - a}.
$$

**Conseguenze del Teorema di Lagrange:**
1. **Teorema degli accrescimenti finiti (Teorema 3.1, Lez. 30):** Sia $I \subset \mathbb{R}$ un intervallo e $f : I \to \mathbb{R}$ continua su $I$ e derivabile su $\mathring{I}$. Se $f'$ è limitata su $\mathring{I}$, cioè $\exists L \ge 0$ tale che $\forall x \in \mathring{I} : |f'(x)| \le L$, allora $f$ è **Lipschitziana** su $I$ con costante $L$: $\forall x, y \in I : |f(x) - f(y)| \le L|x - y|$.
2. **Criterio di costanza (Corollario 3.3, Lez. 30):** Sia $I \subset \mathbb{R}$ un **intervallo** e $f : I \to \mathbb{R}$ continua su $I$ e derivabile su $\mathring{I}$. Allora:
$$
f \text{ è costante su } I \iff \forall x \in \mathring{I} : f'(x) = 0.
$$
3. **Criteri di monotonia (Teoremi 1.1 e 1.4, Lez. 31):** Sia $I \subset \mathbb{R}$ un **intervallo** e $f : I \to \mathbb{R}$ continua su $I$ e derivabile su $\mathring{I}$. Allora:
   - $f$ è crescente (risp. decrescente) in $I \iff \forall x \in \mathring{I} : f'(x) \ge 0$ (risp. $f'(x) \le 0$);
   - $\forall x \in \mathring{I} : f'(x) > 0$ (risp. $< 0$) $\implies f$ è strettamente crescente (risp. strettamente decrescente) in $I$ (*condizione sufficiente ma non necessaria*);
   - **Caratterizzazione completa della stretta monotonia (Teorema 1.4):** $f$ è strettamente crescente (risp. decrescente) in $I \iff \forall x \in \mathring{I} : f'(x) \ge 0$ (risp. $\le 0$) **e** l'insieme $\{x \in \mathring{I} \mid f'(x) = 0\}$ non contiene intervalli propri (ha interno vuoto, es. un numero finito di punti).
4. **Criterio per estremi locali (Teorema 1.7, Lez. 31):** Sia $f : A \to \mathbb{R}$ **continua** in $x_0 \in \mathring{A}$ (non necessariamente derivabile in $x_0$!) e derivabile in $U_{x_0} = U \setminus \{x_0\}$ per un intorno $U \subset A$ di $x_0$. Se:
$$
\begin{cases}
\forall x \in U_{x_0},\ x < x_0 \Rightarrow f'(x) > 0 \quad (\text{risp. } f'(x) < 0), \\
\forall x \in U_{x_0},\ x > x_0 \Rightarrow f'(x) < 0 \quad (\text{risp. } f'(x) > 0),
\end{cases}
$$
   allora $x_0$ è punto di **massimo** (risp. **minimo**) **locale proprio** per $f$.
5. **Criterio di derivabilità (Teorema 1.11, Lez. 31):** Sia $I \subset \mathbb{R}$ un intervallo di estremi $a < b$, $x_0 \in I$, $f : I \to \mathbb{R}$ **continua in $I$** (in particolare in $x_0$!) e derivabile in $I_{x_0}$. Allora:
   - se $x_0 > a$ e $\displaystyle \lim_{x \to x_0^-} f'(x) = \ell \in \overline{\mathbb{R}}$, allora $f'_-(x_0) = \ell$;
   - se $x_0 < b$ e $\displaystyle \lim_{x \to x_0^+} f'(x) = \ell \in \overline{\mathbb{R}}$, allora $f'_+(x_0) = \ell$.
   In particolare, se $\displaystyle \lim_{x \to x_0} f'(x) = \ell \in \mathbb{R}$, allora $f$ è derivabile in $x_0$ e $f'(x_0) = \ell$.

### Proprietà e osservazioni essenziali
- **Controesempi essenziali su Fermat (Osservazione 2.7, Lez. 30):**
  - *Punto critico che non è estremo locale:* $f(x) = x^3$ in $x_0 = 0$ (o $(x-1)^3$ in $x_0 = 1$).
  - *Estremo locale che non è punto critico:* (a) punto di frontiera: $f : [0, 1] \to \mathbb{R}$, $f(x) = x$ ha minimo in $0$ e massimo in $1$, ma $f'(0) = f'(1) = 1 \neq 0$; (b) punto interno di non derivabilità: $f(x) = |x|$ in $0$.
  - *Classe di funzioni per cui ogni punto critico è estremo locale (anzi globale!):* le **funzioni convesse** (minimo globale) e le **funzioni concave** (massimo globale), per il Teorema 2.1 della Lez. 34!
- **Necessità dell'ipotesi di intervallo nei criteri di costanza e monotonia:** su un dominio non intervallo come $\mathbb{R}^* = ]-\infty, 0[ \cup ]0, +\infty[$, $f(x) = \operatorname{arctg} x + \operatorname{arctg}(1/x)$ ha $f'(x) = 0$ ma assume due costanti diverse ($\pm\pi/2$), e $g(x) = 1/x$ ha $g'(x) = -1/x^2 < 0$ ma non è decrescente su tutto $\mathbb{R}^*$.
- **Discontinuità di $f'$ (Osservazione 1.12, Lez. 31):** per il criterio di derivabilità, la derivata $f'$ di una funzione derivabile su un intervallo **non può avere discontinuità eliminabili né di prima specie**, ma solo di seconda specie (es. $f(x) = 2x^2 \operatorname{sen}^2(1/x)$ per $x \neq 0$, $f(0) = 0$).
- **Ricerca dei massimi/minimi globali su $A$:** vanno controllati (1) punti critici interni, (2) punti interni di non derivabilità, (3) punti di frontiera di $A$.

> [!tip] Focus Appelli
> **Lista 1, Teoremi 13, 14, 15, 16, 17** (tutti con dimostrazione!). Oltre alle dimostrazioni, ecco le domande concettuali più frequenti:
> - **Rolle — verifica ipotesi con trabocchetto agli estremi (18.01.2023 B, 13.09.2024, 19.02.2026):**
>   - $f(x) = \sqrt{1 - x^2}$ su $[-1, 1]$: le ipotesi di Rolle **SONO** verificate! È continua su $[-1, 1]$, derivabile su $]-1, 1[$ (la derivabilità agli estremi $\pm 1$ **non è richiesta** da Rolle!) e $f(-1) = f(1) = 0$.
>   - $f(x) = x\operatorname{sen}(1/x)$ per $x \in ]0, 1/\pi]$, $f(0) = 0$: le ipotesi di Rolle **SONO** verificate! È continua in $0$ (e quindi su $[0, 1/\pi]$), derivabile in $]0, 1/\pi[$ e $f(0) = f(1/\pi) = 0$.
>   - $f(x) = |x|$ su $[-1, 1]$ (02.09.2025): **NO**, perché non è derivabile in $0 \in ]-1, 1[$.
> - **Rolle iterato (19.04.2024):** se $f : [0, 1] \to \mathbb{R}$ derivabile ha 3 zeri $x_1 < x_2 < x_3$, applicando Rolle su $[x_1, x_2]$ e $[x_2, x_3]$ si garantisce che $f'$ si annulla in **almeno due punti** di $[0, 1]$.
> - **Criterio di derivabilità:** prima di applicare $\lim_{x \to x_0^\pm} f'(x)$, controllare sempre che $f$ sia **continua in $x_0$**!

---

## 28. Asintoti. Derivate di ordine superiore

**Riferimento:** Lezione 32, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 327–331).

### Definizione / Enunciato formale

**Asintoti (Definizione 1.1 e Proposizione 1.3, Lez. 32).** Sia $f : A \to \mathbb{R}$.
- **Asintoto a destra (risp. a sinistra):** Se $A$ è illimitato superiormente (risp. inferiormente), la retta $y = mx + q$ ($m, q \in \mathbb{R}$) si dice **asintoto a destra** (risp. **a sinistra**) per il grafico di $f$ se:
$$
\lim_{x \to +\infty} \big(f(x) - (mx + q)\big) = 0 \qquad \left(\text{risp. } \lim_{x \to -\infty} \big(f(x) - (mx + q)\big) = 0\right).
$$
  Se $m = 0$ l'asintoto si dice **orizzontale** ($\lim_{x \to \pm\infty} f(x) = q \in \mathbb{R}$); se $m \neq 0$ si dice **obliquo**.
- **Caratterizzazione dell'asintoto obliquo / orizzontale (Proposizione 1.3, Lez. 32):** $y = mx + q$ è asintoto a destra (risp. a sinistra) per $f$ se e solo se esistono finiti i limiti:
$$
m = \lim_{x \to +\infty} \frac{f(x)}{x} \in \mathbb{R} \qquad \text{e} \qquad q = \lim_{x \to +\infty} \big(f(x) - mx\big) \in \mathbb{R}
$$
  (risp. per $x \to -\infty$).
- **Asintoto verticale:** Se $x_0 \in \mathbb{R}$ è di accumulazione a sinistra oppure a destra per $A$ e $\displaystyle \lim_{x \to x_0^-} f(x) = \pm\infty$ oppure $\displaystyle \lim_{x \to x_0^+} f(x) = \pm\infty$, allora la retta $x = x_0$ è un **asintoto verticale** per il grafico di $f$.

**Derivate di ordine superiore e classe $C^n(A)$ (Definizioni 2.1, 2.4 e Osservazione 2.5, Lez. 32).** Sia $A \subset \mathbb{R}$ tale che $A \subset \operatorname{Dr}(A)$ (es. unione di intervalli) e $f : A \to \mathbb{R}$.
- Se $f$ è derivabile su $A$ e $f' : A \to \mathbb{R}$ è derivabile in $x_0 \in A$, allora $f$ si dice **derivabile due volte** in $x_0$ e la **derivata seconda** in $x_0$ è $f''(x_0) = (f')'(x_0)$ (anche $f^{(2)}(x_0), D^2f(x_0), \frac{d^2f}{dx^2}(x_0)$).
- **Per ricorrenza ($n \in \mathbb{N}^*$):** se $f$ è derivabile $n$ volte su $A$ con derivata $f^{(n)} : A \to \mathbb{R}$ e $f^{(n)}$ è derivabile in $x_0 \in A$, allora $f$ è **derivabile $n+1$ volte** in $x_0$ con derivata $(n+1)$-esima $f^{(n+1)}(x_0) := (f^{(n)})'(x_0)$.
- **Spazio $C^n(A)$:** l'insieme delle funzioni definite su $A$, derivabili $n$ volte su $A$ e con derivata $n$-esima $f^{(n)}$ **continua** su $A$. (È un'algebra: chiusa rispetto a combinazioni lineari e prodotti.)

### Proprietà e osservazioni essenziali
- **Significato geometrico dell'asintoto (Osservazione 1.2, Lez. 32):** la distanza punto-retta $\delta(x) = \frac{|f(x) - (mx+q)|}{\sqrt{m^2+1}} \to 0$ per $x \to \pm\infty$.
- **Condizione necessaria per l'asintoto obliquo (Osservazione 1.4):** se esiste un asintoto obliquo ($m \neq 0$) per $x \to \pm\infty$, allora necessariamente $|f(x)| \to +\infty$ (quindi se esiste un asintoto orizzontale da un lato, da quel lato non può esistere asintoto obliquo).
- **Regola di Leibniz per la derivata $n$-esima di un prodotto (Osservazione 2.5, Lez. 32):**
$$
(f \cdot g)^{(n)}(x) = \sum_{k=0}^{n} \binom{n}{k} f^{(n-k)}(x)\,g^{(k)}(x) \qquad \big(f^{(0)} = f,\ g^{(0)} = g\big).
$$

> [!tip] Focus Appelli
> Gli asintoti (verticali, orizzontali e obliqui) e la derivata seconda sono verificati sistematicamente nello studio di funzione (`Esercizio 2.5` di tutti gli appelli, 14 punti!). Ricordare di controllare separatamente $+\infty$ e $-\infty$ (es. $f(x) = (1-x)e^{1/x}$ dell'Appello 06.04.2023 ha asintoto obliquo $y = -x$ sia a $+\infty$ sia a $-\infty$; $\sqrt{x^2+1}$ ha asintoti obliqui distinti $y = x$ a $+\infty$ e $y = -x$ a $-\infty$).

---

## 29. Definizione di funzioni convesse. Operazioni che preservano la convessità. Derivabilità e continuità delle funzioni convesse nell'interno dell'intervallo di definizione. Criterio di convessità per funzioni derivabili e per funzioni due volte derivabili. Punti di flesso e criteri per i flessi per funzioni derivabili e per funzioni due volte derivabili

**Riferimento:** Lezione 33, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 340–348) e Lezione 34, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 349–354).

### Definizione / Enunciato formale

**Funzione convessa / concava (Definizione 1.1 e Osservazione 1.3, Lez. 33).** Sia $I \subset \mathbb{R}$ un **intervallo**. Una funzione $f : I \to \mathbb{R}$ si dice **convessa** (risp. **concava**) se:
$$
\forall x_1, x_2 \in I,\ \forall t \in [0, 1] : f\big((1-t)x_1 + t x_2\big) \le (1-t)f(x_1) + t f(x_2) \qquad (\text{risp. } \ge).
$$
$f$ si dice **strettamente convessa** (risp. **strettamente concava**) se per ogni $x_1, x_2 \in I$ con $x_1 \neq x_2$ e per ogni $t \in ]0, 1[$ vale la disuguaglianza stretta $<$ (risp. $>$).
- *Interpretazione geometrica:* ogni corda congiungente due punti del grafico sta al di sopra (risp. al di sotto) del grafico di $f$.
- *Caratterizzazione tramite rapporto incrementale (Teorema 1.6, Lez. 33):* posto $R(x_1, x_2) = \frac{f(x_2) - f(x_1)}{x_2 - x_1}$, $f$ è (strettamente) convessa $\iff$ per ogni $x_1 < x_2 < x_3$ vale $R(x_1, x_2) \le R(x_1, x_3) \le R(x_2, x_3)$ (proprietà delle tre corde) $\iff$ per ogni $x_0 \in I$, la funzione $x \mapsto R(x_0, x)$ è (strettamente) crescente su $I_{x_0}$.
- *Legame con la concavità:* $f$ è (strettamente) concava $\iff -f$ è (strettamente) convessa.

**Operazioni che preservano la convessità (Proposizione 2.1, Lez. 33).** Se $f, g : I \to \mathbb{R}$ sono convesse su $I$:
1. $f + g$ è convessa;
2. $\lambda f$ è convessa per ogni $\lambda \ge 0$;
3. $f \vee g = \max\{f, g\}$ è convessa (es. $|x| = \max\{x, -x\}$).

**Derivabilità unilaterale e continuità nell'interno (Teorema 2.3, Lez. 33).** Se $f : I \to \mathbb{R}$ è convessa su un intervallo $I \subset \mathbb{R}$, allora:
1. $f$ è derivabile a sinistra e a destra in ogni punto interno $x \in \mathring{I}$ e vale $\forall x \in \mathring{I} : f'_-(x) \le f'_+(x)$;
2. $f$ è **continua** in ogni punto interno $x \in \mathring{I}$ (può essere discontinua al più agli estremi di $I$).

**Criterio di convessità per funzioni derivabili (Teorema 3.1, Lez. 33).** Sia $f : I \to \mathbb{R}$ derivabile sull'intervallo $I \subset \mathbb{R}$. Sono equivalenti:
1. $f$ è (strettamente) convessa su $I$;
2. $\forall x, x_0 \in I$ con $x \neq x_0 : f(x) \ge f(x_0) + f'(x_0)(x - x_0)$ (risp. $>$) *(il grafico sta sopra ogni retta tangente)*;
3. $f'$ è (strettamente) **crescente** su $I$.

*(Per funzioni concave: il grafico sta sotto le tangenti e $f'$ è decrescente.)*

**Criterio di convessità per funzioni due volte derivabili (Corollario 3.3, Lez. 33).** Sia $f : I \to \mathbb{R}$ derivabile con derivata continua su $I$ ($f \in C^1(I)$) e derivabile due volte in $\mathring{I}$. Allora:
1. $f$ è convessa (risp. concava) in $I \iff \forall x \in \mathring{I} : f''(x) \ge 0$ (risp. $f''(x) \le 0$);
2. $f$ è strettamente convessa (risp. strettamente concava) in $I \iff \forall x \in \mathring{I} : f''(x) \ge 0$ (risp. $\le 0$) **e** l'insieme $\{x \in \mathring{I} \mid f''(x) = 0\}$ non contiene intervalli propri.

**Punti di flesso e criteri per i flessi (Definizione 3.1, Proposizione 3.2 e Corollario 3.3, Lez. 34).** Sia $f : I \to \mathbb{R}$ e $x_0 \in \mathring{I}$ punto in cui $f$ è derivabile oppure $f'(x_0) = \pm\infty$ e $f$ è continua in $x_0$ (quindi esiste la retta tangente, eventualmente verticale).
- **Definizione di punto di flesso:** $x_0$ si dice **punto di flesso** per $f$ se esiste un intorno $U = ]x_0 - \delta, x_0 + \delta[ \subset I$ tale che:
$$
\begin{cases}
f \text{ è strettamente convessa (risp. concava) in } ]x_0 - \delta, x_0], \\
f \text{ è strettamente concava (risp. convessa) in } [x_0, x_0 + \delta[.
\end{cases}
$$
- **Criterio per funzioni derivabili in $\mathring{I}$ (Proposizione 3.2):** $x_0 \in \mathring{I}$ è punto di flesso $\iff \exists U = ]x_0 - \delta, x_0 + \delta[ \subset I$ tale che $f'$ è strettamente crescente (risp. decrescente) in $]x_0 - \delta, x_0]$ e strettamente decrescente (risp. crescente) in $[x_0, x_0 + \delta[$ (cioè $x_0$ è punto di estremo locale proprio per $f'$).
- **Criteri per funzioni due volte derivabili:**
  - *Condizione necessaria (Corollario 3.3):* se $f$ è derivabile in $\mathring{I}$ e derivabile due volte in $x_0 \in \mathring{I}$, allora $x_0$ punto di flesso $\implies f''(x_0) = 0$. *(Non sufficiente: es. $f(x) = x^4$ ha $f''(0) = 0$ ma $0$ non è di flesso!)*
  - *Condizione sufficiente (Proposizione 3.2(iii)):* se $f$ è due volte derivabile in $\mathring{I}$ ed esiste $U = ]x_0 - \delta, x_0 + \delta[ \subset I$ in cui $f''$ **cambia segno** attraversando $x_0$ (cioè $f'' > 0$ a sinistra e $f'' < 0$ a destra, o viceversa), allora $x_0$ è punto di flesso per $f$.

### Proprietà e osservazioni essenziali
- **Ottimizzazione convessa (Teoremi 2.1 e 2.2, Lez. 34):**
  - Se $f : I \to \mathbb{R}$ è convessa e derivabile e $x_0 \in I$: $f'(x_0) = 0 \implies x_0$ è punto di **minimo globale** di $f$!
  - Se $f : I \to \mathbb{R}$ è convessa (anche non derivabile): ogni punto di **minimo locale** è automaticamente punto di **minimo globale**.
- **Disuguaglianze celebri da convessità/concavità (Sez. 1, Lez. 34):** $e^x \ge x + 1\ (\forall x \in \mathbb{R})$; $\log x \le x - 1\ (\forall x > 0)$; disuguaglianza di Young $ab \le \frac{1}{p} a^p + \frac{1}{q} b^q$ ($a,b \ge 0,\ \frac{1}{p} + \frac{1}{q} = 1$).
- **Epigrafico (Teorema 5.3, Lez. 34):** $f : I \to \mathbb{R}$ è convessa $\iff \operatorname{epi}(f) = \{(x,y) \in I \times \mathbb{R} \mid f(x) \le y\}$ è un insieme convesso di $\mathbb{R}^2$.

> [!tip] Focus Appelli
> Oltre agli studi di funzione (`Esercizio 2.5`), il Teorema 2.1 della Lez. 34 risponde direttamente alla domanda opzionale di Fermat negli Appelli 19.02.2024 B e 23.01.2025 B (*"Esiste una classe di funzioni per cui ogni punto critico è minimo o massimo locale? Fornire un esempio"*): sono le **funzioni convesse** (ogni punto critico è minimo globale, es. $f(x) = x^2$ in $x_0 = 0$) e le **funzioni concave** (ogni punto critico è massimo globale, es. $f(x) = -x^2$ in $x_0 = 0$).

---

## 30. Teorema di Cauchy e Teoremi di de l'Hôpital (forma $0/0$ e $\cdot/\infty$)

**Riferimento:** Lezione 35, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 361–366).

### Definizione / Enunciato formale

**Teorema di Cauchy (Teorema 1.1, Lez. 35).** Siano $f, g : [a, b] \to \mathbb{R}$ due funzioni **continue** in $[a, b]$ e **derivabili** in $]a, b[$. Supponiamo che $\forall x \in ]a, b[ : g'(x) \neq 0$. Allora $g(a) \neq g(b)$ ed esiste $c \in ]a, b[$ tale che:
$$
\frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)}.
$$

**Teorema di de l'Hôpital — forma $0/0$ (Teorema 1.2, Lez. 35).** Sia $I \subset \mathbb{R}$ un intervallo, $x_0 \in \overline{\mathbb{R}}$ un punto di accumulazione per $I$, e $I_{x_0} = I \setminus \{x_0\}$. Siano $f, g : I_{x_0} \to \mathbb{R}$ derivabili in $I_{x_0}$ e supponiamo che:
1. $\displaystyle \lim_{x \to x_0} f(x) = 0$ e $\displaystyle \lim_{x \to x_0} g(x) = 0$;
2. $\forall x \in I_{x_0} : g'(x) \neq 0$;
3. esiste il limite (finito o infinito) $\displaystyle \lim_{x \to x_0} \frac{f'(x)}{g'(x)} = \ell \in \overline{\mathbb{R}}$.

Allora $\forall x \in I_{x_0} : g(x) \neq 0$ e:
$$
\lim_{x \to x_0} \frac{f(x)}{g(x)} = \ell.
$$

**Teorema di de l'Hôpital — forma $\cdot/\infty$ (Teorema 1.3, Lez. 35).** Sia $I \subset \mathbb{R}$ un intervallo, $x_0 \in \overline{\mathbb{R}}$ di accumulazione per $I$, e $f, g : I_{x_0} \to \mathbb{R}$ derivabili in $I_{x_0}$. Supponiamo che:
1. $\displaystyle \lim_{x \to x_0} |g(x)| = +\infty$ *(notare che non occorre alcuna ipotesi sul limite di $f$!)*;
2. $\forall x \in I_{x_0} : g'(x) \neq 0$;
3. esiste $\displaystyle \lim_{x \to x_0} \frac{f'(x)}{g'(x)} = \ell \in \overline{\mathbb{R}}$.

Allora $g(x) \neq 0$ in un intorno di $x_0$ e:
$$
\lim_{x \to x_0} \frac{f(x)}{g(x)} = \ell.
$$

### Proprietà e osservazioni essenziali
- **Condizione solo sufficiente — non esistenza di $\lim f'/g'$ (Osservazione 1.4, Lez. 35):** se $\lim_{x \to x_0} \frac{f'(x)}{g'(x)}$ **non esiste**, non si può concludere nulla su $\lim_{x \to x_0} \frac{f(x)}{g(x)}$ (che può benissimo esistere!). Controesempi del corso:
  - *Caso $0/0$:* $\displaystyle \lim_{x \to 0} \frac{x^2 \operatorname{sen}(1/x)}{x} = \lim_{x \to 0} x \operatorname{sen}(1/x) = 0$, ma $\frac{f'(x)}{g'(x)} = 2x \operatorname{sen}(1/x) - \cos(1/x)$ non ammette limite per $x \to 0$.
  - *Caso $\infty/\infty$:* $\displaystyle \lim_{x \to +\infty} \frac{2x - \operatorname{sen} x}{2x + \operatorname{sen} x} = 1$, ma $\frac{f'(x)}{g'(x)} = \frac{2 - \cos x}{2 + \cos x}$ non ammette limite per $x \to +\infty$.
- **Collegamento con il criterio di derivabilità (Osservazione 1.5, Lez. 35):** il Teorema 1.11 della Lez. 31 è un caso particolare di de l'Hôpital ($0/0$) applicato al rapporto $\frac{f(x) - f(x_0)}{x - x_0}$.
- **Verificare sempre le ipotesi prima di derivare!** Applicare de l'Hôpital a un rapporto che *non* è nella forma $0/0$ o $\cdot/\infty$ porta a risultati completamente errati.

> [!tip] Focus Appelli
> Attenzione alle istruzioni degli esercizi sui limiti (`Esercizio 2.1`/`6.1`): in quasi tutti gli appelli il docente indica esplicitamente *"usare i limiti notevoli (la regola di de l'Hôpital non è ammessa)"* oppure *"Utilizzando gli sviluppi di MacLaurin"*. Usare de l'Hôpital solo dove non vietato (e verificando sempre $0/0$ o $\cdot/\infty$ + esistenza del limite del rapporto delle derivate).

---

## 31. Approssimazioni polinomiali locali, polinomio di Taylor e formula di Taylor (con il resto di Peano). Operazioni con i polinomi di Taylor: polinomio di Taylor di una somma, prodotto e composizione e proprietà dell'o piccolo

**Riferimento:** Lezione 36, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 368–377), Lezione 37, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 378–386) e Lezione 38, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 388–392).

### Definizione / Enunciato formale

**Unicità dell'approssimazione polinomiale locale (Proposizione 1.3, Lez. 36).** Sia $f : I \to \mathbb{R}$ ($I$ intervallo proprio), $x_0 \in I$ e $n \in \mathbb{N}^*$. Esiste **al più un** polinomio $p$ di grado $\le n$ tale che:
$$
\lim_{x \to x_0} \frac{f(x) - p(x)}{(x - x_0)^n} = 0 \qquad \big(\text{cioè } f(x) - p(x) = o((x - x_0)^n) \text{ per } x \to x_0\big).
$$

**Polinomio di Taylor e resto (Definizione 1.4 e Proposizione 1.5, Lez. 36).** Sia $f : I \to \mathbb{R}$ ($I$ intervallo proprio), $x_0 \in I$, $n \in \mathbb{N}^*$, e supponiamo $f$ derivabile $n$ volte in $x_0$ (cioè $n-1$ volte in $I$ e $f^{(n-1)}$ derivabile in $x_0$).
- Si chiama **polinomio di Taylor** di ordine $n$ di $f$ centrato in $x_0$ (di **MacLaurin** se $x_0 = 0$) il polinomio di grado $\le n$:
$$
P_n[f, x_0](x) := \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k = f(x_0) + f'(x_0)(x - x_0) + \frac{f''(x_0)}{2!}(x - x_0)^2 + \dots + \frac{f^{(n)}(x_0)}{n!}(x - x_0)^n.
$$
  Esso è l'unico polinomio di grado $\le n$ tale che $P_n^{(k)}(x_0) = f^{(k)}(x_0)$ per ogni $k = 0, 1, \dots, n$.
- La differenza $E_n(x) := f(x) - P_n[f, x_0](x)$ si chiama **errore** (o **resto**) di ordine $n$ in $x_0$.

**Formula di Taylor con il resto di Peano (Teorema 1.6 e Osservazione 1.7, Lez. 36).** Sia $I \subset \mathbb{R}$ un intervallo proprio, $x_0 \in I$, e $f : I \to \mathbb{R}$ derivabile $n-1$ volte in $I$ ($n \ge 1$) e derivabile $n$ volte in $x_0$. Allora esiste **uno e un solo** polinomio $p$ di grado $\le n$ tale che $\lim_{x \to x_0} \frac{f(x) - p(x)}{(x - x_0)^n} = 0$, ed esso coincide con $P_n[f, x_0]$. Pertanto:
$$
f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k + o\big((x - x_0)^n\big) \qquad \text{per } x \to x_0.
$$

**Proprietà dell'o piccolo per potenze (Proposizione 2.5, Lez. 37).** Per $x \to x_0$:
1. $f = o((x - x_0)^n) \implies \forall k \in \{0, 1, \dots, n\} : f = o((x - x_0)^k)$;
2. $f = o((x - x_0)^n)$ e $g$ convergente per $x \to x_0 \implies fg = o((x - x_0)^n)$;
3. $f = o((x - x_0)^n)$ e $g = o((x - x_0)^m) \implies f + g = o((x - x_0)^{\min\{n, m\}})$ e $fg = o((x - x_0)^{n+m})$;
4. $\lambda \in \mathbb{R}$ e $f = o((x - x_0)^n) \implies \lambda f = o((x - x_0)^n)$;
5. $f = o((x - x_0)^n) \implies (x - x_0)^m f = o((x - x_0)^{n+m})$.

**Operazioni con i polinomi di Taylor:**
1. **Linearità e derivata (Proposizione 2.1, Lez. 37):**
$$
P_n[f + g, x_0] = P_n[f, x_0] + P_n[g, x_0], \qquad P_n[\lambda f, x_0] = \lambda P_n[f, x_0], \qquad \big(P_n[f, x_0]\big)' = P_{n-1}[f', x_0]\ (n \ge 2).
$$
2. **Prodotto (Proposizione 2.7, Lez. 37):** Siano $P_n = P_n[f, x_0]$ e $Q_m = P_m[g, x_0]$ non nulli, con $n_0 = \min\{k \mid f^{(k)}(x_0) \neq 0\}$ e $m_0 = \min\{k \mid g^{(k)}(x_0) \neq 0\}$, e sia $\mu = \min\{n + m_0, m + n_0\}$. Allora $P_\mu[f \cdot g, x_0]$ è il **troncamento alla potenza $\mu$-esima** del prodotto $P_n(x) Q_m(x)$.
3. **Composizione (Proposizione 1.2, Lez. 38):** Siano $f : I \to \mathbb{R}$ derivabile $n$ volte in $I$, $g : J \to \mathbb{R}$ derivabile $m$ volte in $J$ con $f(I) \subset J$, $x_0 \in I$, **$y_0 = f(x_0) \in J$**, $P_n = P_n[f, x_0]$, $Q_m = P_m[g, y_0]$, e $\mu = \min\{n, m\}$. Allora $P_\mu[g \circ f, x_0]$ è il **troncamento alla potenza $\mu$-esima** del polinomio composto $Q_m(P_n(x))$.

### Proprietà e osservazioni essenziali
- **Sviluppi di MacLaurin fondamentali ($x \to 0$, Lez. 36–37):**
  - $\displaystyle \frac{1}{1 - x} = \sum_{k=0}^{n} x^k + o(x^n) = 1 + x + x^2 + \dots + x^n + o(x^n)$
  - $\displaystyle \frac{1}{1 + x} = \sum_{k=0}^{n} (-1)^k x^k + o(x^n) = 1 - x + x^2 - \dots + (-1)^n x^n + o(x^n)$
  - $\displaystyle e^x = \sum_{k=0}^{n} \frac{x^k}{k!} + o(x^n) = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots + \frac{x^n}{n!} + o(x^n)$
  - $\displaystyle \operatorname{sen} x = \sum_{k=0}^{n} (-1)^k \frac{x^{2k+1}}{(2k+1)!} + o(x^{2n+2}) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots + (-1)^n \frac{x^{2n+1}}{(2n+1)!} + o(x^{2n+2})$
  - $\displaystyle \cos x = \sum_{k=0}^{n} (-1)^k \frac{x^{2k}}{(2k)!} + o(x^{2n+1}) = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots + (-1)^n \frac{x^{2n}}{(2n)!} + o(x^{2n+1})$
  - $\displaystyle \operatorname{senh} x = \sum_{k=0}^{n} \frac{x^{2k+1}}{(2k+1)!} + o(x^{2n+2})$, $\qquad \displaystyle \cosh x = \sum_{k=0}^{n} \frac{x^{2k}}{(2k)!} + o(x^{2n+1})$
  - $\displaystyle \log(1 + x) = \sum_{k=1}^{n} (-1)^{k-1} \frac{x^k}{k} + o(x^n) = x - \frac{x^2}{2} + \frac{x^3}{3} - \dots + (-1)^{n-1} \frac{x^n}{n} + o(x^n)$
  - $\displaystyle (1 + x)^\alpha = \sum_{k=0}^{n} \binom{\alpha}{k} x^k + o(x^n) = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2!} x^2 + \dots + o(x^n)$
  - $\displaystyle \operatorname{arctg} x = \sum_{k=0}^{n} (-1)^k \frac{x^{2k+1}}{2k+1} + o(x^{2n+2}) = x - \frac{x^3}{3} + \frac{x^5}{5} - \dots + o(x^{2n+2})$
  - $\displaystyle \operatorname{tg} x = x + \frac{x^3}{3} + \frac{2}{15} x^5 + o(x^6)$
- **Simmetria (Osservazione 1.9, Lez. 36):** una funzione pari ha solo potenze pari nello sviluppo di MacLaurin; una funzione dispari ha solo potenze dispari.
- **Condizione critica per la composizione di sviluppi di MacLaurin (Osservazione 1.3(ii), Lez. 38):** si possono comporre due polinomi di MacLaurin (entrambi centrati in $0$) **solo se $f(0) = 0$**! Se $f(0) = y_0 \neq 0$, occorre o sviluppare $g$ in $y_0$ oppure riscrivere $g(f(x))$ centrando in $0$ (es. $\log(\cos x) = \log(1 + (\cos x - 1))$, dove $f(x) = \cos x - 1$ ha $f(0) = 0$).

> [!tip] Focus Appelli
> La composizione di sviluppi di MacLaurin è la tecnica richiesta in quasi tutti gli `Esercizio 2.1` (es. Appello 19.01.2026: $\lim_{x \to 0} \frac{\log(e^x - \operatorname{sen} x)}{1 - \cos(3x)}$ con suggerimento di scrivere $\log[1 + (e^x - \operatorname{sen} x - 1)]$, perché $e^0 - \operatorname{sen} 0 = 1 \neq 0$, mentre $e^x - \operatorname{sen} x - 1 \to 0$!).

---

## 32. Applicazioni della formula di Taylor al calcolo dei limiti. Principio di sostituzione. Una funzione è asintotica al primo termine del suo sviluppo di Taylor

**Riferimento:** Lezione 38, Sezione 2 (`FdM Lessons 2025.pdf`, pp. 392–400).

### Definizione / Enunciato formale

**Legame tra asintotico e $o$-piccolo (Osservazione 2.2, Lez. 38):**
$$
f \sim g \text{ per } x \to x_0 \iff f - g = o(g) \text{ per } x \to x_0 \iff f = g + o(g) \text{ per } x \to x_0.
$$

**Principio di sostituzione (Teorema 2.3, Lez. 38).** Sia $A \subset \mathbb{R}$ e $x_0 \in \overline{\mathbb{R}}$ punto di accumulazione per $A$:
1. *(Conservazione del limite):* Se $f \sim \hat{f}$ per $x \to x_0$ e $\ell \in \overline{\mathbb{R}}$, allora:
$$
\lim_{x \to x_0} f(x) = \ell \iff \lim_{x \to x_0} \hat{f}(x) = \ell.
$$
2. *(Eliminazione dei termini trascurabili in un rapporto):* Se $g(x) \neq 0$ in $A_{x_0}$, $f_0 = o(f)$ e $g_0 = o(g)$ per $x \to x_0$, allora:
$$
\frac{f(x) + f_0(x)}{g(x) + g_0(x)} \sim \frac{f(x)}{g(x)} \qquad \text{per } x \to x_0.
$$
3. *(Compatibilità con prodotti e quozienti):* Se $f \sim \hat{f}$, $g \sim \hat{g}$ e $h \sim \hat{h}$ per $x \to x_0$, allora:
$$
\frac{f(x)g(x)}{h(x)} \sim \frac{\hat{f}(x)\hat{g}(x)}{\hat{h}(x)} \qquad \text{per } x \to x_0.
$$

**Asintoticità al primo termine non nullo dello sviluppo di Taylor (Proposizione 2.8, Lez. 38).** Sia $f : I \to \mathbb{R}$ infinitamente derivabile in $I$ (più in generale derivabile $n-1$ volte in $I$ e $n$ volte in $x_0 \in I$). Se $n \in \mathbb{N}$ è l'ordine della **prima derivata non nulla** in $x_0$, ossia $f^{(k)}(x_0) = 0$ per ogni $k < n$ e $f^{(n)}(x_0) \neq 0$, allora:
$$
f(x) \sim \frac{f^{(n)}(x_0)}{n!}\,(x - x_0)^n \qquad \text{per } x \to x_0.
$$

### Proprietà e osservazioni essenziali
- **Due divieti assoluti del principio di sostituzione (Osservazioni 2.4 e 2.5, Lez. 38):**
  1. **NON vale nelle somme/differenze:** $f \sim \hat{f}$ e $g \sim \hat{g} \not\Rightarrow f + g \sim \hat{f} + \hat{g}$! Controesempio: $x \sim x$ e $\operatorname{sen} x \sim x$ per $x \to 0$, ma $x - \operatorname{sen} x \sim \frac{x^3}{6} \neq 0$. Quando ci sono cancellazioni in una somma, occorre sviluppare con Taylor fino al primo ordine che **non** si elide!
  2. **NON vale nella composizione:** $f \sim \hat{f} \not\Rightarrow g(f(x)) \sim g(\hat{f}(x))$! Controesempio: $x + 1 \sim x$ per $x \to +\infty$, ma $e^{x+1} = e \cdot e^x \not\sim e^x$.
- **Sostituzione dentro $o$-piccolo (Osservazione 2.10, Lez. 38):** se $\varphi(x) \to y_0$ e $\varphi(x) \neq y_0$ definitivamente per $x \to x_0$, allora $f(y) = o(g(y))$ per $y \to y_0 \implies f(\varphi(x)) = o(g(\varphi(x)))$ per $x \to x_0$.
- **Applicazione ai limiti $0/0$ (Osservazione 2.9, Lez. 38):** se $f(x) \sim \frac{f^{(n)}(x_0)}{n!}(x-x_0)^n$ e $g(x) \sim \frac{g^{(m)}(x_0)}{m!}(x-x_0)^m$, allora per il principio di sostituzione:
$$
\lim_{x \to x_0} \frac{f(x)}{g(x)} = \lim_{x \to x_0} \frac{f^{(n)}(x_0)}{g^{(m)}(x_0)} \frac{m!}{n!} (x - x_0)^{n-m}.
$$
- **Applicazione complementare ai punti critici (Teorema 3.1, Lez. 38):** se $x_0 \in \mathring{I}$ e $f^{(1)}(x_0) = \dots = f^{(n-1)}(x_0) = 0$, $f^{(n)}(x_0) \neq 0$ ($n \ge 2$):
  - se $n$ è **pari**: $f^{(n)}(x_0) > 0 \Rightarrow x_0$ minimo locale proprio; $f^{(n)}(x_0) < 0 \Rightarrow x_0$ massimo locale proprio;
  - se $n$ è **dispari**: $x_0$ **non** è estremo locale.

> [!tip] Focus Appelli
> Il metodo degli sviluppi di MacLaurin + principio di sostituzione è testato in **praticamente ogni appello** (`Esercizio 2.1`, 10–12 punti, es. Appelli 06.04.2023, 12.06.2023, 22.01.2024 A/B, 13.09.2024, 13.02.2025, 03.06.2025, 17.07.2025, 19.01.2026). Nei limiti con parametro $\alpha > 0$ del tipo $\lim_{x \to 0^+} \frac{\cos x - e^{-x^2/2}}{x^\alpha}$ (22.01.2024 B), sviluppare il numeratore fino al primo termine non nullo ($-\frac{1}{12}x^4 + o(x^4)$): il limite esiste **finito** per $\alpha \le 4$ (vale $0$ se $\alpha < 4$, vale $-1/12$ se $\alpha = 4$, diverge a $-\infty$ se $\alpha > 4$!).

---

## 33. Integrale secondo Riemann. Suddivisioni di intervalli e relazione di finezza. Somme inferiori e superiori di una funzione. Definizione di funzione integrabile secondo Riemann e di integrale di Riemann. Criteri di integrabilità. Interpretazione geometrica dell'integrale. Esempi: integrabilità delle funzioni costanti; area di un segmento di parabola; non integrabilità della funzione di Dirichlet. Additività dell'integrale sui sottointervalli

**Riferimento:** Lezione 40, Sezione 3 (`FdM Lessons 2025.pdf`, pp. 417–420) e Lezione 41, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 421–426).

### Definizione / Enunciato formale

**Suddivisioni di un intervallo e relazione di finezza (Definizione 3.1, Lez. 40).** Siano $a, b \in \mathbb{R}$ con $a < b$.
- Si chiama **suddivisione** (o *partizione*) dell'intervallo $[a, b]$ un insieme finito di punti:
$$
P = \{x_0, x_1, \dots, x_n\} \subset [a, b] \qquad \text{con } a = x_0 < x_1 < \dots < x_{n-1} < x_n = b.
$$
  I sottointervalli $I_k = [x_{k-1}, x_k]$ ($k = 1, \dots, n$) sono gli intervalli individuati da $P$, e la loro ampiezza è $x_k - x_{k-1}$. L'insieme di tutte le suddivisioni di $[a, b]$ si indica con $\mathcal{D}([a, b])$.
- Date $P, Q \in \mathcal{D}([a, b])$, si dice che $Q$ è **più fine** di $P$ se $P \subset Q$. Date due suddivisioni qualsiasi $P, Q \in \mathcal{D}([a, b])$, l'unione $P \cup Q \in \mathcal{D}([a, b])$ è una suddivisione più fine sia di $P$ sia di $Q$.

**Somme inferiori e superiori di una funzione limitata (Definizione 3.2 e Lemma 3.3, Lez. 40).** Sia $f : [a, b] \to \mathbb{R}$ una funzione **limitata** e $P = \{a = x_0 < x_1 < \dots < x_n = b\} \in \mathcal{D}([a, b])$. Posti, per ogni $k \in \{1, \dots, n\}$:
$$
m_k := \inf_{x \in [x_{k-1}, x_k]} f(x), \qquad M_k := \sup_{x \in [x_{k-1}, x_k]} f(x) \qquad (m_k, M_k \in \mathbb{R} \text{ perché } f \text{ è limitata}),
$$
si definiscono la **somma inferiore** e la **somma superiore** di $f$ relativa alla suddivisione $P$:
$$
s(f, P) := \sum_{k=1}^{n} m_k\,(x_k - x_{k-1}), \qquad S(f, P) := \sum_{k=1}^{n} M_k\,(x_k - x_{k-1}).
$$
Per il **Lemma 3.3 (Lez. 40)**, per ogni $P, Q \in \mathcal{D}([a, b])$:
1. $P \subset Q \implies s(f, P) \le s(f, Q) \le S(f, Q) \le S(f, P)$ *(passando a suddivisioni più fini, le somme inferiori crescono e le somme superiori decrescono)*;
2. $\forall P, Q \in \mathcal{D}([a, b]) : s(f, P) \le S(f, Q)$, cioè gli insiemi $A = \{s(f, P) \mid P \in \mathcal{D}([a, b])\}$ e $B = \{S(f, P) \mid P \in \mathcal{D}([a, b])\}$ sono **separati**.

**Definizione di funzione integrabile secondo Riemann e di integrale di Riemann (Definizione 3.4, Lez. 40).** Sia $f : [a, b] \to \mathbb{R}$ **limitata**. Essa si dice **integrabile secondo Riemann** su $[a, b]$ se gli insiemi delle somme inferiori e superiori sono **contigui**, ossia se esiste un **unico elemento separatore**, equivalente a:
$$
\sup_{P \in \mathcal{D}([a, b])} s(f, P) = \inf_{P \in \mathcal{D}([a, b])} S(f, P).
$$
In tal caso, tale valore comune si chiama **integrale (definito) secondo Riemann** di $f$ su $[a, b]$ e si indica con:
$$
\int_a^b f \qquad \text{oppure} \qquad \int_a^b f(x)\,dx.
$$
L'insieme di tutte le funzioni limitate e integrabili secondo Riemann su $[a, b]$ si indica con $\mathcal{R}([a, b])$.

**Criteri di integrabilità (Teorema 3.5, Lez. 40).** Sia $f : [a, b] \to \mathbb{R}$ **limitata**. Le seguenti condizioni sono equivalenti:
1. $f$ è integrabile secondo Riemann su $[a, b]$;
2. $\forall \varepsilon > 0,\ \exists P_\varepsilon \in \mathcal{D}([a, b])$ tale che $S(f, P_\varepsilon) - s(f, P_\varepsilon) < \varepsilon$;
3. esiste una successione di suddivisioni $(P_n)_{n \in \mathbb{N}} \subset \mathcal{D}([a, b])$ tale che $\displaystyle \lim_{n \to +\infty} \big(S(f, P_n) - s(f, P_n)\big) = 0$.

Inoltre, se vale (3), allora $\displaystyle \lim_{n \to +\infty} s(f, P_n) = \lim_{n \to +\infty} S(f, P_n) = \int_a^b f$.

**Interpretazione geometrica per funzioni positive (Teorema 1.1 e Osservazione 1.2, Lez. 41).** Sia $f : [a, b] \to \mathbb{R}$ limitata e **positiva** ($\forall x \in [a, b] : f(x) \ge 0$), e sia $T(f) := \{(x, y) \in \mathbb{R}^2 \mid a \le x \le b,\ 0 \le y \le f(x)\}$ il **trapezoide** (rettangoloide) associato a $f$. Allora $f \in \mathcal{R}([a, b])$ se e solo se $T(f)$ è misurabile secondo Peano-Jordan, e in tal caso:
$$
m(T(f)) = \int_a^b f(x)\,dx \qquad (\text{area della regione sottesa dal grafico di } f \text{ su } [a, b]).
$$

**Esempi fondamentali (Sezione 2, Lez. 41):**
1. **Funzioni costanti (Esempio 2.1):** Sia $f(x) = c \in \mathbb{R}$ per ogni $x \in [a, b]$. Per ogni $P \in \mathcal{D}([a, b])$ si ha $m_k = M_k = c$, quindi $s(f, P) = S(f, P) = c \sum_{k=1}^n (x_k - x_{k-1}) = c(b - a)$. Dunque $f \in \mathcal{R}([a, b])$ e $\displaystyle \int_a^b c\,dx = c(b - a)$.
2. **Area di un segmento di parabola (Esempio 2.2):** Per $f : [0, b] \to \mathbb{R}$ ($b > 0$) definita da $f(x) = x^2$, usando le suddivisioni equispaziate $P_n = \{k \frac{b}{n} \mid k = 0, \dots, n\}$ e l'identità $\sum_{k=1}^n k^2 = \frac{n(n+1)(2n+1)}{6}$, si ottiene $S(f, P_n) - s(f, P_n) = \frac{b^3}{n} \to 0$, quindi $f \in \mathcal{R}([0, b])$ e $\displaystyle \int_0^b x^2\,dx = \frac{b^3}{3}$.
3. **Non integrabilità della funzione di Dirichlet (Esempio 2.3):** Sia $a < b$ e $f : [a, b] \to \mathbb{R}$ definita da:
$$
f(x) = \begin{cases} 1 & \text{se } x \in \mathbb{Q} \cap [a, b], \\ 0 & \text{se } x \in (\mathbb{R} \setminus \mathbb{Q}) \cap [a, b]. \end{cases}
$$
   Per la densità di $\mathbb{Q}$ e di $\mathbb{R} \setminus \mathbb{Q}$ in $\mathbb{R}$, in ogni sottointervallo $[x_{k-1}, x_k]$ ($x_{k-1} < x_k$) cadono sia razionali sia irrazionali, dunque $m_k = 0$ e $M_k = 1$ per ogni $k$. Ne segue che per **ogni** $P \in \mathcal{D}([a, b])$:
$$
s(f, P) = 0, \qquad S(f, P) = b - a \implies \sup_P s(f, P) = 0 < b - a = \inf_P S(f, P).
$$
   Quindi la funzione di Dirichlet **non è integrabile secondo Riemann** su $[a, b]$ (pur essendo limitata!).

**Restrizione e additività dell'integrale sui sottointervalli (Proposizione 3.1 e Teorema 3.2, Lez. 41).** Sia $f : [a, b] \to \mathbb{R}$ limitata:
- **Proposizione 3.1:** Se $f \in \mathcal{R}([a, b])$, allora per ogni sottointervallo $[c, d] \subset [a, b]$ si ha $f|_{[c, d]} \in \mathcal{R}([c, d])$.
- **Teorema 3.2 (Additività):** Sia $c \in ]a, b[$. Allora:
$$
f \in \mathcal{R}([a, b]) \iff f|_{[a, c]} \in \mathcal{R}([a, c]) \text{ e } f|_{[c, b]} \in \mathcal{R}([c, b]),
$$
  e in tal caso:
$$
\int_a^b f = \int_a^c f + \int_c^b f.
$$

### Proprietà e osservazioni essenziali
- **Due requisiti strutturali della definizione di Riemann:** (1) intervallo $[a, b]$ **chiuso e limitato** ($a < b$); (2) funzione $f$ **limitata** su $[a, b]$ (senza la limitatezza, $m_k$ o $M_k$ sarebbero $\pm\infty$ e le somme inferiori/superiori non sarebbero neppure ben definite in $\mathbb{R}$!).
- **Stima immediata:** per ogni $f \in \mathcal{R}([a, b])$ con $m = \inf_{[a,b]} f$ e $M = \sup_{[a,b]} f$, usando la suddivisione banale $P_0 = \{a, b\}$ si ha $m(b - a) = s(f, P_0) \le \int_a^b f \le S(f, P_0) = M(b - a)$.
- **Indipendenza dal nome della variabile:** in $\int_a^b f(x)\,dx$ la variabile $x$ è muta ($\int_a^b f(x)\,dx = \int_a^b f(t)\,dt$).

> [!tip] Focus Appelli
> **Lista 2, Teorema 13** (criteri di integrabilità, Teorema 3.5 Lez. 40).
> - **Appello 01.09.2023 (`Domanda 1.2`, 4+8+2 punti):** chiede esplicitamente: (a) definizione di funzione integrabile e integrale di Riemann tramite somme inferiori e superiori (non dimenticare mai **"sia $f : [a, b] \to \mathbb{R}$ limitata"** e definire esplicitamente $P$, $m_k$, $M_k$, $s(f,P)$, $S(f,P)$!); (b) enunciato e dimostrazione dei criteri di integrabilità; (c) *(opzionale)* dimostrare che ogni funzione **costante** su un intervallo compatto è integrabile (Esempio 2.1 sopra: $s(f,P) = S(f,P) = c(b-a)$ per ogni $P$).
> - **Appello 03.11.2023 (`Domanda 1.2a`):** richiede di enunciare i criteri di integrabilità come premessa alla dimostrazione dell'integrabilità delle funzioni crescenti.

---

## 34. Integrabilità delle funzioni monotone su un intervallo chiuso e limitato. Funzioni uniformemente continue. Teorema di Heine-Cantor sulla uniforme continuità. Oscillazione di una funzione. Integrabilità delle funzioni continue su un intervallo compatto. Integrabilità delle funzioni limitate su un intervallo compatto con un numero finito di punti di discontinuità. Operazioni sulle funzioni integrabili: monotonia e linearità dell'integrale, integrabilità del prodotto e del valore assoluto e disuguaglianza triangolare per gli integrali. Significato geometrico dell'integrale per funzioni di segno qualunque

**Riferimento:** Lezione 41, Sezioni 4–5 (`FdM Lessons 2025.pdf`, pp. 426–431), Lezione 42, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 432–441) e Lezione 43, Sezione 1 (`FdM Lessons 2025.pdf`, pp. 448–449).

### Definizione / Enunciato formale

**Integrabilità delle funzioni monotone (Teorema 4.1, Lez. 41).** Sia $f : [a, b] \to \mathbb{R}$ una funzione **monotona** (crescente o decrescente). Allora $f$ è automaticamente limitata (compresa tra $f(a)$ e $f(b)$) e **$f$ è integrabile secondo Riemann su $[a, b]$**.

**Funzioni uniformemente continue (Definizione 5.1 e Proposizione 5.4, Lez. 41).** Sia $A \subset \mathbb{R}$ e $f : A \to \mathbb{R}$. La funzione $f$ si dice **uniformemente continua** su $A$ se:
$$
\forall \varepsilon > 0,\ \exists \delta > 0 \text{ tale che } \forall x, y \in A : |x - y| < \delta \implies |f(x) - f(y)| < \varepsilon.
$$
- *Differenza cruciale rispetto alla continuità:* nella continuità puntuale $\delta$ dipende sia da $\varepsilon$ sia dal punto $x_0$ ($\delta = \delta(\varepsilon, x_0)$); nell'uniforme continuità $\delta$ dipende **unicamente da $\varepsilon$** ($\delta = \delta(\varepsilon)$), uniformemente su tutto $A$.
- **Gerarchia di regolarità:**
$$
f \text{ Lipschitziana su } A \implies f \text{ uniformemente continua su } A \implies f \text{ continua su } A.
$$
  Nessuna delle due implicazioni inverse vale in generale!

**Teorema di Heine-Cantor sull'uniforme continuità (Teorema 1.1, Lez. 42).** Sia $A \subset \mathbb{R}$ e $f : A \to \mathbb{R}$:
$$
\Big(A \text{ è compatto e } f \text{ è continua su } A\Big) \implies f \text{ è uniformemente continua su } A.
$$
In particolare, ogni funzione continua su un intervallo chiuso e limitato $[a, b]$ è uniformemente continua su $[a, b]$.

**Oscillazione di una funzione (Definizione 1.2, Proposizione 1.3 e Osservazione 1.4, Lez. 42).** Sia $f : A \to \mathbb{R}$ limitata e $B \subset A$ non vuoto. Si chiama **oscillazione** di $f$ su $B$ il numero reale positivo:
$$
\omega_f(B) := \sup_B f - \inf_B f = \sup_{x, y \in B} |f(x) - f(y)| \ge 0.
$$
- *Proprietà:* $B_1 \subset B_2 \implies \omega_f(B_1) \le \omega_f(B_2)$; se $\forall x, y \in B : |f(x) - f(y)| < \varepsilon$, allora $\omega_f(B) \le \varepsilon$.
- *Legame con le somme di Riemann:* per ogni $P = \{a = x_0 < \dots < x_n = b\} \in \mathcal{D}([a, b])$, posti $I_k = [x_{k-1}, x_k]$, $m_k = \inf_{I_k} f$ e $M_k = \sup_{I_k} f$:
$$
S(f, P) - s(f, P) = \sum_{k=1}^{n} (M_k - m_k)(x_k - x_{k-1}) = \sum_{k=1}^{n} \omega_f(I_k)\,(x_k - x_{k-1}).
$$

**Integrabilità delle funzioni continue e quasi-continue (Teoremi 1.5 e 1.7, Lez. 42):**
- **Teorema 1.5:** Ogni funzione **continua** su un intervallo chiuso e limitato $[a, b]$ è **integrabile secondo Riemann** su $[a, b]$ ($C([a, b]) \subset \mathcal{R}([a, b])$).
- **Teorema 1.7:** Ogni funzione **limitata** su $[a, b]$ che abbia al più un **numero finito di punti di discontinuità** è integrabile secondo Riemann su $[a, b]$. Inoltre, modificare i valori di una funzione integrabile in un numero finito di punti non altera né l'integrabilità né il valore dell'integrale (Osservazione 3.5 e Corollario 3.6, Lez. 42).

**Operazioni sulle funzioni integrabili (Teorema 2.1, Lez. 42).** Siano $f, g \in \mathcal{R}([a, b])$ e $\lambda \in \mathbb{R}$. Allora:
1. **Linearità:** $f + g \in \mathcal{R}([a, b])$ e $\lambda f \in \mathcal{R}([a, b])$, con:
$$
\int_a^b (f + g) = \int_a^b f + \int_a^b g, \qquad \int_a^b (\lambda f) = \lambda \int_a^b f.
$$
2. **Monotonia:** se $\forall x \in [a, b] : f(x) \le g(x)$, allora:
$$
\int_a^b f \le \int_a^b g.
$$
   In particolare, $f \ge 0$ su $[a, b] \implies \int_a^b f \ge 0$.
3. **Prodotto:** $f \cdot g \in \mathcal{R}([a, b])$. *(Attenzione: in generale $\int_a^b (f \cdot g) \neq \left(\int_a^b f\right)\left(\int_a^b g\right)$!)*
4. **Valore assoluto e disuguaglianza triangolare:** $|f| \in \mathcal{R}([a, b])$ (e quindi anche $f^+ = \frac{|f|+f}{2},\ f^- = \frac{|f|-f}{2} \in \mathcal{R}([a, b])$) e vale:
$$
\left|\int_a^b f\right| \le \int_a^b |f|.
$$

**Significato geometrico dell'integrale per funzioni di segno qualunque (Teorema 1.1, Lez. 43).** Sia $f \in \mathcal{R}([a, b])$, e siano:
- $f^+(x) := \max\{f(x), 0\} \ge 0$ (parte positiva) e $T(f^+) = \{(x, y) \in [a, b] \times \mathbb{R} \mid 0 \le y \le f(x)\}$ (regione sopra l'asse $x$);
- $f^-(x) := \max\{-f(x), 0\} \ge 0$ (parte negativa) e $T(f^-) = \{(x, y) \in [a, b] \times \mathbb{R} \mid f(x) \le y \le 0\}$ (regione sotto l'asse $x$, riflessa).

Allora $f = f^+ - f^-$, $f^+, f^- \in \mathcal{R}([a, b])$, $T(f^+)$ e $T(f^-)$ sono misurabili secondo Peano-Jordan e:
$$
\int_a^b f = \int_a^b f^+ - \int_a^b f^- = m\big(T(f^+)\big) - m\big(T(f^-)\big),
$$
cioè l'integrale rappresenta l'**area con segno** (somma algebrica delle aree al di sopra dell'asse $x$ prese con segno $+$ e di quelle al di sotto prese con segno $-$).

### Proprietà e osservazioni essenziali
- **Controesempi sull'uniforme continuità (Osservazioni 5.2–5.3 ed Esempio 5.5, Lez. 41):**
  - *Continua ma NON uniformemente continua:* $f(x) = x^2$ su $\mathbb{R}$ (o su $[0, +\infty[$), oppure $f(x) = 1/x$ su $]0, 1]$ (qui il dominio è limitato ma non chiuso, quindi non compatto!).
  - *Uniformemente continua su un intervallo illimitato:* qualunque funzione Lipschitziana, es. $f(x) = x$, $f(x) = \operatorname{sen} x$, $f(x) = \cos x$ su $\mathbb{R}$; **esempio chiave non Lipschitziano:** $f : [0, +\infty[ \to \mathbb{R}$, $f(x) = \sqrt{x}$ è **uniformemente continua** su $[0, +\infty[$ (perché $|\sqrt{x} - \sqrt{y}| \le \sqrt{|x - y|}$, basta scegliere $\delta = \varepsilon^2$), ma **non è Lipschitziana** in un intorno di $0$ (poiché $f'(x) = \frac{1}{2\sqrt{x}} \to +\infty$ per $x \to 0^+$)!
- **Positività stretta per funzioni continue (Osservazione 1.9, Lez. 42):** Se $f : [a, b] \to \mathbb{R}$ è **continua** e $f \ge 0$ su $[a, b]$, allora:
$$
\int_a^b f = 0 \iff \forall x \in [a, b] : f(x) = 0.
$$
  Equivalentemente, se $f$ è continua, $f \ge 0$ e non identicamente nulla ($\exists x_0 \in [a, b] : f(x_0) > 0$), allora $\int_a^b f > 0$ (per permanenza del segno!). *Nota:* senza la continuità ciò è falso (es. $f(x) = 0$ per $x \neq 0$, $f(0) = 1$ su $[-1, 1]$ ha integrale $0$ pur non essendo nulla!).
- **Discontinuità infinite ma integrabili (Esempio 4.2, Lez. 41):** esistono funzioni integrabili con infiniti punti di discontinuità, per esempio una funzione monotona a gradini con infiniti salti su $[0, 1]$.

> [!tip] Focus Appelli
> **Lista 2, Teoremi 14, 15 e 16** (tutti con dimostrazione: integrabilità delle funzioni monotone, Teorema di Heine-Cantor, integrabilità delle funzioni continue su compatto!).
> - **Appelli 03.11.2023, 23.01.2025 A/B, 19.02.2026 (`Domanda 1.2`):** dimostrazione dell'integrabilità di una funzione crescente + domande opzionali ricorrenti:
>   1. *Dare un esempio di funzione discontinua che è integrabile secondo Riemann (giustificando):* $f(x) = \operatorname{sgn}(x)$ su $[-1, 1]$, oppure $f(x) = \lfloor x \rfloor$ su $[0, 2]$, oppure una funzione a gradini crescente: è crescente su un intervallo chiuso e limitato, quindi integrabile per il Teorema 4.1 (e ha anche un numero finito di discontinuità).
>   2. *Se $f : [a, b] \to \mathbb{R}$ è crescente, cosa si può dire di $\frac{1}{b-a}\int_a^b f$ rispetto a $f(a)$ e $f(b)$?* Poiché $\forall x \in [a, b] : f(a) \le f(x) \le f(b)$, per monotonia dell'integrale si ha $f(a) \le \frac{1}{b-a}\int_a^b f \le f(b)$.
> - **Appelli 19.02.2024 A/B (`Domanda 1.2`):** definizione di uniforme continuità + dimostrazione di Heine-Cantor + *(opzionale)* esempio di funzione uniformemente continua su un intervallo illimitato (es. $f(x) = \operatorname{sen} x$ su $\mathbb{R}$, Lipschitziana con $L=1$, oppure $f(x) = \sqrt{x}$ su $[0, +\infty[$!).
> - **Appello 05.07.2023 (`Domanda 1.3b`):** se $f : [-1, 1] \to \mathbb{R}$ è continua e non identicamente nulla, allora $\int_{-1}^1 |f(x)|\,dx > 0$ (per l'Osservazione 1.9 della Lez. 42, applicata a $|f| \ge 0$ continua e non nulla!).

---

## 35. Teorema della media integrale. Funzioni localmente integrabili e integrale orientato. Funzione integrale. Primo teorema fondamentale del calcolo. Funzioni primitive. Esistenza di primitive di funzioni continue. "Unicità" della primitiva a meno di costanti. Secondo teorema fondamentale del calcolo. Integrale indefinito

**Riferimento:** Lezione 43, Sezioni 3–4 (`FdM Lessons 2025.pdf`, pp. 451–455) e Lezione 44, Sezioni 1–2 e 5.1 (`FdM Lessons 2025.pdf`, pp. 459–464, 471–472).

### Definizione / Enunciato formale

**Media integrale e Teorema della media integrale (Definizione 3.1, Teorema 3.2 e Osservazione 3.3, Lez. 43).** Sia $f \in \mathcal{R}([a, b])$ ($a < b$).
- Si chiama **media integrale** (o *valor medio*) di $f$ su $[a, b]$ il numero reale:
$$
\mu(f; [a, b]) := \frac{1}{b - a} \int_a^b f.
$$
- **Teorema della media integrale (Teorema 3.2, Lez. 43):** Siano $m = \inf_{[a, b]} f$ e $M = \sup_{[a, b]} f$.
  1. *(Parte 1 — per ogni $f \in \mathcal{R}([a, b])$):*
$$
m \le \frac{1}{b - a} \int_a^b f \le M.
$$
  2. *(Parte 2 — se in più $f$ è **continua** su $[a, b]$):* esiste almeno un punto $c \in [a, b]$ (anzi si può scegliere $c \in ]a, b[$, Osservazione 3.3) tale che:
$$
f(c) = \frac{1}{b - a} \int_a^b f \qquad \Longleftrightarrow \qquad \int_a^b f = f(c)(b - a).
$$

**Funzioni localmente integrabili e integrale orientato (Definizione 4.1 e Proposizione 4.3, Lez. 43).** Sia $I \subset \mathbb{R}$ un intervallo qualunque.
- Una funzione $f : I \to \mathbb{R}$ si dice **localmente integrabile secondo Riemann** su $I$ se per ogni $\alpha, \beta \in I$ con $\alpha < \beta$, la restrizione $f|_{[\alpha, \beta]}$ è limitata e appartiene a $\mathcal{R}([\alpha, \beta])$.
- Data $f : I \to \mathbb{R}$ localmente integrabile e due punti **qualunque** $\alpha, \beta \in I$, si definisce l'**integrale orientato**:
$$
\int_\alpha^\beta f := \begin{cases}
\displaystyle \int_\alpha^\beta f & \text{se } \alpha < \beta, \\[6pt]
0 & \text{se } \alpha = \beta, \\[6pt]
\displaystyle -\int_\beta^\alpha f & \text{se } \alpha > \beta.
\end{cases}
$$
- **Proprietà dell'integrale orientato (Proposizione 4.3, Lez. 43):** per ogni $\alpha, \beta, \gamma \in I$ (in **qualunque** ordine!):
  1. $\displaystyle \int_\alpha^\beta f = -\int_\beta^\alpha f$;
  2. **Additività di Chasles:** $\displaystyle \int_\alpha^\beta f = \int_\alpha^\gamma f + \int_\gamma^\beta f$;
  3. **Linearità:** $\displaystyle \int_\alpha^\beta (f + g) = \int_\alpha^\beta f + \int_\alpha^\beta g$ e $\displaystyle \int_\alpha^\beta (\lambda f) = \lambda \int_\alpha^\beta f$;
  4. **Disuguaglianza triangolare orientata:** $\displaystyle \left|\int_\alpha^\beta f\right| \le \left|\int_\alpha^\beta |f|\right|$.

**Funzione integrale (Definizione 4.5 e Osservazione 4.6, Lez. 43).** Sia $I \subset \mathbb{R}$ un intervallo, $f : I \to \mathbb{R}$ localmente integrabile su $I$, e $a \in I$ fissato. Si chiama **funzione integrale** di $f$ di **punto iniziale** $a$ la funzione $F : I \to \mathbb{R}$ definita da:
$$
F(x) := \int_a^x f = \int_a^x f(t)\,dt \qquad \forall x \in I.
$$
Si ha subito $F(a) = 0$ e, per ogni $\alpha, \beta \in I$, $\displaystyle \int_\alpha^\beta f = F(\beta) - F(\alpha)$.

**Primo Teorema Fondamentale del Calcolo (Teorema 1.1 e Osservazione 1.2, Lez. 44).** Sia $I \subset \mathbb{R}$ un intervallo, $f : I \to \mathbb{R}$ localmente integrabile su $I$, $a \in I$, e $F : I \to \mathbb{R}$ la funzione integrale $F(x) = \int_a^x f$. Allora:
1. $F$ è **continua** su tutto $I$ (anzi localmente Lipschitziana su ogni compatto contenuto in $I$);
2. in ogni punto $x_0 \in I$ in cui $f$ è **continua**, $F$ è **derivabile** in $x_0$ e vale:
$$
F'(x_0) = f(x_0).
$$
In particolare, se $f$ è continua su tutto $I$, allora $F \in C^1(I)$ e $\forall x \in I : F'(x) = f(x)$.

**Primitive, esistenza e "unicità" a meno di costanti (Definizione 2.1, Corollario 2.2, Proposizione 2.4, Lez. 44).** Sia $I \subset \mathbb{R}$ un **intervallo** e $f : I \to \mathbb{R}$.
- **Definizione di primitiva (Definizione 2.1):** Una funzione $F : I \to \mathbb{R}$ si dice **primitiva** di $f$ in $I$ se $F$ è **derivabile** in $I$ e:
$$
\forall x \in I : F'(x) = f(x).
$$
- **Esistenza (Corollario 2.2):** Ogni funzione **continua** su un intervallo $I$ ammette almeno una primitiva in $I$ (precisamente, per ogni $a \in I$, la funzione integrale $F(x) = \int_a^x f$ è una primitiva di $f$ in $I$, per il 1° TFC).
- **"Unicità" a meno di costanti (Proposizione 2.4 e Osservazione 2.5):** Se $F, G : I \to \mathbb{R}$ sono due primitive di $f$ sull'**intervallo** $I$, allora esiste $c \in \mathbb{R}$ tale che:
$$
\forall x \in I : G(x) = F(x) + c.
$$
  Pertanto, nota una primitiva $F$, l'insieme di tutte le primitive di $f$ su $I$ è $\{F + c \mid c \in \mathbb{R}\}$.

**Secondo Teorema Fondamentale del Calcolo (Teorema 2.6 e Teorema 5.1, Lez. 44).**
- **Versione standard (Teorema 2.6):** Sia $I \subset \mathbb{R}$ un intervallo, $f : I \to \mathbb{R}$ **continua** e $F : I \to \mathbb{R}$ una qualunque primitiva di $f$ in $I$. Allora:
$$
\forall \alpha, \beta \in I : \int_\alpha^\beta f = F(\beta) - F(\alpha) = \big[F(x)\big]_\alpha^\beta.
$$
- **Versione rafforzata (Teorema 5.1):** L'ipotesi di continuità si indebolisce a $f \in \mathcal{R}([a, b])$ (limitata e integrabile secondo Riemann su $[a, b]$) dotata di una primitiva $F : [a, b] \to \mathbb{R}$: vale ugualmente $\int_a^b f = F(b) - F(a)$.

**Integrale indefinito (Definizione 2.9 e Osservazione 2.10, Lez. 44).** Sia $f : I \to \mathbb{R}$ definita su un intervallo $I$. Si chiama **integrale indefinito** di $f$ l'insieme di tutte le primitive di $f$ in $I$, indicato con:
$$
\int f(x)\,dx = F(x) + c \qquad (c \in \mathbb{R},\text{ dove } F \text{ è una primitiva di } f \text{ su } I).
$$
Se il dominio naturale $A$ di $f$ è unione di più intervalli disgiunti, la notazione $\int f(x)\,dx$ va intesa su **ciascun singolo intervallo** del dominio (con una costante potenzialmente diversa su ogni intervallo!).

### Proprietà e osservazioni essenziali
- **Esistenza di primitive — continuità è sufficiente ma NON necessaria (Osservazione 2.3, Lez. 44):**
  - *Funzione discontinua che ammette primitiva:* $F(x) = x^2 \operatorname{sen}(1/x)$ per $x \neq 0$, $F(0) = 0$ è derivabile su tutto $\mathbb{R}$, quindi la sua derivata $f(x) = 2x \operatorname{sen}(1/x) - \cos(1/x)$ ($x \neq 0$), $f(0) = 0$ ammette primitiva su $\mathbb{R}$ pur avendo una discontinuità di **seconda specie** in $0$!
  - *Funzione che NON ammette primitiva su un intervallo:* qualunque funzione con una **discontinuità di prima specie (di salto) o eliminabile** in un punto interno, es. $f(x) = \operatorname{sgn}(x)$ su $[-1, 1]$ (oppure $f(x) = 0$ per $x \neq 0$, $f(0) = 1$). Infatti, per il criterio di derivabilità (Lez. 31, Oss. 1.12), una derivata $F'$ non può avere discontinuità di prima specie né eliminabili!
- **Controesempio all'unicità su domini non intervalli:** su $A = \mathbb{R}^* = ]-\infty, 0[ \cup ]0, +\infty[$, la funzione $f(x) = 1/x$ ammette le due primitive $F(x) = \log|x|$ e
$$
G(x) = \begin{cases} \log x & \text{se } x > 0, \\ \log(-x) - 1 & \text{se } x < 0, \end{cases}
$$
  la cui differenza $G(x) - F(x)$ vale $0$ per $x > 0$ e $-1$ per $x < 0$ (**non è costante** su $A$, perché $A$ non è un intervallo e non vale il criterio di costanza!).
- **Proprietà qualitative della funzione integrale $F(x) = \int_a^x f$:** se $f$ è continua su $I$:
  - $f \ge 0 \implies F' = f \ge 0 \implies F$ è **crescente** (e $F(x) \ge 0$ per $x > a$, $F(x) \le 0$ per $x < a$);
  - $f$ crescente $\implies F' = f$ crescente $\implies F$ è **convessa** su $I$!

> [!tip] Focus Appelli
> **Lista 1, Teoremi 18, 19, 20 e 21** (tutti e 4 con dimostrazione: Media integrale, 1° TFC, Unicità primitiva a meno di costanti, 2° TFC!). Questo è uno dei nuclei più interrogati all'esame:
> - **Media integrale (`18.01.2023 A`, `19.04.2024`, `13.02.2025`):**
>   - Se $f : [a, b] \to \mathbb{R}$ è continua e $\int_a^b f = 0$, allora $\exists c \in [a, b]$ tale che $f(c) = 0$ (l'equazione $f(x) = 0$ ha almeno una soluzione in $[a, b]$!).
>   - Se $f : \mathbb{R} \to \mathbb{R}$ è continua e $\int_{-1}^2 f = 6$, allora $\exists c \in [-1, 2]$ tale che $f(c) = \frac{6}{2 - (-1)} = 2$.
>   - Affinché per $f$ continua su $[1, 4]$ esista sicuramente $c \in [1, 4]$ con $f(c) = 3$, basta che $\int_1^4 f = 3(4 - 1) = 9$.
> - **Funzione integrale & 1° TFC (`07.02.2023 B`, `01.09.2023`, `19.02.2024 A/B`, `12.06.2024`, `04.11.2024`, `08.04.2025`, `03.06.2025`, `19.01.2026`):**
>   - *Si può definire $F(x) = \int_1^x f$ per $f(x) = \operatorname{sgn}(x)$ o $f(x) = \lfloor x \rfloor$?* **Sì**, perché sono monotone (e hanno un numero finito di discontinuità su ogni compatto), quindi **localmente integrabili** su $\mathbb{R}$! (La continuità di $f$ serve per la *derivabilità* di $F$, non per la sua *definizione*!)
>   - *Se $f$ è continua e positiva (risp. crescente) su $I$, cosa si può dire di $F$?* $F$ è crescente (risp. $F' = f$ è crescente, dunque $F$ è **convessa**!).
>   - *Studio di $F(x) = \int_1^x |\operatorname{sen} t|\,dt$ o $\int_1^x |\cos t|\,dt$:* $F \in C^1(\mathbb{R})$, $F(1) = 0$, $F'(x) = |\operatorname{sen} x| \ge 0$ con zeri isolati $\implies F$ è **strettamente crescente** su $\mathbb{R}$, positiva per $x > 1$ e negativa per $x < 1$.
> - **Primitive (`12.06.2023`, `13.09.2024`, `02.09.2025`):** vengono puntualmente chiesti (a) definizione di primitiva, (b) condizione sufficiente di esistenza (continuità su un intervallo, tramite $F(x) = \int_a^x f$ e 1° TFC), (c) esempio di funzione senza primitiva ($\operatorname{sgn}(x)$ su $[-1, 1]$), (d) controesempio su unione di due intervalli disgiunti ($1/x$ su $\mathbb{R}^*$).

---

## 36. Metodi di integrazione: decomposizione in somma; per parti e per sostituzione. Integrali definiti di funzioni pari e dispari

**Riferimento:** Lezione 44, Sezioni 3–4 (`FdM Lessons 2025.pdf`, pp. 464–470) e Lezione 45, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 475–482).

### Definizione / Enunciato formale

**Elenco degli integrali indefiniti immediati (Sezione 3, Lez. 44):**
- $\displaystyle \int x^\alpha\,dx = \frac{x^{\alpha+1}}{\alpha+1} + c$ ($\alpha \in \mathbb{R} \setminus \{-1\}$), $\qquad \displaystyle \int \frac{1}{x}\,dx = \log|x| + c$;
- $\displaystyle \int e^x\,dx = e^x + c$, $\qquad \displaystyle \int a^x\,dx = \frac{a^x}{\log a} + c$ ($a > 0,\ a \neq 1$);
- $\displaystyle \int \operatorname{sen} x\,dx = -\cos x + c$, $\qquad \displaystyle \int \cos x\,dx = \operatorname{sen} x + c$;
- $\displaystyle \int \frac{1}{\cos^2 x}\,dx = \operatorname{tg} x + c$, $\qquad \displaystyle \int \frac{1}{\operatorname{sen}^2 x}\,dx = -\operatorname{cotg} x + c$;
- $\displaystyle \int \frac{1}{1 + x^2}\,dx = \operatorname{arctg} x + c$, $\qquad \displaystyle \int \frac{1}{\sqrt{1 - x^2}}\,dx = \operatorname{arcsen} x + c$;
- $\displaystyle \int \operatorname{senh} x\,dx = \cosh x + c$, $\qquad \displaystyle \int \cosh x\,dx = \operatorname{senh} x + c$;
- $\displaystyle \int \frac{1}{\sqrt{x^2 + 1}}\,dx = \operatorname{settsenh} x + c = \log\big(x + \sqrt{x^2 + 1}\big) + c$, $\qquad \displaystyle \int \frac{1}{\sqrt{x^2 - 1}}\,dx = \operatorname{settcosh} x + c = \log\big(x + \sqrt{x^2 - 1}\big) + c$ ($x > 1$).

**1. Metodo di decomposizione in somma (Sezione 4.1, Lez. 44).** Per linearità della derivazione e dell'integrale, se $f_1, \dots, f_n$ ammettono primitiva su $I$ e $\lambda_1, \dots, \lambda_n \in \mathbb{R}$:
$$
\int \left(\sum_{k=1}^{n} \lambda_k f_k(x)\right) dx = \sum_{k=1}^{n} \lambda_k \int f_k(x)\,dx, \qquad \int_a^b \left(\sum_{k=1}^{n} \lambda_k f_k(x)\right) dx = \sum_{k=1}^{n} \lambda_k \int_a^b f_k(x)\,dx.
$$

**2. Integrazione per parti (Sezione 4.2, Lez. 44).** Siano $f, g : I \to \mathbb{R}$ derivabili (di classe $C^1(I)$ per l'integrale definito). Dalla regola di derivazione del prodotto $(fg)' = f'g + fg'$ seguono:
- *Integrale indefinito:*
$$
\int f(x)\,g'(x)\,dx = f(x)g(x) - \int f'(x)\,g(x)\,dx.
$$
  ($f$ si chiama **fattore finito**, $g'$ si chiama **fattore differenziale**.)
- *Integrale definito ($a, b \in I$):*
$$
\int_a^b f(x)\,g'(x)\,dx = \big[f(x)g(x)\big]_a^b - \int_a^b f'(x)\,g(x)\,dx.
$$

**3. Integrazione per sostituzione (Sezione 1, Lez. 45).** Siano $I, J \subset \mathbb{R}$ intervalli, $f : I \to \mathbb{R}$ dotata di primitiva $F$ in $I$ (continua per la versione definita) e $\varphi : J \to I$ derivabile in $J$ (di classe $C^1(J)$ per la versione definita).
- **Prima formula (sostituzione diretta, $x = \varphi(t)$, eq. 45.2):**
$$
\int f(\varphi(t))\,\varphi'(t)\,dt = \left[\int f(x)\,dx\right]_{x = \varphi(t)}, \qquad \int_\alpha^\beta f(\varphi(t))\,\varphi'(t)\,dt = \int_{\varphi(\alpha)}^{\varphi(\beta)} f(x)\,dx \quad (\alpha, \beta \in J).
$$
- **Seconda formula (sostituzione inversa, eq. 45.3):** se in più $\varphi : J \to I$ è **bigettiva** (e dunque invertibile con inversa $\varphi^{-1} : I \to J$):
$$
\int f(x)\,dx = \left[\int f(\varphi(t))\,\varphi'(t)\,dt\right]_{t = \varphi^{-1}(x)}, \qquad \int_a^b f(x)\,dx = \int_{\varphi^{-1}(a)}^{\varphi^{-1}(b)} f(\varphi(t))\,\varphi'(t)\,dt \quad (a, b \in I).
$$
- **Forma operativa $t = \psi(x)$:** se l'integrando ha forma $g(x, \psi(x))$ con $\psi : I \to J$ bigettiva e $\varphi = \psi^{-1}$ derivabile, si pone $t = \psi(x) \iff x = \varphi(t)$, $dx = \varphi'(t)\,dt$, cambiando gli estremi da $[a, b]$ a $[\psi(a), \psi(b)]$.

**4. Integrali definiti di funzioni pari e dispari (Proposizione 2.1, Lez. 45).** Sia $a > 0$ e $f \in \mathcal{R}([-a, a])$. Allora:
$$
\int_{-a}^{a} f(x)\,dx = \begin{cases}
0 & \text{se } f \text{ è dispari } (\forall x \in [-a, a] : f(-x) = -f(x)), \\[6pt]
\displaystyle 2 \int_0^a f(x)\,dx & \text{se } f \text{ è pari } (\forall x \in [-a, a] : f(-x) = f(x)).
\end{cases}
$$

### Proprietà e osservazioni essenziali
- **Pattern classici di integrazione per parti (Esempi 4.2–4.3, Lez. 44):**
  - $\int P(x)\,e^{\alpha x}\,dx$, $\int P(x)\operatorname{sen}(\alpha x)\,dx$, $\int P(x)\cos(\alpha x)\,dx$: scegliere il polinomio $P(x)$ come fattore finito ($f$) e l'esponenziale/trigonometrica come fattore differenziale ($g'$).
  - $\int P(x)\log x\,dx$, $\int \log x\,dx = x(\log x - 1) + c$, $\int \operatorname{arctg} x\,dx$, $\int \operatorname{arcsen} x\,dx$: scegliere $\log x$ / $\operatorname{arctg} x$ / $\operatorname{arcsen} x$ come fattore finito ($f$) e $P(x)$ (o $1 = Dx$) come fattore differenziale ($g'$).
  - *Integrazione per parti ciclica (doppia):* $\int e^{ax}\cos(bx)\,dx$, $\int e^{ax}\operatorname{sen}(bx)\,dx$, $\int \cos^2 x\,dx$, $\int \operatorname{sen}^2 x\,dx$ — integrando per parti si ricava l'integrale di partenza al secondo membro e lo si risolve come equazione algebrica!
- **Cambio degli estremi negli integrali definiti per sostituzione:** quando si usa la sostituzione su un integrale definito, **o** si cambiano gli estremi ($a \mapsto \varphi^{-1}(a)$, $b \mapsto \varphi^{-1}(b)$) **oppure** si torna prima alla variabile $x$ e si valutano gli estremi originali $a, b$: **mai** mescolare gli estremi vecchi con la variabile nuova!
- **Sostituzione lineare immediata:** per $a \neq 0$, $\displaystyle \int f(ax + b)\,dx = \frac{1}{a}\left[\int f(y)\,dy\right]_{y = ax + b}$.

> [!tip] Focus Appelli
> - **Integrali di funzioni dispari (`05.07.2023`, `Domanda 1.3a`):** dimostrare che se $f : [-1, 1] \to \mathbb{R}$ è continua e dispari, allora $\int_{-1}^1 f = 0$ (spezzare $\int_{-1}^0 + \int_0^1$ e applicare la sostituzione $x = -t$ su $[-1, 0]$!).
> - **Calcolo integrale (`Esercizio 2.4` / `2.3`, 12 punti in OGNI appello!):** quasi tutti gli appelli combinano **prima sostituzione e poi per parti** (es. $\int_{-1}^{1/2} e^{\sqrt{2x+3}}\,dx$, $\int_0^{\pi^2/4} \cos(\sqrt{x})\,dx$, $\int \operatorname{sen}^2(3x-2)\,dx$, $\int e^x(1+e^x)\log(1+e^x)\,dx$), oppure **per parti puro** ($\int \log(1+x^2)\,dx$, $\int x^3 \log x\,dx$, $\int e^x \operatorname{sen}(2x)\,dx$, $\int_0^1 e^x(x^2-x)\,dx$). Controllare sempre se nell'integrale indefinito si è scritto $+ c$!

---

## 37. Integrali di funzioni razionali e riconducibili a funzioni razionali

**Riferimento:** Lezione 46, Sezioni 1–2 (`FdM Lessons 2025.pdf`, pp. 484–494).

### Definizione / Enunciato formale

**Riduzione al caso $\deg(p) < \deg(q)$ (Sezione 1, eq. 46.1, Lez. 46).** Per calcolare $\displaystyle \int \frac{p(x)}{q(x)}\,dx$ con $p, q$ polinomi, se $\deg(p) \ge \deg(q)$ si effettua anzitutto la **divisione euclidea tra polinomi**:
$$
p(x) = q(x)\,d(x) + r(x) \qquad \text{con } \deg(r) < \deg(q),
$$
ottenendo:
$$
\int \frac{p(x)}{q(x)}\,dx = \int d(x)\,dx + \int \frac{r(x)}{q(x)}\,dx,
$$
dove $\int d(x)\,dx$ è l'integrale immediato di un polinomio e nel secondo termine il numeratore ha grado strettamente minore del denominatore.

**Caso 1 — Denominatore di grado 1 ($\deg(q) = 1$, $\deg(p) = 0$).** Per $q(x) = ax + b$ ($a \neq 0$) e $p(x) = m \in \mathbb{R}$:
$$
\int \frac{m}{ax + b}\,dx = \frac{m}{a}\log|ax + b| + c.
$$

**Caso 2 — Denominatore di grado 2 ($\deg(q) = 2$, $\deg(p) \le 1$).** Siano $q(x) = ax^2 + bx + c$ ($a \neq 0$) e $p(x) = mx + n$, con discriminante $\Delta = b^2 - 4ac$.
1. **$\Delta > 0$ (due radici reali distinte $x_1 \neq x_2$):** esistono unici $A, B \in \mathbb{R}$ (ottenuti per principio di identità dei polinomi) tali che:
$$
\frac{mx + n}{a(x - x_1)(x - x_2)} = \frac{A}{x - x_1} + \frac{B}{x - x_2} \implies \int \frac{p(x)}{q(x)}\,dx = A\log|x - x_1| + B\log|x - x_2| + c.
$$
2. **$\Delta = 0$ (una radice reale doppia $x_0 = -\frac{b}{2a}$):** esistono unici $A, B \in \mathbb{R}$ ($A = \frac{m}{a},\ B = \frac{mx_0 + n}{a}$) tali che:
$$
\frac{mx + n}{a(x - x_0)^2} = \frac{A}{x - x_0} + \frac{B}{(x - x_0)^2} \implies \int \frac{p(x)}{q(x)}\,dx = A\log|x - x_0| - \frac{B}{x - x_0} + c.
$$
3. **$\Delta < 0$ (nessuna radice reale):** si scompone formando la derivata $q'(x) = 2ax + b$ al numeratore con $A = \frac{m}{2a}$ e $B = n - \frac{mb}{2a}$:
$$
\int \frac{mx + n}{ax^2 + bx + c}\,dx = \frac{m}{2a}\log|ax^2 + bx + c| + \left(n - \frac{mb}{2a}\right)\int \frac{1}{ax^2 + bx + c}\,dx.
$$
   Il secondo integrale si calcola **completando il quadrato** al denominatore:
$$
ax^2 + bx + c = \frac{-\Delta}{4a}\left[\left(\frac{2ax + b}{\sqrt{-\Delta}}\right)^2 + 1\right] \implies \int \frac{1}{ax^2 + bx + c}\,dx = \frac{2}{\sqrt{-\Delta}}\operatorname{arctg}\!\left(\frac{2ax + b}{\sqrt{-\Delta}}\right) + c.
$$

**Integrali riconducibili a funzioni razionali (Sezione 2, Lez. 46).** Sia $R$ una funzione razionale (rapporto di polinomi):
1. **Tipo 1 — Funzioni razionali di esponenziali $\displaystyle \int R(e^{\lambda x})\,dx$ ($\lambda \neq 0$):**
   sostituzione $t = e^{\lambda x} \iff x = \frac{1}{\lambda}\log t = \varphi(t)$, $\varphi'(t) = \frac{1}{\lambda t}$:
$$
\int R(e^{\lambda x})\,dx = \left[\int R(t)\,\frac{1}{\lambda t}\,dt\right]_{t = e^{\lambda x}}.
$$
2. **Tipo 2 — Funzioni razionali di $\operatorname{sen}^2 x,\ \cos^2 x,\ \operatorname{sen} x \cos x$:**
   usando $\cos^2 x = \frac{1}{1+\operatorname{tg}^2 x}$, $\operatorname{sen}^2 x = \frac{\operatorname{tg}^2 x}{1+\operatorname{tg}^2 x}$, $\operatorname{sen} x \cos x = \frac{\operatorname{tg} x}{1+\operatorname{tg}^2 x}$, si pone $t = \operatorname{tg} x \iff x = \operatorname{arctg} t = \varphi(t)$ ($\varphi : \mathbb{R} \to ]-\pi/2, \pi/2[$), $\varphi'(t) = \frac{1}{1 + t^2}$:
$$
\int R(\operatorname{sen}^2 x, \cos^2 x, \operatorname{sen} x \cos x)\,dx = \left[\int R\!\left(\frac{t^2}{1+t^2}, \frac{1}{1+t^2}, \frac{t}{1+t^2}\right)\frac{1}{1 + t^2}\,dt\right]_{t = \operatorname{tg} x}.
$$
3. **Tipo 3 — Funzioni razionali generali di $\operatorname{sen} x$ e $\cos x$ (formule parametriche):**
   si pone $t = \operatorname{tg}\!\left(\frac{x}{2}\right) \iff x = 2\operatorname{arctg} t = \varphi(t)$ ($\varphi : \mathbb{R} \to ]-\pi, \pi[$), $\varphi'(t) = \frac{2}{1 + t^2}$, con $\operatorname{sen} x = \frac{2t}{1 + t^2}$ e $\cos x = \frac{1 - t^2}{1 + t^2}$:
$$
\int R(\operatorname{sen} x, \cos x)\,dx = \left[\int R\!\left(\frac{2t}{1+t^2}, \frac{1 - t^2}{1+t^2}\right)\frac{2}{1 + t^2}\,dt\right]_{t = \operatorname{tg}(x/2)}.
$$

### Proprietà e osservazioni essenziali
- **Controllo rapido del caso $\Delta < 0$:** poiché $a \neq 0$ e $\Delta < 0$, il polinomio $ax^2 + bx + c$ ha segno costante uguale al segno di $a$ su tutto $\mathbb{R}$; se $a > 0$, si può scrivere $\log(ax^2 + bx + c)$ senza valore assoluto.
- **Scelta intelligente nelle funzioni trigonometriche:** prima di applicare le formule parametriche $t = \operatorname{tg}(x/2)$ (Tipo 3), verificare sempre se vale una sostituzione più semplice ($y = \operatorname{sen} x$, $y = \cos x$, oppure Tipo 2 con $t = \operatorname{tg} x$)!
- **Attenzione ai domini di $\operatorname{arctg}$:** nel Tipo 2 la sostituzione $x = \operatorname{arctg} t$ ha immagine $]-\pi/2, \pi/2[$ (non $]-1, 1[$!); nel Tipo 3 $x = 2\operatorname{arctg} t$ ha immagine $]-\pi, \pi[$.

> [!tip] Focus Appelli
> Tutti i casi di questa lezione compaiono negli `Esercizio 2.4` d'esame:
> - **Divisione euclidea + $\Delta < 0$:** $\int \frac{x^3 + 2x + 1}{x^2 + 1}\,dx$ (Appello 03.06.2025: $x^3 + 2x + 1 = x(x^2 + 1) + x + 1$, che dà $\frac{x^2}{2} + \frac{1}{2}\log(x^2+1) + \operatorname{arctg} x + c$).
> - **Fratti semplici con $\Delta > 0$:** $\int \frac{x+1}{x^2 - 10x + 21}\,dx$ (Appello 13.09.2024, identico all'Esempio 1.3 della Lez. 46!), $\int \frac{x+3}{x^2 + x - 2}\,dx$ (Appello 01.09.2023).
> - **Tipo 1 ($t = e^x$):** $\int \frac{1}{1 + e^x}\,dx$ (Appello 12.06.2024, identico all'Esempio 2.1.2 Lez. 46!), $\int_0^1 \frac{1}{e^x + e^{-x}}\,dx$, $\int_0^1 \frac{1}{e^x + 4e^{-x}}\,dx$, $\int_0^1 \frac{1}{e^x + 2e^{-x}}\,dx$ (Appelli 18.01.2023 A/B e 05.07.2023: moltiplicando sopra e sotto per $e^x$ e ponendo $t = e^x$ si ottiene $\int_1^e \frac{1}{t^2 + k}\,dt$, ricondotto subito ad $\operatorname{arctg}$!).

---

## 38. Definizione di integrali impropri su vari intervalli: semiaperti a destra, semiaperti a sinistra e aperti. Integrabilità della funzione $1/x^p$ ($p > 0$). Linearità e monotonia dell'integrale improprio. Criteri di confronto per integrali impropri. Funzioni assolutamente integrabili in senso improprio. Criterio integrale per serie numeriche

**Riferimento:** Lezione 47, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 495–504) e Lezione 48, Sezioni 1–3 (`FdM Lessons 2025.pdf`, pp. 505–511).

### Definizione / Enunciato formale

**Definizione di integrale improprio (o in senso generalizzato) (Definizione 2.1, Lez. 47).** Sia $I \subset \mathbb{R}$ un intervallo e $f : I \to \mathbb{R}$ **localmente integrabile secondo Riemann** su $I$ (cioè $\forall \alpha, \beta \in I,\ \alpha < \beta : f|_{[\alpha, \beta]} \in \mathcal{R}([\alpha, \beta])$).
1. **Intervallo semiaperto a destra $I = [a, b[$** con $a \in \mathbb{R}$, $b \in \mathbb{R} \cup \{+\infty\}$, $a < b$:
   se esiste $\ell \in \overline{\mathbb{R}}$ tale che $\displaystyle \lim_{\beta \to b^-} \int_a^\beta f = \ell$, tale limite si dice **integrale improprio** di $f$ su $[a, b[$ e si indica con $\displaystyle \int_a^b f = \int_a^b f(x)\,dx$.
2. **Intervallo semiaperto a sinistra $I = ]a, b]$** con $a \in \mathbb{R} \cup \{-\infty\}$, $b \in \mathbb{R}$, $a < b$:
   se esiste $\ell \in \overline{\mathbb{R}}$ tale che $\displaystyle \lim_{\alpha \to a^+} \int_\alpha^b f = \ell$, tale limite si dice **integrale improprio** di $f$ su $]a, b]$ e si indica con $\displaystyle \int_a^b f$.
   - *Classificazione nei casi (1) e (2):* se $\ell \in \mathbb{R}$ (limite finito), $f$ si dice **integrabile in senso improprio** su $I$ (o l'integrale è **convergente**); se $\ell = \pm\infty$, l'integrale è **divergente**; se il limite non esiste, l'integrale è **indeterminato**.
3. **Intervallo aperto $I = ]a, b[$** con $a, b \in \overline{\mathbb{R}}$, $a < b$:
   fissato un qualunque $c \in ]a, b[$, se esistono **entrambi** gli integrali impropri $\int_a^c f$ (su $]a, c]$) e $\int_c^b f$ (su $[c, b[$) e **non** danno luogo alla forma indeterminata $(+\infty) + (-\infty)$ (o $(-\infty) + (+\infty)$), allora si pone:
$$
\int_a^b f := \int_a^c f + \int_c^b f
$$
   *(valore indipendente dalla scelta di $c \in ]a, b[$)*. Se entrambi sono finiti, $f$ si dice **integrabile in senso improprio** su $I$.

**Caratterizzazione tramite funzione integrale / primitiva (Osservazioni 2.3 e 2.4, Lez. 47).** Sia $F : I \to \mathbb{R}$ una funzione integrale di $f$ (oppure una qualunque primitiva di $f$ se $f$ è continua su $I$). Per tutti e tre i tipi di intervallo di estremi $a < b$ in $\overline{\mathbb{R}}$, esiste $\int_a^b f \iff$ esistono i limiti $F(b^-) = \lim_{\beta \to b^-} F(\beta)$ e $F(a^+) = \lim_{\alpha \to a^+} F(\alpha)$ in $\overline{\mathbb{R}}$ e non sono entrambi $+\infty$ né entrambi $-\infty$; in tal caso:
$$
\int_a^b f = F(b^-) - F(a^+).
$$
Inoltre $f$ è integrabile in senso improprio su $I \iff F(a^+), F(b^-) \in \mathbb{R}$ (entrambi finiti).

**Integrabilità della funzione $1/x^p$ ($p > 0$) (Esempio 1.1, Osservazione 2.2 ed Esempio 3.3, Lez. 47).** Siano $a, b > 0$ e $p > 0$:
- **Su $[a, +\infty[$ (estremo infinito):**
$$
\int_a^{+\infty} \frac{1}{x^p}\,dx = \begin{cases}
\displaystyle \frac{1}{(p - 1)\,a^{p-1}} < +\infty & \text{se } p > 1 \text{ (convergente)}, \\[8pt]
+\infty & \text{se } p \le 1 \text{ (divergente)}.
\end{cases}
$$
- **Su $]0, b]$ (singolarità in $0$):**
$$
\int_0^b \frac{1}{x^p}\,dx = \begin{cases}
\displaystyle \frac{b^{1-p}}{1 - p} < +\infty & \text{se } p < 1 \text{ (convergente)}, \\[8pt]
+\infty & \text{se } p \ge 1 \text{ (divergente)}.
\end{cases}
$$
- **Su $]0, +\infty[$ (Esempio 2.5(ii), Lez. 47):** $\displaystyle \int_0^{+\infty} \frac{1}{x^p}\,dx = +\infty$ per **ogni** $p > 0$ (diverge in $0$ se $p \ge 1$ e diverge a $+\infty$ se $p \le 1$!).
- *Generalizzazione traslata ($x_0 \in \mathbb{R},\ a > 0$):* $\frac{1}{|x - x_0|^p}$ è integrabile su $[x_0 + a, +\infty[$ (o $]-\infty, x_0 - a]$) $\iff p > 1$; è integrabile su $]x_0, x_0 + a]$ (o $[x_0 - a, x_0[$) $\iff p < 1$.
- *Scala logaritmica (Esempio 3.3(ii), Lez. 47):* $\displaystyle \int_2^{+\infty} \frac{1}{x(\log x)^q}\,dx < +\infty \iff q > 1$.

**Carattere locale, linearità, positività e monotonia (Proposizioni 2.6, 3.2, Teorema 3.1 Lez. 47 e Teorema 1.1 Lez. 48):**
- **Carattere locale (Proposizione 2.6 e Osservazione 2.7, Lez. 47):** per $f : [a, b[ \to \mathbb{R}$ localmente integrabile e $c \in ]a, b[$, $f$ è integrabile in senso improprio su $[a, b[ \iff$ lo è su $[c, b[$, e in tal caso $\int_a^b f = \int_a^c f + \int_c^b f$ (dipende solo dai valori di $f$ in un intorno di $b$). Per $f : ]a, b] \to \mathbb{R}$ e $c \in ]a, b[$, $f$ è integrabile in senso improprio su $]a, b] \iff$ lo è su $]a, c]$, e in tal caso $\int_a^b f = \int_a^c f + \int_c^b f$ (dipende solo da un intorno di $a$).
- **Linearità (Teorema 3.1, Lez. 47):** se $f, g : I \to \mathbb{R}$ sono integrabili in senso improprio su $I$ e $\lambda \in \mathbb{R}$, allora $f + g$ e $\lambda f$ sono integrabili in senso improprio su $I$ e $\int_a^b (f + g) = \int_a^b f + \int_a^b g$, $\int_a^b (\lambda f) = \lambda \int_a^b f$.
- **Integrali di funzioni positive (Proposizione 3.2, Lez. 47):** se $f : I \to \mathbb{R}$ è localmente integrabile e $f \ge 0$, allora l'integrale improprio $\int_a^b f$ **esiste sempre** in $[0, +\infty]$ (non può essere indeterminato: o converge a un valore $\ge 0$ o diverge a $+\infty$).
- **Monotonia (Teorema 1.1, Lez. 48):** se $f, g : I \to \mathbb{R}$ sono localmente integrabili, esistono entrambi gli integrali impropri su $I$ e $f \le g$, allora $\int_a^b f \le \int_a^b g$.

**Criteri di confronto per integrali impropri (Corollario 1.2 e Teorema 1.6, Lez. 48):**
1. **Criterio del confronto (Corollario 1.2):** siano $f, g : I \to \mathbb{R}$ localmente integrabili con $0 \le f \le g$ su $I$ (o, su $[a, b[$, anche solo in un intorno di $b$, Osservazione 1.3). Allora $0 \le \int_a^b f \le \int_a^b g$; in particolare:
   - $\int_a^b g$ convergente $\implies \int_a^b f$ convergente;
   - $\int_a^b f$ divergente $\implies \int_a^b g$ divergente.
2. **Criterio del confronto asintotico (Teorema 1.6 e Osservazione 1.7):** siano $f, g : [a, b[ \to \mathbb{R}$ (risp. $]a, b] \to \mathbb{R}$) localmente integrabili e **positive** ($f \ge 0,\ g \ge 0$):
   - se $f = o(g)$ per $x \to b^-$ (risp. $x \to a^+$), allora $\int_a^b g$ convergente $\implies \int_a^b f$ convergente;
   - se $f \asymp g$ (in particolare se $f \sim c g$ con $c > 0$) per $x \to b^-$ (risp. $x \to a^+$), allora $\int_a^b f$ e $\int_a^b g$ hanno lo **stesso carattere** ($\int_a^b g$ convergente $\iff \int_a^b f$ convergente).

**Funzioni assolutamente integrabili / sommabili (Definizione 2.1 e Teorema 2.2, Lez. 48).** Sia $f : I \to \mathbb{R}$ localmente integrabile su $I$.
- $f$ si dice **assolutamente integrabile in senso improprio** (o **sommabile**) su $I$ se $|f|$ è integrabile in senso improprio su $I$, cioè $\displaystyle \int_a^b |f| < +\infty$.
- **Teorema 2.2:** Sono equivalenti:
  1. $f$ è assolutamente integrabile in senso improprio su $I$;
  2. $f^+$ e $f^-$ sono entrambe integrabili in senso improprio su $I$.
  Inoltre, in tal caso, **$f$ è integrabile in senso improprio su $I$** (convergenza assoluta $\implies$ convergenza semplice) e vale la **disuguaglianza triangolare**:
$$
\left|\int_a^b f\right| \le \int_a^b |f|.
$$

**Criterio integrale per serie numeriche (Teorema 3.1, Lez. 48).** Sia $n_0 \in \mathbb{N}$ e sia $f : [n_0, +\infty[ \to \mathbb{R}$ tale che:
1. $f \ge 0$ su $[n_0, +\infty[$;
2. $f$ è **decrescente** su $[n_0, +\infty[$.

Allora la serie numerica $\displaystyle \sum_{n = n_0}^{+\infty} f(n)$ e l'integrale improprio $\displaystyle \int_{n_0}^{+\infty} f(x)\,dx$ hanno lo **stesso carattere** (e vale la stima $\displaystyle \sum_{n=n_0+1}^{+\infty} f(n) \le \int_{n_0}^{+\infty} f \le \sum_{n=n_0}^{+\infty} f(n)$).

### Proprietà e osservazioni essenziali
- **Integrali di funzioni pari su intervalli simmetrici (Osservazione 1.4, Lez. 48):** se $f : ]-a, a[ \to \mathbb{R}$ ($a \in \mathbb{R}_+^* \cup \{+\infty\}$) è pari e localmente integrabile, allora $\int_{-a}^a f$ esiste $\iff \int_0^a f$ esiste, e in tal caso $\int_{-a}^a f = 2\int_0^a f$. *(Attenzione: per funzioni **dispari**, NON si può concludere $\int_{-\infty}^{+\infty} f = 0$ senza verificare prima che $\int_0^{+\infty} f$ sia finito! Ad esempio $\int_{-\infty}^{+\infty} x\,dx$ **non esiste**, perché dà $+\infty - \infty$!)*
- **Esempi notevoli del corso:**
  - $\displaystyle \int_{-\infty}^{+\infty} \frac{1}{1 + x^2}\,dx = \pi$ (Esempio 2.5(i), Lez. 47);
  - *Funzione gaussiana:* $e^{-x^2}$ è integrabile in senso improprio su $\mathbb{R}$ (perché pari e per $x \ge 1$ vale $e^{-x^2} \le e^{-x}$, Esempio 1.5, Lez. 48);
  - *Integrale solo apparentemente improprio:* $\int_0^1 x\log x\,dx = -\frac{1}{4}$ (Esercizio 4.4, Lez. 48: $x\log x \to 0$ per $x \to 0^+$, quindi è prolungabile per continuità su $[0, 1]$!).
- **Applicazioni del criterio integrale (Esempio 3.2, Lez. 48):** dimostra in una riga che $\sum_{n=1}^{+\infty} \frac{1}{n^p} < +\infty \iff p > 1$ e che la serie di Bertrand $\sum_{n=2}^{+\infty} \frac{1}{n(\log n)^q} < +\infty \iff q > 1$.

> [!tip] Focus Appelli
> Negli appelli scritti 2023–2026 gli integrali impropri compaiono talvolta in forma di integrale su $[0, b]$ con singolarità logaritmica all'estremo (es. `Esercizio 2.4` dell'Appello 19.04.2024: $\int_0^{3e} \log x\,dx$, da trattare rigorosamente come $\lim_{\alpha \to 0^+} \int_\alpha^{3e} \log x\,dx = \lim_{\alpha \to 0^+} [x(\log x - 1)]_\alpha^{3e} = 3e\log 3$, poiché $\log x$ è illimitata vicino a $0$ e $\alpha\log\alpha \to 0$!), oltre a essere oggetto di domande all'orale su convergenza di $1/x^p$, criteri di confronto e legame con le serie tramite il criterio integrale.
