# -*- coding: utf-8 -*-
"""Esercizi 2015 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica).

Argomenti inclusi in questa tranche: Algebra, Geometria euclidea,
Goniometria/trigonometria, Funzioni e limiti, Probabilità e statistica.
Esclusi (per ora): calcolo differenziale e integrale, geometria analitica nello spazio.
"""

ESERCIZI = [
    # ------------------------------------------------------------------ #
    # 2015 · Sessione Ordinaria
    # ------------------------------------------------------------------ #
    {
        "id": "2015-ord-q2",
        "anno": 2015,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q2",
        "etichetta": "Quesito 2",
        "argomento": "Geometria euclidea nello spazio",
        "argomentoKey": "geometria",
        "fonte": "Esame di Stato 2015 · Sessione Ordinaria · Quesito 2",
        "fonteBreve": "2015 Ordinaria · Q2",
        "suggerimento": "Completa il tronco di cono con il cono piccolo che lo chiude: i due coni sono simili e il tronco è la differenza dei loro volumi.",
        "testoHtml": r"""
<p>Dimostrare che il volume del tronco di cono è espresso dalla formula:</p>
<p>$$V=\frac{1}{3}\,\pi\,h\left(R^{2}+r^{2}+R\,r\right),$$</p>
<p>dove $R$ e $r$ sono i raggi delle basi e $h$ è l'altezza.</p>
""",
        "soluzioneHtml": r"""
<p>Completiamo il tronco di cono con il cono piccolo di altezza $x$ e raggio $r$, in modo da ottenere un cono grande di raggio $R$ e altezza $x+h$.</p>
<p>I due coni sono simili, quindi i raggi sono proporzionali alle altezze:</p>
<p>$$\frac{R}{x+h}=\frac{r}{x}\;\Longrightarrow\; R x=r(x+h)\;\Longrightarrow\; x(R-r)=r h\;\Longrightarrow\; x=\frac{r\,h}{R-r}.$$</p>
<p>Il volume del tronco di cono si ottiene sottraendo al volume del cono grande quello del cono piccolo:</p>
<p>$$V=\frac{1}{3}\pi R^{2}(x+h)-\frac{1}{3}\pi r^{2}x.$$</p>
<p>Sostituendo $x=\dfrac{r h}{R-r}$:</p>
<p>$$V=\frac{\pi}{3}\left[R^{2}\left(\frac{r h}{R-r}+h\right)-r^{2}\frac{r h}{R-r}\right]=\frac{\pi h}{3}\left[\frac{R^{2}r-r^{3}}{R-r}+R^{2}\right].$$</p>
<p>Poiché $R^{2}r-r^{3}=r\left(R^{2}-r^{2}\right)=r(R-r)(R+r)$, semplificando si ottiene:</p>
<p>$$V=\frac{\pi h}{3}\left[r(R+r)+R^{2}\right]=\frac{1}{3}\,\pi\,h\left(R^{2}+r^{2}+R\,r\right).$$</p>
<p>Si può anche osservare che, quando $R=r$, la formula dà $\frac{1}{3}\pi h\cdot 3r^{2}=\pi r^{2}h$, il volume del cilindro: il tronco di cono «diventa» un cilindro.</p>
""",
    },
    {
        "id": "2015-ord-q3",
        "anno": 2015,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q3",
        "etichetta": "Quesito 3",
        "argomento": "Probabilità e statistica",
        "argomentoKey": "probabilita",
        "fonte": "Esame di Stato 2015 · Sessione Ordinaria · Quesito 3",
        "fonteBreve": "2015 Ordinaria · Q3",
        "suggerimento": "Il numero di teste in 6 lanci segue una distribuzione binomiale con $n=6$ e $p=\\frac{1}{2}$. Per «almeno due» conviene passare per l'evento complementare.",
        "testoHtml": r"""
<p>Lanciando una moneta sei volte, qual è la probabilità che si ottenga testa «al più» due volte? Qual è la probabilità che si ottenga testa «almeno» due volte?</p>
""",
        "soluzioneHtml": r"""
<p>Indichiamo con $T$ il numero di teste ottenute in $n=6$ lanci. La moneta non è truccata, quindi $p=\frac{1}{2}$ e $T\sim\operatorname{Bin}\!\left(6,\frac{1}{2}\right)$:</p>
<p>$$P(T=k)=\binom{6}{k}\left(\frac{1}{2}\right)^{k}\left(\frac{1}{2}\right)^{6-k}=\frac{\binom{6}{k}}{2^{6}}.$$</p>
<p><strong>Testa «al più» due volte:</strong></p>
<p>$$P(T\le 2)=P(T=0)+P(T=1)+P(T=2)=\frac{\binom{6}{0}+\binom{6}{1}+\binom{6}{2}}{64}=\frac{1+6+15}{64}=\frac{22}{64}=\frac{11}{32}\approx 0{,}34.$$</p>
<p><strong>Testa «almeno» due volte:</strong> conviene usare l'evento complementare «testa al più una volta»:</p>
<p>$$P(T\ge 2)=1-P(T\le 1)=1-\frac{\binom{6}{0}+\binom{6}{1}}{64}=1-\frac{7}{64}=\frac{57}{64}\approx 0{,}89.$$</p>
""",
    },
    {
        "id": "2015-ord-q6",
        "anno": 2015,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q6",
        "etichetta": "Quesito 6",
        "argomento": "Algebra",
        "argomentoKey": "algebra",
        "fonte": "Esame di Stato 2015 · Sessione Ordinaria · Quesito 6",
        "fonteBreve": "2015 Ordinaria · Q6",
        "suggerimento": "Sviluppa i quadrati: la funzione diventa una parabola. Il minimo si legge nel vertice, con la formula $-\\frac{b}{2a}$.",
        "testoHtml": r"""
<p>Sia $f$ la funzione, definita per tutti gli $x$ reali, da</p>
<p>$$f(x)=(x-1)^{2}+(x-2)^{2}+(x-3)^{2}+(x-4)^{2}+(x-5)^{2},$$</p>
<p>determinare il minimo di $f$.</p>
""",
        "soluzioneHtml": r"""
<p>Sviluppiamo i quadrati:</p>
<p>$$f(x)=5x^{2}-2x(1+2+3+4+5)+\left(1+4+9+16+25\right)=5x^{2}-30x+55.$$</p>
<p>Il grafico di $f$ è una parabola con la concavità rivolta verso l'alto, dunque il minimo si trova nel vertice:</p>
<p>$$x_V=-\frac{-30}{2\cdot 5}=3,\qquad f(x_V)=\frac{4ac-b^{2}}{4a}=\frac{4\cdot 5\cdot 55-900}{20}=\frac{1100-900}{20}=10.$$</p>
<p>In alternativa, direttamente: $f(3)=2^{2}+1^{2}+0^{2}+1^{2}+2^{2}=10$.</p>
<p>Il minimo di $f$ è quindi $10$, raggiunto per $x=3$: la media aritmetica dei cinque valori $1,2,3,4,5$.</p>
""",
    },
    {
        "id": "2015-ord-q7",
        "anno": 2015,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q7",
        "etichetta": "Quesito 7",
        "argomento": "Goniometria e trigonometria",
        "argomentoKey": "trigonometria",
        "fonte": "Esame di Stato 2015 · Sessione Ordinaria · Quesito 7",
        "fonteBreve": "2015 Ordinaria · Q7",
        "suggerimento": "Scomponi il poligono in $n$ triangoli isosceli con due lati uguali al raggio e angolo al centro $\\frac{2\\pi}{n}$. Per il limite usa $\\lim_{t\\to 0}\\frac{\\sin t}{t}=1$.",
        "testoHtml": r"""
<p>Detta $A(n)$ l'area del poligono regolare di $n$ lati inscritto in un cerchio $C$ di raggio $r$, verificare che</p>
<p>$$A(n)=\frac{n}{2}\,r^{2}\sin\frac{2\pi}{n}$$</p>
<p>e calcolarne il limite per $n\to\infty$.</p>
""",
        "soluzioneHtml": r"""
<p>Il poligono regolare di $n$ lati si scompone in $n$ triangoli isosceli congruenti, ciascuno con due lati di lunghezza $r$ (i raggi condotti dal centro a due vertici consecutivi) e con l'angolo compreso di ampiezza $\frac{2\pi}{n}$.</p>
<p>L'area di un triangolo con due lati $a,b$ e angolo compreso $\theta$ è $\frac{1}{2}ab\sin\theta$; quindi l'area di ciascun triangolo è</p>
<p>$$A_T=\frac{1}{2}\,r^{2}\sin\frac{2\pi}{n}.$$</p>
<p>Moltiplicando per il numero dei triangoli si ottiene:</p>
<p>$$A(n)=n\cdot\frac{1}{2}\,r^{2}\sin\frac{2\pi}{n}=\frac{n}{2}\,r^{2}\sin\frac{2\pi}{n}.$$</p>
<p>Calcoliamo il limite. Poniamo $t=\frac{2\pi}{n}$: quando $n\to\infty$ si ha $t\to 0$ e $n=\frac{2\pi}{t}$, quindi</p>
<p>$$\lim_{n\to\infty}A(n)=\frac{r^{2}}{2}\lim_{t\to 0}\frac{2\pi}{t}\sin t=\pi r^{2}\lim_{t\to 0}\frac{\sin t}{t}=\pi r^{2}\cdot 1=\pi r^{2}.$$</p>
<p>Al crescere del numero dei lati il poligono tende alla circonferenza e la sua area limite è proprio l'area del cerchio, $\pi r^{2}$.</p>
""",
    },
    {
        "id": "2015-ord-q8",
        "anno": 2015,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q8",
        "etichetta": "Quesito 8",
        "argomento": "Probabilità geometrica",
        "argomentoKey": "probabilita",
        "fonte": "Esame di Stato 2015 · Sessione Ordinaria · Quesito 8",
        "fonteBreve": "2015 Ordinaria · Q8",
        "suggerimento": "Probabilità geometrica: rapporto tra l'area della regione favorevole e l'area del triangolo. Togli i tre settori circolari di raggio 2 attorno ai vertici: insieme formano un semicerchio.",
        "testoHtml": r"""
<p>I lati di un triangolo misurano, rispettivamente, $6\text{ cm}$, $6\text{ cm}$ e $5\text{ cm}$. Preso a caso un punto $P$ all'interno del triangolo, qual è la probabilità che $P$ disti più di $2\text{ cm}$ da tutti e tre i vertici del triangolo?</p>
""",
        "soluzioneHtml": r"""
<p>Il triangolo $ABC$ è isoscele con base $BC=5$ e lati obliqui $AB=AC=6$.</p>
<p>Calcoliamo l'altezza relativa alla base:</p>
<p>$$h=\sqrt{6^{2}-\left(\frac{5}{2}\right)^{2}}=\sqrt{36-\frac{25}{4}}=\sqrt{\frac{119}{4}}=\frac{\sqrt{119}}{2}.$$</p>
<p>L'area del triangolo è quindi</p>
<p>$$A_{ABC}=\frac{1}{2}\cdot 5\cdot\frac{\sqrt{119}}{2}=\frac{5\sqrt{119}}{4}\approx 13{,}64\text{ cm}^{2}.$$</p>
<p>I punti interni al triangolo che distano più di $2$ cm da tutti e tre i vertici sono quelli esterni ai tre settori circolari di raggio $2$ con centri nei vertici. La somma degli angoli interni del triangolo è $\pi$, quindi i tre settori insieme formano un semicerchio di raggio $2$, di area</p>
<p>$$S=\frac{1}{2}\pi\cdot 2^{2}=2\pi\approx 6{,}28\text{ cm}^{2}.$$</p>
<p>(I settori non si sovrappongono perché i vertici distano tra loro più di $4$ cm.)</p>
<p>L'area della regione favorevole è</p>
<p>$$A=A_{ABC}-2\pi=\frac{5\sqrt{119}}{4}-2\pi.$$</p>
<p>Per la probabilità geometrica:</p>
<p>$$p=\frac{A}{A_{ABC}}=1-\frac{2\pi}{\frac{5\sqrt{119}}{4}}=1-\frac{8\pi}{5\sqrt{119}}\approx 1-0{,}46=0{,}54.$$</p>
<p>La probabilità è quindi circa il $54\%$.</p>
""",
    },
    # ------------------------------------------------------------------ #
    # 2015 · Sessione Suppletiva
    # ------------------------------------------------------------------ #
    {
        "id": "2015-sup-q3",
        "anno": 2015,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q3",
        "etichetta": "Quesito 3",
        "argomento": "Probabilità e statistica",
        "argomentoKey": "probabilita",
        "fonte": "Esame di Stato 2015 · Sessione Suppletiva · Quesito 3",
        "fonteBreve": "2015 Suppletiva · Q3",
        "suggerimento": "Elenca le 36 coppie ordinate dei due dadi e conta in quante $\\max(i,j)=x$: sono $2x-1$. Poi usa $\\mu=\\sum x\\,P(X=x)$ e $\\operatorname{Var}(X)=E[X^{2}]-\\mu^{2}$.",
        "testoHtml": r"""
<p>Vengono lanciati due dadi. Dei due punteggi, viene considerato il maggiore; se sono uguali, viene considerato il punteggio comune dei due dadi. Detto $X$ il punteggio registrato, riportare in una tabella la distribuzione di probabilità di $X$ e mostrare che $P(X=3)=\dfrac{5}{36}$. Calcolare inoltre la media e la varianza di $X$.</p>
""",
        "soluzioneHtml": r"""
<p>I casi possibili sono le $36$ coppie ordinate $(i,j)$ con $i,j\in\{1,\dots,6\}$, tutte equiprobabili. Nella tabella riportiamo $X=\max(i,j)$ per ogni coppia:</p>
<p>$$\begin{array}{c|cccccc}
 & 1&2&3&4&5&6\\\hline
1&1&2&3&4&5&6\\
2&2&2&3&4&5&6\\
3&3&3&3&4&5&6\\
4&4&4&4&4&5&6\\
5&5&5&5&5&5&6\\
6&6&6&6&6&6&6
\end{array}$$</p>
<p>Contando quante volte compare ciascun valore si vede che $x$ compare $2x-1$ volte, quindi</p>
<p>$$P(X=x)=\frac{2x-1}{36},\qquad x=1,\dots,6.$$</p>
<p>In particolare $P(X=3)=\dfrac{2\cdot 3-1}{36}=\dfrac{5}{36}$.</p>
<p><strong>Media:</strong></p>
<p>$$\mu=E[X]=\sum_{x=1}^{6}x\,\frac{2x-1}{36}=\frac{1}{36}\left(2\sum_{x=1}^{6}x^{2}-\sum_{x=1}^{6}x\right)=\frac{1}{36}\left(2\cdot 91-21\right)=\frac{161}{36}\approx 4{,}47.$$</p>
<p><strong>Varianza:</strong> calcoliamo prima $E[X^{2}]$:</p>
<p>$$E[X^{2}]=\sum_{x=1}^{6}x^{2}\,\frac{2x-1}{36}=\frac{1}{36}\left(2\sum_{x=1}^{6}x^{3}-\sum_{x=1}^{6}x^{2}\right)=\frac{1}{36}\left(2\cdot 441-91\right)=\frac{791}{36}\approx 21{,}97.$$</p>
<p>$$\operatorname{Var}(X)=E[X^{2}]-\mu^{2}=\frac{791}{36}-\left(\frac{161}{36}\right)^{2}=\frac{28476-25921}{1296}=\frac{2555}{1296}\approx 1{,}97.$$</p>
<p>La deviazione standard è $\sigma=\sqrt{\operatorname{Var}(X)}\approx 1{,}40$.</p>
""",
    },
    {
        "id": "2015-sup-q7",
        "anno": 2015,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q7",
        "etichetta": "Quesito 7",
        "argomento": "Probabilità e statistica",
        "argomentoKey": "probabilita",
        "fonte": "Esame di Stato 2015 · Sessione Suppletiva · Quesito 7",
        "fonteBreve": "2015 Suppletiva · Q7",
        "suggerimento": "Binomiale con $n=100$, $p=0{,}03$. Per Poisson usa $\\lambda=np=3$ e la formula $P(X=k)=\\frac{\\lambda^{k}e^{-\\lambda}}{k!}$.",
        "testoHtml": r"""
<p>Una fabbrica produce mediamente il $3\%$ di prodotti difettosi. Determinare la probabilità che in un campione di $100$ prodotti ve ne siano $2$ difettosi, usando:</p>
<ul>
  <li>la distribuzione binomiale;</li>
  <li>la distribuzione di Poisson.</li>
</ul>
""",
        "soluzioneHtml": r"""
<p>Indichiamo con $X$ il numero di pezzi difettosi su $100$. La probabilità che un singolo pezzo sia difettoso è $p=0{,}03$, quindi $X\sim\operatorname{Bin}(100;\,0{,}03)$.</p>
<p><strong>Con la binomiale:</strong></p>
<p>$$P(X=2)=\binom{100}{2}(0{,}03)^{2}(0{,}97)^{98}=4950\cdot 0{,}0009\cdot 0{,}97^{98}\approx 0{,}225.$$</p>
<p><strong>Con Poisson:</strong> si usa come approssimazione della binomiale quando $n$ è grande e $p$ piccolo, con $\lambda=np=100\cdot 0{,}03=3$:</p>
<p>$$P(X=2)=\frac{\lambda^{2}}{2!}\,e^{-\lambda}=\frac{3^{2}}{2}\,e^{-3}=\frac{9}{2}\,e^{-3}\approx 0{,}224.$$</p>
<p>Le due distribuzioni danno risultati che differiscono solo nella terza cifra decimale: l'approssimazione di Poisson è ottima.</p>
""",
    },
    {
        "id": "2015-sup-q8",
        "anno": 2015,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q8",
        "etichetta": "Quesito 8",
        "argomento": "Funzioni e limiti",
        "argomentoKey": "funzioni",
        "fonte": "Esame di Stato 2015 · Sessione Suppletiva · Quesito 8",
        "fonteBreve": "2015 Suppletiva · Q8",
        "suggerimento": "Per $e^{x}-\\tan x$ lavora sugli intervalli tra due asintoti consecutivi della tangente e usa il teorema degli zeri. Per $e^{x}-\\arctan x$ confronta le due funzioni su tre intervalli: $x\\le 0$, $0<x\\le 1$, $x>1$.",
        "testoHtml": r"""
<p>Provare che la funzione $y=e^{x}-\tan x$ ha infiniti zeri, mentre la funzione $y=e^{x}-\arctan x$ non ne ha alcuno.</p>
""",
        "soluzioneHtml": r"""
<p><strong>1) $f(x)=e^{x}-\tan x$ ha infiniti zeri.</strong></p>
<p>La funzione è continua su ogni intervallo</p>
<p>$$I_k=\left]-\frac{\pi}{2}+k\pi;\ \frac{\pi}{2}+k\pi\right[,\qquad k\in\mathbb{Z},$$</p>
<p>e agli estremi di ciascuno di essi si ha</p>
<p>$$\lim_{x\to\left(-\frac{\pi}{2}+k\pi\right)^{+}}f(x)=+\infty,\qquad \lim_{x\to\left(\frac{\pi}{2}+k\pi\right)^{-}}f(x)=-\infty,$$</p>
<p>perché $\tan x\to-\infty$ nel primo caso e $\tan x\to+\infty$ nel secondo. Per il teorema degli zeri (Bolzano) esiste almeno un $x_k\in I_k$ con $f(x_k)=0$. Essendoci infiniti intervalli $I_k$, la funzione ha infiniti zeri.</p>
<p><strong>2) $g(x)=e^{x}-\arctan x$ non ha zeri.</strong></p>
<p>Dimostriamo che $e^{x}>\arctan x$ per ogni $x\in\mathbb{R}$:</p>
<ul>
  <li>per $x\le 0$: $\arctan x\le 0<e^{x}$;</li>
  <li>per $0<x\le 1$: $\arctan x\le\arctan 1=\frac{\pi}{4}<1<e^{x}$;</li>
  <li>per $x>1$: $\arctan x<\frac{\pi}{2}<2<e<e^{x}$.</li>
</ul>
<p>Quindi $g(x)>0$ per ogni $x\in\mathbb{R}$ e la funzione non ha alcuno zero.</p>
""",
    },
    # ------------------------------------------------------------------ #
    # 2015 · Sessione Straordinaria
    # ------------------------------------------------------------------ #
    {
        "id": "2015-str-q2",
        "anno": 2015,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q2",
        "etichetta": "Quesito 2",
        "argomento": "Funzioni e continuità",
        "argomentoKey": "funzioni",
        "fonte": "Esame di Stato 2015 · Sessione Straordinaria · Quesito 2",
        "fonteBreve": "2015 Straordinaria · Q2",
        "suggerimento": "Studia i limiti destro e sinistro per $x\\to 0$: attenzione a $\\frac{1}{x}\\to-\\infty$ da sinistra e $\\to+\\infty$ da destra, quindi $3^{1/x}\\to 0$ oppure $\\to+\\infty$.",
        "testoHtml": r"""
<p>Verificare che la funzione</p>
<p>$$f_1(x)=\frac{1}{3^{1/x}+1}$$</p>
<p>ha una discontinuità di prima specie («a salto»), mentre la funzione</p>
<p>$$f_2(x)=\frac{x}{3^{1/x}+1}$$</p>
<p>ha una discontinuità di terza specie («eliminabile»).</p>
""",
        "soluzioneHtml": r"""
<p>Entrambe le funzioni sono definite per $x\ne 0$, quindi l'unico punto di discontinuità è $x=0$.</p>
<p><strong>$f_1$:</strong></p>
<p>Per $x\to 0^{-}$ si ha $\frac{1}{x}\to-\infty$ e $3^{1/x}\to 0$, quindi</p>
<p>$$\lim_{x\to 0^{-}}\frac{1}{3^{1/x}+1}=\frac{1}{0+1}=1.$$</p>
<p>Per $x\to 0^{+}$ si ha $\frac{1}{x}\to+\infty$ e $3^{1/x}\to+\infty$, quindi</p>
<p>$$\lim_{x\to 0^{+}}\frac{1}{3^{1/x}+1}=0.$$</p>
<p>I due limiti sono finiti ma diversi: in $x=0$ c'è una discontinuità di prima specie (a salto), con salto di ampiezza $1$.</p>
<p><strong>$f_2$:</strong></p>
<p>Per $x\to 0^{-}$: $x\to 0$ e $3^{1/x}+1\to 1$, quindi $\lim_{x\to 0^{-}}f_2(x)=0$.</p>
<p>Per $x\to 0^{+}$: $x\to 0$ e $3^{1/x}+1\to+\infty$, quindi $\lim_{x\to 0^{+}}f_2(x)=0$.</p>
<p>I due limiti sono finiti e uguali, ma $f_2(0)$ non è definita: la discontinuità è di terza specie (eliminabile).</p>
""",
    },
    {
        "id": "2015-str-q3",
        "anno": 2015,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q3",
        "etichetta": "Quesito 3",
        "argomento": "Probabilità e statistica",
        "argomentoKey": "probabilita",
        "fonte": "Esame di Stato 2015 · Sessione Straordinaria · Quesito 3",
        "fonteBreve": "2015 Straordinaria · Q3",
        "suggerimento": "Variabile binomiale con $p=0{,}15$: per il punto a) calcola il complementare $1-P(X=0)-P(X=1)-P(X=2)$; per il punto b) imposta la somma binomiale fino a 50 e usa un foglio elettronico.",
        "testoHtml": r"""
<p>Durante il picco massimo di un'epidemia di influenza il $15\%$ della popolazione è a casa ammalato:</p>
<ol type="a">
  <li>qual è la probabilità che in una classe di $20$ alunni ce ne siano più di due assenti per l'influenza?</li>
  <li>descrivere le operazioni da compiere per verificare che, se l'intera scuola ha $500$ alunni, la probabilità che ce ne siano più di $50$ influenzati è maggiore del $99\%$.</li>
</ol>
""",
        "soluzioneHtml": r"""
<p>Indichiamo con $p=0{,}15$ la probabilità che una persona sia influenzata.</p>
<p><strong>a.</strong> La variabile $X$ = «numero di alunni influenzati in una classe di 20» segue una distribuzione binomiale con $n=20$, $p=0{,}15$:</p>
<p>$$P(X=k)=\binom{20}{k}(0{,}15)^{k}(0{,}85)^{20-k}.$$</p>
<p>Conviene calcolare il complementare:</p>
<p>$$P(X>2)=1-P(X=0)-P(X=1)-P(X=2).$$</p>
<p>$$P(X=0)=0{,}85^{20}\approx 0{,}039,$$</p>
<p>$$P(X=1)=20\cdot 0{,}15\cdot 0{,}85^{19}\approx 0{,}137,$$</p>
<p>$$P(X=2)=\binom{20}{2}(0{,}15)^{2}(0{,}85)^{18}=190\cdot 0{,}0225\cdot 0{,}85^{18}\approx 0{,}229.$$</p>
<p>Quindi</p>
<p>$$P(X>2)=1-0{,}039-0{,}137-0{,}229\approx 0{,}595,$$</p>
<p>ossia circa il $59{,}5\%$.</p>
<p><strong>b.</strong> Con $Y\sim\operatorname{Bin}(500;\,0{,}15)$ si deve verificare che</p>
<p>$$P(Y>50)=1-\sum_{n=0}^{50}\binom{500}{n}(0{,}15)^{n}(0{,}85)^{500-n}>0{,}99.$$</p>
<p>Il calcolo diretto dei 51 termini è laborioso: si usa un foglio elettronico (o un software statistico) che sommi le probabilità binomiali da $n=0$ a $n=50$ (funzione DISTRIB.BINOM.N con cumulativo VERO). Il risultato è</p>
<p>$$P(Y>50)\approx 0{,}999>0{,}99,$$</p>
<p>quindi la probabilità richiesta è maggiore del $99\%$.</p>
""",
    },
    {
        "id": "2015-str-q6",
        "anno": 2015,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q6",
        "etichetta": "Quesito 6",
        "argomento": "Probabilità e statistica",
        "argomentoKey": "probabilita",
        "fonte": "Esame di Stato 2015 · Sessione Straordinaria · Quesito 6",
        "fonteBreve": "2015 Straordinaria · Q6",
        "suggerimento": "Per l'uniforme su $[a;b]$: densità $\\frac{1}{b-a}$, media $\\frac{a+b}{2}$, varianza $\\frac{(b-a)^{2}}{12}$. La probabilità di un intervallo è il rapporto tra la sua lunghezza e $b-a$.",
        "testoHtml": r"""
<p>Determinare la funzione densità di probabilità di una variabile casuale continua che assume valori nell'intervallo $[2;5]$ con una distribuzione uniforme. Determinare inoltre il valore medio, la varianza, la deviazione standard di tale variabile e la probabilità che sia $\frac{7}{3}\le x\le\frac{17}{4}$.</p>
""",
        "soluzioneHtml": r"""
<p>Per una variabile casuale $X$ con distribuzione uniforme su $[a;b]$ la densità di probabilità è</p>
<p>$$f(x)=\begin{cases}0 & x<a\\[2pt] \dfrac{1}{b-a} & a\le x\le b\\[2pt] 0 & x>b\end{cases}$$</p>
<p>Nel nostro caso $a=2$, $b=5$, dunque</p>
<p>$$f(x)=\begin{cases}0 & x<2\\[2pt] \dfrac{1}{3} & 2\le x\le 5\\[2pt] 0 & x>5.\end{cases}$$</p>
<p>Valore medio, varianza e deviazione standard:</p>
<p>$$\mu=\frac{a+b}{2}=\frac{2+5}{2}=\frac{7}{2}=3{,}5,$$</p>
<p>$$\sigma^{2}=\frac{(b-a)^{2}}{12}=\frac{3^{2}}{12}=\frac{9}{12}=\frac{3}{4}=0{,}75,$$</p>
<p>$$\sigma=\sqrt{\frac{3}{4}}=\frac{\sqrt{3}}{2}\approx 0{,}87.$$</p>
<p>Infine</p>
<p>$$P\!\left(\frac{7}{3}\le x\le\frac{17}{4}\right)=\int_{7/3}^{17/4}\frac{1}{3}\,dx=\frac{1}{3}\left(\frac{17}{4}-\frac{7}{3}\right)=\frac{1}{3}\cdot\frac{51-28}{12}=\frac{23}{36}\approx 0{,}64.$$</p>
""",
    },
]
