# -*- coding: utf-8 -*-
"""Esercizi 2016 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica).

Inclusi: algebra, geometria/parabola, funzioni/limiti/successioni, derivate e studio di funzione,
probabilità e combinatorio.
Esclusi (regola attuale): integrali, aree, volumi, equazioni differenziali, geometria analitica nello spazio.
"""

ESERCIZI = [
    # ------------------------------------------------------------------ #
    # 2016 · Sessione Ordinaria
    # ------------------------------------------------------------------ #
    {
        "id": "2016-ord-q2",
        "anno": 2016,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q2",
        "etichetta": "Quesito 2",
        "argomento": "Parabola e ottimizzazione",
        "argomentoKey": "derivate",
        "categoria": "Geometria analitica nel piano",
        "fonte": "Esame di Stato 2016 · Sessione Ordinaria · Quesito 2",
        "fonteBreve": "2016 Ordinaria · Q2",
        "suggerimento": "Rettangolo con vertici $(x;0)$, $(x;1-ax^{2})$, $(-x;1-ax^{2})$, $(-x;0)$ con $0<x<\\frac{1}{\\sqrt{a}}$. Scrivi area e perimetro in funzione di $x$, trova i rispettivi punti di massimo e uguagliali.",
        "testoHtml": r"""
<p>Data una parabola di equazione</p>
<p>$$y=1-ax^{2},\qquad \text{con } a>0$$</p>
<p>si vogliono inscrivere dei rettangoli, con un lato sull'asse $x$, nel segmento parabolico delimitato dall'asse $x$. Determinare $a$ in modo tale che il rettangolo di area massima sia anche il rettangolo di perimetro massimo.</p>
""",
        "soluzioneHtml": r"""
<p>La parabola ha vertice in $(0;1)$, è simmetrica rispetto all'asse $y$ e interseca l'asse $x$ per $x=\pm\dfrac{1}{\sqrt{a}}$.</p>
<p>Un rettangolo inscritto ha vertici $A(x;0)$, $B(x;1-ax^{2})$, $C(-x;1-ax^{2})$, $D(-x;0)$, con $0<x<\dfrac{1}{\sqrt{a}}$.</p>
<p><strong>Perimetro:</strong></p>
<p>$$2p(x)=4x+2\left(1-ax^{2}\right)=-2ax^{2}+4x+2,$$</p>
<p>$$(2p)'(x)=-4ax+4=0\;\Longrightarrow\;x=\frac{1}{a}.$$</p>
<p>Poiché $(2p)'(x)>0$ per $x<\frac{1}{a}$ e $(2p)'(x)<0$ per $x>\frac{1}{a}$, il punto $x=\frac{1}{a}$ è il massimo (ed è interno al dominio quando $\frac{1}{a}<\frac{1}{\sqrt{a}}$, cioè $a>1$).</p>
<p><strong>Area:</strong></p>
<p>$$A(x)=2x\left(1-ax^{2}\right)=2x-2ax^{3},$$</p>
<p>$$A'(x)=2-6ax^{2}=0\;\Longrightarrow\;x^{2}=\frac{1}{3a}\;\Longrightarrow\;x=\frac{1}{\sqrt{3a}}.$$</p>
<p>Anche qui il segno della derivata cambia da $+$ a $-$ in $x=\frac{1}{\sqrt{3a}}$: è il punto di massimo dell'area.</p>
<p>Imponiamo che i due massimi si abbiano per lo stesso rettangolo:</p>
<p>$$\frac{1}{a}=\frac{1}{\sqrt{3a}}\;\Longrightarrow\;\sqrt{3a}=a\;\Longrightarrow\;3a=a^{2}\;\Longrightarrow\;a=3\ \ (\text{accettabile, } a>0).$$</p>
<p>L'equazione della parabola è quindi</p>
<p>$$y=1-3x^{2}.$$</p>
""",
    },
    {
        "id": "2016-ord-q4",
        "anno": 2016,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q4",
        "etichetta": "Quesito 4",
        "argomento": "Probabilità e test a risposta multipla",
        "argomentoKey": "probabilita",
        "categoria": "Probabilità, combinatorio e statistica",
        "fonte": "Esame di Stato 2016 · Sessione Ordinaria · Quesito 4",
        "fonteBreve": "2016 Ordinaria · Q4",
        "suggerimento": "Numero di risposte esatte $X\\sim\\operatorname{Bin}(10;\\frac14)$: $P(X\\ge 8)=P(X=8)+P(X=9)+P(X=10)$.",
        "testoHtml": r"""
<p>Un test è costituito da $10$ domande a risposta multipla, con $4$ possibili risposte di cui solo una è esatta. Per superare il test occorre rispondere esattamente almeno a $8$ domande. Qual è la probabilità di superare il test rispondendo a caso alle domande?</p>
""",
        "soluzioneHtml": r"""
<p>Indichiamo con $X$ il numero di risposte esatte. Rispondendo a caso, ogni domanda è esatta con probabilità $p=\dfrac{1}{4}$, indipendentemente dalle altre: $X\sim\operatorname{Bin}\!\left(10,\frac{1}{4}\right)$.</p>
<p>$$P(X=k)=\binom{10}{k}\left(\frac{1}{4}\right)^{k}\left(\frac{3}{4}\right)^{10-k}.$$</p>
<p>La probabilità di superare il test è:</p>
<p>$$P(X\ge 8)=P(X=8)+P(X=9)+P(X=10)$$</p>
<p>$$=\frac{\binom{10}{8}\cdot 1^{8}\cdot 3^{2}+\binom{10}{9}\cdot 1^{9}\cdot 3+\binom{10}{10}\cdot 1^{10}}{4^{10}}$$</p>
<p>$$=\frac{45\cdot 9+10\cdot 3+1}{4^{10}}=\frac{405+30+1}{1\,048\,576}=\frac{436}{1\,048\,576}\approx 4{,}16\cdot 10^{-4}.$$</p>
<p>La probabilità di superare il test rispondendo a caso è circa lo $0{,}04\%$.</p>
""",
    },
    {
        "id": "2016-ord-q6",
        "anno": 2016,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q6",
        "etichetta": "Quesito 6",
        "argomento": "Polinomi e limiti",
        "argomentoKey": "funzioni",
        "categoria": "Funzioni e limiti",
        "fonte": "Esame di Stato 2016 · Sessione Ordinaria · Quesito 6",
        "fonteBreve": "2016 Ordinaria · Q6",
        "suggerimento": "Se il grado di $P$ è almeno $1$, $|P(x)|\\to+\\infty$ mentre $\\cos x$ è limitato. Se il grado è $0$, $P=k$ e $\\max|k-\\cos x|=|k|+1\\ge 1$.",
        "testoHtml": r"""
<p>Si stabilisca se la seguente affermazione è vera o falsa, giustificando la risposta:</p>
<p>«Esiste un polinomio $P(x)$ tale che $\left|P(x)-\cos x\right|\le 10^{-3},\ \forall x\in\mathbb{R}$».</p>
""",
        "soluzioneHtml": r"""
<p>L'affermazione è <strong>falsa</strong>.</p>
<p>Sia $P(x)=a_nx^{n}+\dots+a_0$ un polinomio di grado $n\ge 1$. Allora</p>
<p>$$\lim_{x\to\pm\infty}P(x)=\pm\infty$$</p>
<p>(col segno del termine di grado massimo), mentre $\cos x$ è limitata ($-1\le\cos x\le 1$). Di conseguenza $\left|P(x)-\cos x\right|\to+\infty$ e non può essere $\le 10^{-3}$ per ogni $x$.</p>
<p>Se invece $P$ ha grado $0$, cioè $P(x)=k$, si ha</p>
<p>$$\max_{x\in\mathbb{R}}\left|k-\cos x\right|=|k|+1\ge 1>10^{-3}.$$</p>
<p>Non esiste quindi alcun polinomio $P(x)$ con la proprietà richiesta.</p>
""",
    },
    {
        "id": "2016-ord-q7",
        "anno": 2016,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q7",
        "etichetta": "Quesito 7",
        "argomento": "Probabilità e percorsi",
        "argomentoKey": "combinatorio",
        "categoria": "Probabilità, combinatorio e statistica",
        "fonte": "Esame di Stato 2016 · Sessione Ordinaria · Quesito 7",
        "fonteBreve": "2016 Ordinaria · Q7",
        "suggerimento": "Ogni percorso è una sequenza di 7 mosse a destra e 7 verso l'alto: totale $\\binom{14}{7}$. La casella B si raggiunge con 3 mosse a destra e 5 in alto, e da lì ad A servono 4 mosse a destra e 2 in alto.",
        "testoHtml": r"""
<p>Una pedina è collocata nella casella in basso a sinistra di una scacchiera, come in figura. Ad ogni mossa, la pedina può essere spostata o nella casella alla sua destra o nella casella sopra di essa. Scelto casualmente un percorso di $14$ mosse che porti la pedina nella casella d'angolo opposta $A$, qual è la probabilità che essa passi per la casella indicata con $B$?</p>
<p><em>(Nella figura, la casella $B$ si raggiunge dalla casella iniziale con $3$ mosse a destra e $5$ verso l'alto; da $B$ ad $A$ servono $4$ mosse a destra e $2$ verso l'alto.)</em></p>
""",
        "soluzioneHtml": r"""
<p>Ogni percorso dalla casella iniziale ad $A$ è formato da $7$ mosse a destra e $7$ verso l'alto, in un ordine qualsiasi. Il numero totale di percorsi è</p>
<p>$$\binom{14}{7}=\frac{14!}{7!\,7!}=3432.$$</p>
<p>Per passare per $B$: dalla casella iniziale a $B$ servono $8$ mosse ($3$ a destra, $5$ in alto),</p>
<p>$$\binom{8}{3}=\frac{8!}{3!\,5!}=56;$$</p>
<p>da $B$ ad $A$ servono $6$ mosse ($4$ a destra, $2$ in alto),</p>
<p>$$\binom{6}{4}=\frac{6!}{4!\,2!}=15.$$</p>
<p>I percorsi che passano per $B$ sono quindi</p>
<p>$$\binom{8}{3}\cdot\binom{6}{4}=56\cdot 15=840.$$</p>
<p>La probabilità cercata è</p>
<p>$$P=\frac{840}{3432}=\frac{35}{143}\approx 0{,}245=24{,}5\%.$$</p>
""",
    },
    # ------------------------------------------------------------------ #
    # 2016 · Sessione Suppletiva
    # ------------------------------------------------------------------ #
    {
        "id": "2016-sup-q2",
        "anno": 2016,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q2",
        "etichetta": "Quesito 2",
        "argomento": "Studio di funzione con esponenziale",
        "argomentoKey": "derivate",
        "categoria": "Derivate e studio di funzione",
        "fonte": "Esame di Stato 2016 · Sessione Suppletiva · Quesito 2",
        "fonteBreve": "2016 Suppletiva · Q2",
        "suggerimento": "Togli il modulo: per $x<1$, $f(x)=x e^{x^{3}-1}$; per $x\\ge 1$, $f(x)=x e^{1-x^{3}}$. Calcola i limiti a $\\pm\\infty$ e studia il segno di $f'$ nei due tratti; in $x=1$ controlla la derivabilità.",
        "testoHtml": r"""
<p>Data la funzione così definita in $\mathbb{R}$:</p>
<p>$$f(x)=x\,e^{-\left|x^{3}-1\right|},$$</p>
<p>determinarne minimi, massimi ed eventuali asintoti.</p>
""",
        "soluzioneHtml": r"""
<p>Togliamo il modulo:</p>
<p>$$f(x)=\begin{cases}x\,e^{x^{3}-1} & x<1\\ x\,e^{1-x^{3}} & x\ge 1\end{cases}$$</p>
<p><strong>Asintoti.</strong> $f$ è continua su $\mathbb{R}$ e</p>
<p>$$\lim_{x\to-\infty}x\,e^{x^{3}-1}=0,\qquad \lim_{x\to+\infty}x\,e^{1-x^{3}}=0,$$</p>
<p>perché l'esponenziale prevale sul fattore $x$. La retta $y=0$ è asintoto orizzontale (a sinistra e a destra); non ci sono asintoti obliqui né verticali.</p>
<p><strong>Derivata.</strong> Per $x>1$:</p>
<p>$$f'(x)=e^{1-x^{3}}+x\,e^{1-x^{3}}(-3x^{2})=\left(1-3x^{3}\right)e^{1-x^{3}}<0,$$</p>
<p>quindi $f$ è decrescente per $x>1$.</p>
<p>Per $x<1$:</p>
<p>$$f'(x)=e^{x^{3}-1}+x\,e^{x^{3}-1}\left(3x^{2}\right)=\left(1+3x^{3}\right)e^{x^{3}-1}.$$</p>
<p>$$f'(x)=0\;\Longrightarrow\;1+3x^{3}=0\;\Longrightarrow\;x^{3}=-\frac{1}{3}\;\Longrightarrow\;x=-\frac{1}{\sqrt[3]{3}}\approx -0{,}69.$$</p>
<p>$f'<0$ per $x<-\frac{1}{\sqrt[3]{3}}$ e $f'>0$ per $-\frac{1}{\sqrt[3]{3}}<x<1$: in $x=-\frac{1}{\sqrt[3]{3}}$ c'è un <strong>minimo</strong>, con</p>
<p>$$f\!\left(-\frac{1}{\sqrt[3]{3}}\right)=-\frac{1}{\sqrt[3]{3}}\,e^{-\frac{4}{3}}\approx -0{,}18.$$</p>
<p><strong>Punto $x=1$.</strong> $$f(1)=1\cdot e^{0}=1.$$ I limiti della derivata sono</p>
<p>$$\lim_{x\to 1^{-}}f'(x)=\left(1+3\right)e^{0}=4,\qquad \lim_{x\to 1^{+}}f'(x)=\left(1-3\right)e^{0}=-2.$$</p>
<p>La funzione non è derivabile in $x=1$ (punto angoloso): la derivata cambia segno da $+$ a $-$, quindi $A(1;1)$ è un <strong>massimo</strong> (relativo e assoluto).</p>
<p>In sintesi: minimo assoluto in $\left(-\frac{1}{\sqrt[3]{3}};-\frac{1}{\sqrt[3]{3}}e^{-4/3}\right)$ e massimo assoluto (punto angoloso) in $A(1;1)$; asintoto orizzontale $y=0$.</p>
""",
    },
    {
        "id": "2016-sup-q3",
        "anno": 2016,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q3",
        "etichetta": "Quesito 3",
        "argomento": "Derivate e problemi di variazione",
        "argomentoKey": "derivate",
        "categoria": "Derivate e studio di funzione",
        "fonte": "Esame di Stato 2016 · Sessione Suppletiva · Quesito 3",
        "fonteBreve": "2016 Suppletiva · Q3",
        "suggerimento": "Attenzione alle unità: $0{,}1\\,\\text{m}^3=10^{5}\\,\\text{cm}^3$. Lo spigolo è $l(t)=\\sqrt[3]{10^{5}-1200t}$; derivane e calcola $l'(0)$.",
        "testoHtml": r"""
<p>Determinare la velocità di variazione dello spigolo di un cubo, sapendo che il volume del cubo è pari a $0{,}1\,\text{m}^{3}$ e sta diminuendo alla velocità di $1200\,\frac{\text{cm}^{3}}{\text{sec}}$.</p>
""",
        "soluzioneHtml": r"""
<p>Convertiamo il volume iniziale in centimetri cubi:</p>
<p>$$V_0=0{,}1\,\text{m}^{3}=0{,}1\cdot 10^{6}\,\text{cm}^{3}=10^{5}\,\text{cm}^{3}.$$</p>
<p>Il volume al tempo $t$ (in secondi) è</p>
<p>$$V(t)=10^{5}-1200t$$</p>
<p>e lo spigolo del cubo è</p>
<p>$$l(t)=\sqrt[3]{V(t)}=\left(10^{5}-1200t\right)^{1/3}.$$</p>
<p>Derivando rispetto a $t$:</p>
<p>$$l'(t)=\frac{1}{3}\left(10^{5}-1200t\right)^{-2/3}\cdot(-1200)=-\frac{400}{\left(10^{5}-1200t\right)^{2/3}}.$$</p>
<p>All'istante iniziale $t=0$:</p>
<p>$$l'(0)=-\frac{400}{\left(10^{5}\right)^{2/3}}=-\frac{400}{10^{10/3}}=-\frac{0{,}4}{\sqrt[3]{10}}\approx -0{,}19\,\text{cm/s}.$$</p>
<p>Lo spigolo sta diminuendo alla velocità di circa $0{,}19\,\text{cm/s}$ (più precisamente $-\dfrac{2}{5\sqrt[3]{10}}\,\text{cm/s}$).</p>
""",
    },
    {
        "id": "2016-sup-q5",
        "anno": 2016,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q5",
        "etichetta": "Quesito 5",
        "argomento": "Probabilità geometrica",
        "argomentoKey": "probabilita",
        "categoria": "Probabilità, combinatorio e statistica",
        "fonte": "Esame di Stato 2016 · Sessione Suppletiva · Quesito 5",
        "fonteBreve": "2016 Suppletiva · Q5",
        "suggerimento": "Il luogo dei punti equidistanti da $A$ e $B$ è l'asse di $AB$: dividi il triangolo e calcola l'area della parte contenente $B$. Puoi usare le coordinate: $B(0;0)$, $C(6;0)$, $A(3;4)$.",
        "testoHtml": r"""
<p>I lati di un triangolo $ABC$ misurano: $AB=5\,\text{cm}$, $BC=6\,\text{cm}$, $CA=5\,\text{cm}$. Preso a caso un punto $P$ all'interno del triangolo, qual è la probabilità che $P$ sia più vicino al vertice $B$ che al vertice $A$?</p>
""",
        "soluzioneHtml": r"""
<p>Il triangolo è isoscele con base $BC=6$ e lati obliqui $AB=AC=5$. L'altezza relativa alla base misura</p>
<p>$$h=\sqrt{5^{2}-3^{2}}=\sqrt{16}=4,$$</p>
<p>quindi l'area del triangolo è</p>
<p>$$A_{ABC}=\frac{1}{2}\cdot 6\cdot 4=12\,\text{cm}^{2}.$$</p>
<p>I punti più vicini a $B$ che ad $A$ sono quelli del semipiano delimitato dall'asse del segmento $AB$ che contiene $B$. Scegliamo le coordinate $B(0;0)$, $C(6;0)$, $A(3;4)$.</p>
<p>L'asse di $AB$ è la retta dei punti $X(x;y)$ con $XB=XA$:</p>
<p>$$x^{2}+y^{2}=(x-3)^{2}+(y-4)^{2}\;\Longrightarrow\;6x+8y=25\;\Longrightarrow\;3x+4y=\frac{25}{2}.$$</p>
<p>Intersecandolo con $BC$ (asse $x$, $y=0$) si ottiene $N\left(\frac{25}{6};0\right)$, quindi $BN=\frac{25}{6}$.</p>
<p>La parte del triangolo più vicina a $B$ è il triangolo $BMN$, dove $M$ è il punto medio di $AB$: $M\left(\frac{3}{2};2\right)$. La sua area è</p>
<p>$$A_{BMN}=\frac{1}{2}\cdot BN\cdot y_M=\frac{1}{2}\cdot\frac{25}{6}\cdot 2=\frac{25}{6}.$$</p>
<p>Per la probabilità geometrica:</p>
<p>$$P=\frac{A_{BMN}}{A_{ABC}}=\frac{\frac{25}{6}}{12}=\frac{25}{72}\approx 0{,}347\approx 34{,}7\%.$$</p>
""",
    },
    {
        "id": "2016-sup-q9",
        "anno": 2016,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q9",
        "etichetta": "Quesito 9",
        "argomento": "Successioni e serie geometriche",
        "argomentoKey": "funzioni",
        "categoria": "Funzioni e limiti",
        "fonte": "Esame di Stato 2016 · Sessione Suppletiva · Quesito 9",
        "fonteBreve": "2016 Suppletiva · Q9",
        "suggerimento": "I diametri sono in progressione geometrica di ragione $\\frac{3}{5}$. La distanza $AE$ è la somma alternata $d_1-d_2+d_3-\\dots$, la lunghezza del cammino è la somma delle semicirconferenze $\\frac{\\pi}{2}d_n$.",
        "testoHtml": r"""
<p>Una curva «a spirale» inizia nel punto $A$, come indicato in figura, ed è formata congiungendo un numero infinito di semicirconferenze di diametri sempre più piccoli. Il diametro $d_1$ della prima semicirconferenza è di $80\,\text{cm}$. Il diametro $d_2$ della seconda è pari ai $\frac{3}{5}$ di $d_1$. Il diametro $d_3$ della terza è pari ai $\frac{3}{5}$ di $d_2$, e così via: $d_{n+1}=\frac{3}{5}d_n$ per ogni $n$.</p>
<p>Con lo sviluppo della curva, gli estremi delle varie semicirconferenze tendono al cosiddetto «occhio» $E$ della spirale (ossia l'unico punto contenuto in tutti i vari diametri).</p>
<p>Qual è la distanza (in linea retta) tra il punto $A$ e il punto $E$? E qual è la lunghezza del cammino che va da $A$ a $E$, percorrendo l'intera curva?</p>
""",
        "soluzioneHtml": r"""
<p>I diametri formano una progressione geometrica di primo termine $d_1=80$ e ragione $q=\frac{3}{5}$:</p>
<p>$$d_n=80\left(\frac{3}{5}\right)^{n-1}.$$</p>
<p><strong>Distanza $AE$.</strong> Ogni diametro è percorso alternativamente in un verso e nell'altro, quindi</p>
<p>$$AE=d_1-d_2+d_3-d_4+\dots=80\left[1-\frac{3}{5}+\left(\frac{3}{5}\right)^{2}-\left(\frac{3}{5}\right)^{3}+\dots\right].$$</p>
<p>È una serie geometrica di ragione $-\frac{3}{5}$:</p>
<p>$$AE=\frac{80}{1+\frac{3}{5}}=\frac{80}{\frac{8}{5}}=50\,\text{cm}.$$</p>
<p><strong>Lunghezza del cammino.</strong> Ogni tratto è una semicirconferenza di lunghezza $\frac{\pi}{2}d_n$:</p>
<p>$$L=\sum_{n=1}^{+\infty}\frac{\pi}{2}d_n=\frac{\pi}{2}\cdot 80\sum_{n=0}^{+\infty}\left(\frac{3}{5}\right)^{n}=40\pi\cdot\frac{1}{1-\frac{3}{5}}=40\pi\cdot\frac{5}{2}=100\pi\,\text{cm}.$$</p>
<p>Quindi $AE=50\,\text{cm}$ e la lunghezza della spirale è $L=100\pi\,\text{cm}\approx 314{,}2\,\text{cm}$.</p>
""",
    },
    {
        "id": "2016-sup-q10",
        "anno": 2016,
        "sessione": "Suppletiva",
        "tipo": "Quesito",
        "numero": "Q10",
        "etichetta": "Quesito 10",
        "argomento": "Limiti all'infinito",
        "argomentoKey": "funzioni",
        "categoria": "Funzioni e limiti",
        "fonte": "Esame di Stato 2016 · Sessione Suppletiva · Quesito 10",
        "fonteBreve": "2016 Suppletiva · Q10",
        "suggerimento": "Il numeratore è limitato (tra $-71$ e $75$), il denominatore tende a $+\\infty$ perché $5x-\\sin^{2}(\\cdots)\\ge 5x-1$.",
        "testoHtml": r"""
<p>Si stabilisca il valore del limite:</p>
<p>$$\lim_{x\to+\infty}\frac{2-73\cos^{3}\left(4x+\frac{\pi}{11}\right)}{5x-\sin^{2}\left(x-\frac{\pi}{7}\right)},$$</p>
<p>motivando adeguatamente la risposta.</p>
""",
        "soluzioneHtml": r"""
<p>Poiché $-1\le\cos\left(4x+\frac{\pi}{11}\right)\le 1$, si ha $-1\le\cos^{3}(\cdots)\le 1$ e quindi il numeratore è limitato:</p>
<p>$$-71\le 2-73\cos^{3}\left(4x+\frac{\pi}{11}\right)\le 75.$$</p>
<p>Per il denominatore, essendo $0\le\sin^{2}(\cdots)\le 1$,</p>
<p>$$5x-\sin^{2}\left(x-\frac{\pi}{7}\right)\ge 5x-1\;\xrightarrow[x\to+\infty]{}\;+\infty.$$</p>
<p>Il limite è dunque del tipo «quantità limitata diviso quantità che tende a $+\infty$»:</p>
<p>$$\lim_{x\to+\infty}\frac{2-73\cos^{3}\left(4x+\frac{\pi}{11}\right)}{5x-\sin^{2}\left(x-\frac{\pi}{7}\right)}=0.$$</p>
""",
    },
    # ------------------------------------------------------------------ #
    # 2016 · Sessione Straordinaria
    # ------------------------------------------------------------------ #
    {
        "id": "2016-str-p1",
        "anno": 2016,
        "sessione": "Straordinaria",
        "tipo": "Problema",
        "numero": "P1",
        "etichetta": "Problema 1",
        "argomento": "Cono, funzioni e ottimizzazione",
        "argomentoKey": "derivate",
        "categoria": "Derivate e studio di funzione",
        "fonte": "Esame di Stato 2016 · Sessione Straordinaria · Problema 1",
        "fonteBreve": "2016 Straordinaria · P1",
        "suggerimento": "Similitudine: $h=3r$. Con $V=\\frac13\\pi r^{2}h=12\\pi t$ ricavi $r(t)=\\sqrt[3]{12t}$ e $h(t)=3\\sqrt[3]{12t}$. Per la parte 4: apotema $a=4\\sqrt{10}$, $r^{2}=160-h^{2}$ e $V(h)=\\frac{\\pi}{3}h(160-h^{2})$.",
        "testoHtml": r"""
<p>Sei addetto alla gestione di una macchina utensile in cui è presente un contenitore di olio lubrificante avente la forma di un cono circolare retto col vertice rivolto verso il basso. Il raggio di base $r$ del cono è $4\,\text{cm}$ mentre l'altezza $h$ è $12\,\text{cm}$. In tale contenitore, inizialmente vuoto, viene versato automaticamente dell'olio lubrificante alla velocità di $12\pi\,\text{cm}^{3}/\text{s}$. Devi assicurarti che il processo avvenga correttamente, senza produrre traboccamenti di olio.</p>
<ol>
  <li>Determina l'espressione della funzione $h(t)$, che rappresenta il livello $h$ (in cm) raggiunto dall'olio all'istante $t$ (in secondi) e la velocità con la quale cresce il livello dell'olio durante il riempimento del contenitore.</li>
  <li>Al fine di programmare il processo di versamento da parte della macchina utensile, determina il tempo $t_R$ necessario perché il contenitore sia riempito fino al 75% della sua altezza.</li>
  <li>Devi realizzare un indicatore graduato, da porre lungo l'apotema del cono, che indichi il volume $V$ di olio presente nel recipiente in corrispondenza del livello raggiunto dall'olio $l_A$, misurato all'apotema. Individua l'espressione della funzione $V(l_A)$ da utilizzare per realizzare tale indicatore graduato.</li>
  <li>A causa di un cambiamento nell'utilizzo della macchina, ti viene richiesto di progettare un nuovo e più capiente recipiente conico, avente apotema $a$ uguale a quello del contenitore attualmente in uso. Determina i valori di $h$ e di $r$ in corrispondenza dei quali il volume del cono è massimo e verifica, a parità di flusso di olio in ingresso e di tempo di riempimento $t_R$, a quale livello di riempimento si arriva. È ancora pari al 75% dell'altezza?</li>
</ol>
""",
        "soluzioneHtml": r"""
<p>Indichiamo con $H=12$, $R=4$ le dimensioni del serbatoio e con $h(t)$, $r(t)$ altezza e raggio della parte di cono riempita all'istante $t$.</p>
<p><strong>1.</strong> Per la similitudine dei triangoli: $h(t):r(t)=12:4$, quindi $h(t)=3r(t)$.</p>
<p>L'olio versato in $t$ secondi è $Q=12\pi t$. Imponendo che il volume del cono di altezza $h(t)$ e raggio $r(t)$ sia $Q$:</p>
<p>$$\frac{1}{3}\pi\,r^{2}h=\frac{1}{3}\pi\,r^{2}\cdot 3r=\pi r^{3}=12\pi t\;\Longrightarrow\;r^{3}(t)=12t\;\Longrightarrow\;r(t)=\sqrt[3]{12t},$$</p>
<p>$$h(t)=3\sqrt[3]{12t},\qquad t\ge 0.$$</p>
<p>La velocità di crescita del livello è</p>
<p>$$h'(t)=3\cdot\frac{1}{3}(12t)^{-2/3}\cdot 12=\frac{12}{\sqrt[3]{(12t)^{2}}}\,\text{cm/s}.$$</p>
<p><strong>2.</strong> Il $75\%$ di $H$ è $\frac{3}{4}\cdot 12=9\,\text{cm}$. Da $3\sqrt[3]{12t_R}=9$:</p>
<p>$$\sqrt[3]{12t_R}=3\;\Longrightarrow\;12t_R=27\;\Longrightarrow\;t_R=\frac{27}{12}=\frac{9}{4}=2{,}25\,\text{s}.$$</p>
<p><strong>3.</strong> Sull'apotema del cono: $h^{2}+r^{2}=l_A^{2}$, cioè $(3r)^{2}+r^{2}=10r^{2}=l_A^{2}$, da cui</p>
<p>$$r=\frac{l_A}{\sqrt{10}},\qquad h=\frac{3l_A}{\sqrt{10}}.$$</p>
<p>Il volume in funzione di $l_A$ è</p>
<p>$$V(l_A)=\frac{1}{3}\pi\,r^{2}h=\frac{1}{3}\pi\cdot\frac{l_A^{2}}{10}\cdot\frac{3l_A}{\sqrt{10}}=\frac{\pi\,l_A^{3}}{10\sqrt{10}}=\frac{\pi\sqrt{10}}{100}\,l_A^{3}.$$</p>
<p><strong>4.</strong> L'apotema del serbatoio attuale è</p>
<p>$$a=\sqrt{H^{2}+R^{2}}=\sqrt{12^{2}+4^{2}}=\sqrt{160}=4\sqrt{10}\,\text{cm}.$$</p>
<p>Nel nuovo cono, con lo stesso apotema: $r^{2}=a^{2}-h^{2}=160-h^{2}$, quindi</p>
<p>$$V(h)=\frac{1}{3}\pi\,r^{2}h=\frac{\pi}{3}\,h\left(160-h^{2}\right),$$</p>
<p>$$V'(h)=\frac{\pi}{3}\left(160-3h^{2}\right)=0\;\Longrightarrow\;h=\sqrt{\frac{160}{3}}=\frac{4\sqrt{30}}{3}\approx 7{,}30\,\text{cm}.$$</p>
<p>$V'$ è positivo prima di tale valore e negativo dopo (concavità verso il basso): è il massimo. Il raggio corrispondente è</p>
<p>$$r=\sqrt{160-\frac{160}{3}}=\sqrt{\frac{320}{3}}=\frac{8\sqrt{15}}{3}\approx 10{,}33\,\text{cm}.$$</p>
<p>Il volume versato in $t_R=2{,}25\,\text{s}$ è $12\pi\cdot 2{,}25=27\pi\,\text{cm}^{3}$. Nel nuovo cono il rapporto tra raggio e altezza è</p>
<p>$$\frac{r}{h}=\frac{8\sqrt{15}/3}{4\sqrt{30}/3}=\sqrt{2}\;\Longrightarrow\;r=\sqrt{2}\,h.$$</p>
<p>Imponendo $V=\frac{1}{3}\pi\,r^{2}h=\frac{1}{3}\pi\cdot 2h^{2}\cdot h=\frac{2}{3}\pi h^{3}=27\pi$:</p>
<p>$$h^{3}=\frac{81}{2}\;\Longrightarrow\;h=\sqrt[3]{\frac{81}{2}}\approx 3{,}43\,\text{cm}.$$</p>
<p>Il $75\%$ dell'altezza del nuovo serbatoio è circa $0{,}75\cdot 7{,}30\approx 5{,}48\,\text{cm}$, maggiore di $3{,}43\,\text{cm}$: <strong>no</strong>, il livello raggiunto non è più il $75\%$ (è circa il $47\%$).</p>
""",
    },
    {
        "id": "2016-str-q1",
        "anno": 2016,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q1",
        "etichetta": "Quesito 1",
        "argomento": "Limiti e funzioni composte",
        "argomentoKey": "funzioni",
        "categoria": "Funzioni e limiti",
        "fonte": "Esame di Stato 2016 · Sessione Straordinaria · Quesito 1",
        "fonteBreve": "2016 Straordinaria · Q1",
        "suggerimento": "Usa le equivalenze asintotiche per $x\\to 0$: $\\sin u\\sim u$, $\\cos x-1\\sim -\\frac{x^{2}}{2}$, $\\ln(1+u)\\sim u$ con $u=\\cos^{2}x-1$.",
        "testoHtml": r"""
<p>Calcolare il limite:</p>
<p>$$\lim_{x\to 0}\frac{\sin\left(\cos x-1\right)}{\ln\left(\cos^{2}x\right)}.$$</p>
""",
        "soluzioneHtml": r"""
<p>Per $x\to 0$ valgono le equivalenze asintotiche:</p>
<p>$$\sin\left(\cos x-1\right)\sim \cos x-1$$</p>
<p>perché $\cos x-1\to 0$; inoltre</p>
<p>$$\cos x-1\sim -\frac{x^{2}}{2}.$$</p>
<p>Al denominatore, poiché $\cos^{2}x-1\to 0$,</p>
<p>$$\ln\left(\cos^{2}x\right)=\ln\left[1+\left(\cos^{2}x-1\right)\right]\sim\cos^{2}x-1=\left(\cos x-1\right)\left(\cos x+1\right)\sim\left(-\frac{x^{2}}{2}\right)\cdot 2=-x^{2}.$$</p>
<p>Pertanto</p>
<p>$$\lim_{x\to 0}\frac{\sin\left(\cos x-1\right)}{\ln\left(\cos^{2}x\right)}=\lim_{x\to 0}\frac{-\frac{x^{2}}{2}}{-x^{2}}=\frac{1}{2}.$$</p>
""",
    },
    {
        "id": "2016-str-q2",
        "anno": 2016,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q2",
        "etichetta": "Quesito 2",
        "argomento": "Probabilità e distribuzione binomiale",
        "argomentoKey": "probabilita",
        "categoria": "Probabilità, combinatorio e statistica",
        "fonte": "Esame di Stato 2016 · Sessione Straordinaria · Quesito 2",
        "fonteBreve": "2016 Straordinaria · Q2",
        "suggerimento": "Conviene usare il complementare: $P(X\\ge 1)=1-P(X=0)=1-0{,}96^{n}$. Calcolalo per $n=40$ e $n=80$.",
        "testoHtml": r"""
<p>In media, il $4\%$ dei passeggeri dei tram di una città non paga il biglietto. Qual è la probabilità che ci sia almeno un passeggero senza biglietto in un tram con $40$ persone? Se il numero di persone raddoppia, la probabilità raddoppia?</p>
""",
        "soluzioneHtml": r"""
<p>Sia $X$ il numero di passeggeri senza biglietto in un tram con $40$ persone: $X\sim\operatorname{Bin}(40;\,0{,}04)$. La probabilità che almeno uno non paghi è</p>
<p>$$P(X\ge 1)=1-P(X=0)=1-(0{,}96)^{40}\approx 1-0{,}195=0{,}805\approx 80{,}5\%.$$</p>
<p>Con $80$ passeggeri:</p>
<p>$$P(X\ge 1)=1-(0{,}96)^{80}\approx 1-0{,}038=0{,}962\approx 96{,}2\%.$$</p>
<p>La probabilità <strong>non raddoppia</strong> (raddoppiando $80{,}5\%$ si supererebbe $1$, impossibile): passa da circa $80{,}5\%$ a circa $96{,}2\%$.</p>
""",
    },
    {
        "id": "2016-str-q3",
        "anno": 2016,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q3",
        "etichetta": "Quesito 3",
        "argomento": "Parabole tangenti",
        "argomentoKey": "derivate",
        "categoria": "Geometria analitica nel piano",
        "fonte": "Esame di Stato 2016 · Sessione Straordinaria · Quesito 3",
        "fonteBreve": "2016 Straordinaria · Q3",
        "suggerimento": "Due grafici sono tangenti in $x$ se hanno lo stesso valore e la stessa derivata: $x^{2}=-x^{2}+4x-a$ e $2x=-2x+4$.",
        "testoHtml": r"""
<p>Determinare il parametro reale $a$ in modo che i grafici di $y=x^{2}$ e di $y=-x^{2}+4x-a$ risultino tangenti e stabilire le coordinate del punto di tangenza.</p>
""",
        "soluzioneHtml": r"""
<p>Indichiamo con $f(x)=x^{2}$ e $g(x)=-x^{2}+4x-a$. Affinché i grafici siano tangenti in un punto di ascissa $x$, deve esistere $x$ tale che</p>
<p>$$\begin{cases}f(x)=g(x)\\ f'(x)=g'(x)\end{cases}\;\Longrightarrow\;\begin{cases}x^{2}=-x^{2}+4x-a\\ 2x=-2x+4\end{cases}$$</p>
<p>Dalla seconda equazione: $4x=4\Rightarrow x=1$. Sostituendo nella prima:</p>
<p>$$1=-1+4-a\;\Longrightarrow\;a=2.$$</p>
<p>Il punto di tangenza è $f(1)=1$, quindi</p>
<p>$$P(1;1).$$</p>
""",
    },
    {
        "id": "2016-str-q5",
        "anno": 2016,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q5",
        "etichetta": "Quesito 5",
        "argomento": "Probabilità e teorema di Bayes",
        "argomentoKey": "probabilita",
        "categoria": "Probabilità, combinatorio e statistica",
        "fonte": "Esame di Stato 2016 · Sessione Straordinaria · Quesito 5",
        "fonteBreve": "2016 Straordinaria · Q5",
        "suggerimento": "Probabilità a priori dei capannoni: $P(C_1)=0{,}6$, $P(C_2)=0{,}4$. Usa il teorema di Bayes: $P(C_2\\mid D)=\\frac{P(C_2)P(D\\mid C_2)}{P(C_1)P(D\\mid C_1)+P(C_2)P(D\\mid C_2)}$.",
        "testoHtml": r"""
<p>Un'azienda produce, in due capannoni vicini, scatole da imballaggio. Nel primo capannone si producono $600$ scatole al giorno delle quali il $3\%$ difettose, mentre nel secondo capannone se ne producono $400$ con il $2\%$ di pezzi difettosi. La produzione viene immagazzinata in un unico capannone dove, nel corso di un controllo casuale sulla produzione di una giornata, si trova una scatola difettosa. Qual è la probabilità che la scatola provenga dal secondo capannone?</p>
""",
        "soluzioneHtml": r"""
<p>Su $1000$ scatole totali: $P(C_1)=\dfrac{600}{1000}=0{,}6$, $P(C_2)=\dfrac{400}{1000}=0{,}4$. Inoltre</p>
<p>$$P(D\mid C_1)=0{,}03,\qquad P(D\mid C_2)=0{,}02.$$</p>
<p>Dal teorema di Bayes:</p>
<p>$$P(C_2\mid D)=\frac{P(C_2)\,P(D\mid C_2)}{P(C_1)\,P(D\mid C_1)+P(C_2)\,P(D\mid C_2)}$$</p>
<p>$$=\frac{0{,}4\cdot 0{,}02}{0{,}6\cdot 0{,}03+0{,}4\cdot 0{,}02}=\frac{0{,}008}{0{,}018+0{,}008}=\frac{0{,}008}{0{,}026}=\frac{4}{13}\approx 0{,}308\approx 30{,}8\%.$$</p>
""",
    },
    {
        "id": "2016-str-q6",
        "anno": 2016,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q6",
        "etichetta": "Quesito 6",
        "argomento": "Triangolo in un semicerchio",
        "argomentoKey": "trigonometria",
        "categoria": "Goniometria e trigonometria",
        "fonte": "Esame di Stato 2016 · Sessione Straordinaria · Quesito 6",
        "fonteBreve": "2016 Straordinaria · Q6",
        "suggerimento": "Indica con $\\theta$ l'angolo tra i due raggi che vanno ai vertici sul semicerchio: l'area è $\\frac{1}{2}\\cdot 10\\cdot 10\\cdot\\sin\\theta$.",
        "testoHtml": r"""
<p>In un semicerchio di raggio $r=10$ è inscritto un triangolo in modo che due vertici si trovino sulla semicirconferenza e il terzo vertice si trovi nel centro del cerchio. Qual è l'area massima che può assumere tale triangolo?</p>
""",
        "soluzioneHtml": r"""
<p>Siano $C$ e $D$ i due vertici sulla semicirconferenza e $O$ il centro. Allora $OC=OD=r=10$. Detto $\theta=\widehat{COD}$ l'angolo al centro, l'area del triangolo è</p>
<p>$$A(\theta)=\frac{1}{2}\cdot OC\cdot OD\cdot\sin\theta=\frac{1}{2}\cdot 10\cdot 10\cdot\sin\theta=50\sin\theta.$$</p>
<p>Poiché il massimo di $\sin\theta$ è $1$ (per $\theta=\frac{\pi}{2}$), l'area massima è</p>
<p>$$A_{\max}=50\,\text{unità}^{2}.$$</p>
<p>Si ottiene quando i due raggi sono perpendicolari: il triangolo è rettangolo isoscele con cateti $10$.</p>
""",
    },
    {
        "id": "2016-str-q7",
        "anno": 2016,
        "sessione": "Straordinaria",
        "tipo": "Quesito",
        "numero": "Q7",
        "etichetta": "Quesito 7",
        "argomento": "Limiti di successioni",
        "argomentoKey": "funzioni",
        "categoria": "Funzioni e limiti",
        "fonte": "Esame di Stato 2016 · Sessione Straordinaria · Quesito 7",
        "fonteBreve": "2016 Straordinaria · Q7",
        "suggerimento": "Riconduci al limite notevole $\\lim_{x\\to\\infty}\\left(1+\\frac{1}{x}\\right)^{x}=e$: eleva a $-3$ l'espressione con $n/3$.",
        "testoHtml": r"""
<p>Calcolare, se esiste, il limite della seguente successione esplicitando il procedimento seguito:</p>
<p>$$\lim_{n\to\infty}\left(1+\frac{3}{n}\right)^{-n}.$$</p>
""",
        "soluzioneHtml": r"""
<p>Riscriviamo l'espressione in modo da usare il limite notevole $\lim_{x\to\infty}\left(1+\frac{1}{x}\right)^{x}=e$:</p>
<p>$$\left(1+\frac{3}{n}\right)^{-n}=\left(1+\frac{1}{\frac{n}{3}}\right)^{-n}=\left[\left(1+\frac{1}{\frac{n}{3}}\right)^{n/3}\right]^{-3}.$$</p>
<p>Poiché, per $n\to\infty$, $\frac{n}{3}\to\infty$, la base tra parentesi quadre tende a $e$. Quindi</p>
<p>$$\lim_{n\to\infty}\left(1+\frac{3}{n}\right)^{-n}=e^{-3}=\frac{1}{e^{3}}.$$</p>
""",
    },
]
