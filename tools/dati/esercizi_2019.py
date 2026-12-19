# -*- coding: utf-8 -*-
"""Esercizi 2019 — Esame di Stato, Liceo Scientifico (Matematica e Fisica: solo quesiti di Matematica).

Inclusi: funzioni/limiti, derivate, geometria euclidea, probabilità.
Esclusi: integrali/aree/volumi, equazioni differenziali, geometria analitica nello spazio, quesiti di Fisica.
"""

def _x(sess, num, etich, arg, key, cat, sugg, testo, sol):
    return {
        "id": "2019-%s-%s" % (sess[:3].lower(), num.lower()),
        "anno": 2019, "sessione": sess, "tipo": "Quesito", "numero": num,
        "etichetta": etich, "argomento": arg, "argomentoKey": key, "categoria": cat,
        "fonte": "Esame di Stato 2019 · Sessione %s · %s" % (sess, etich),
        "fonteBreve": "2019 %s · %s" % (sess, num),
        "suggerimento": sugg, "testoHtml": testo, "soluzioneHtml": sol,
    }

ESERCIZI = [
    # ----------------------------- ORDINARIA ----------------------------- #
    _x("Ordinaria", "Q1", "Quesito 1", "Funzione razionale: massimi e minimi", "derivate", "Derivate e studio di funzione",
       "Gli zeri del numeratore sono $0$ e $\\frac{12}{5}$; gli asintoti verticali $x=\\pm3$ danno $d=-9$; l'asintoto orizzontale $y=5$ fissa il fattore $5$. Poi studia il segno di $f'$.",
       r"""
<p>Una data funzione è esprimibile nella forma</p>
<p>$$f(x)=\frac{p(x)}{x^{2}+d},$$</p>
<p>dove $d\in\mathbb{R}$ e $p(x)$ è un polinomio. Il grafico di $f$ interseca l'asse $x$ nei punti di ascisse $0$ e $\frac{12}{5}$ e ha come asintoti le rette di equazione $x=3$, $x=-3$ e $y=5$. Determinare i punti di massimo e di minimo relativi della funzione $f$.</p>
""",
       r"""
<p>Poiché $f(0)=0$ e $f\!\left(\frac{12}{5}\right)=0$, il polinomio $p$ si fattorizza come</p>
<p>$$p(x)=x\left(x-\frac{12}{5}\right)q(x).$$</p>
<p>Gli asintoti verticali in $x=\pm 3$ dicono che il denominatore si annulla per $x=\pm 3$:</p>
<p>$$x^{2}+d=(x+3)(x-3)=x^{2}-9\;\Longrightarrow\;d=-9.$$</p>
<p>L'asintoto orizzontale $y=5$ impone</p>
<p>$$\lim_{x\to\infty}\frac{x\left(x-\frac{12}{5}\right)q(x)}{x^{2}-9}=5\;\Longrightarrow\;q(x)=5$$</p>
<p>(deve essere un polinomio costante di grado $0$, altrimenti il limite sarebbe infinito o nullo). Quindi</p>
<p>$$f(x)=\frac{5x\left(x-\frac{12}{5}\right)}{x^{2}-9}=\frac{5x^{2}-12x}{x^{2}-9}.$$</p>
<p>La derivata è</p>
<p>$$f'(x)=\frac{(10x-12)(x^{2}-9)-(5x^{2}-12x)\cdot 2x}{(x^{2}-9)^{2}}$$</p>
<p>$$=\frac{10x^{3}-90x-12x^{2}+108-10x^{3}+24x^{2}}{(x^{2}-9)^{2}}=\frac{12x^{2}-90x+108}{(x^{2}-9)^{2}}=\frac{6(x-6)(2x-3)}{(x^{2}-9)^{2}}.$$</p>
<p>Il denominatore è sempre positivo; il segno di $f'$ è quindi quello di $(x-6)(2x-3)$:</p>
<ul>
  <li>$f'>0$ per $x<\frac{3}{2}$ (esclusi $x=\pm3$) e per $x>6$;</li>
  <li>$f'<0$ per $\frac{3}{2}<x<6$.</li>
</ul>
<p>Dunque $x=\frac{3}{2}$ è un punto di <strong>massimo relativo</strong> e $x=6$ di <strong>minimo relativo</strong>:</p>
<p>$$f\!\left(\frac{3}{2}\right)=\frac{\frac{45}{4}-18}{\frac{9}{4}-9}=\frac{-\frac{27}{4}}{-\frac{27}{4}}=1,\qquad f(6)=\frac{180-72}{36-9}=\frac{108}{27}=4.$$</p>
<p>Massimo relativo in $\left(\frac{3}{2};\,1\right)$, minimo relativo in $(6;\,4)$.</p>
"""),
    _x("Ordinaria", "Q2", "Quesito 2", "Polinomio dispari e limite", "funzioni", "Funzioni e limiti",
       "Raccogli $x$: $g(x)=x(1+x^{2}+x^{4}+\\dots+x^{2018})$; la parentesi è sempre positiva. Per il limite ricorda che l'esponenziale $1{,}1^{x}$ batte qualsiasi potenza $x^{k}$.",
       r"""
<p>È assegnata la funzione</p>
<p>$$g(x)=\sum_{n=1}^{1010}x^{2n-1}=x+x^{3}+x^{5}+x^{7}+\dots+x^{2017}+x^{2019}.$$</p>
<p>Provare che esiste un solo $x_0\in\mathbb{R}$ tale che $g(x_0)=0$. Determinare inoltre il valore di</p>
<p>$$\lim_{x\to+\infty}\frac{g(x)}{1{,}1^{x}}.$$</p>
""",
       r"""
<p>Raccogliamo $x$:</p>
<p>$$g(x)=x\left(1+x^{2}+x^{4}+\dots+x^{2018}\right)=x\cdot h(x).$$</p>
<p>La parentesi $h(x)=1+x^{2}+\dots+x^{2018}$ è somma di quadrati (più $1$): $h(x)\ge 1>0$ per ogni $x\in\mathbb{R}$. Pertanto</p>
<p>$$g(x)=0\iff x=0.$$</p>
<p>L'unico zero è quindi $x_0=0$.</p>
<p>Per il limite, osserviamo che per ogni $k\ge 1$ fissato vale $\lim_{x\to+\infty}\frac{x^{k}}{1{,}1^{x}}=0$ (una funzione esponenziale con base $>1$ tende a infinito più rapidamente di qualunque potenza). Di conseguenza</p>
<p>$$\lim_{x\to+\infty}\frac{g(x)}{1{,}1^{x}}=\lim_{x\to+\infty}\left(\frac{x}{1{,}1^{x}}+\frac{x^{3}}{1{,}1^{x}}+\dots+\frac{x^{2019}}{1{,}1^{x}}\right)=0.$$</p>
"""),
    _x("Ordinaria", "Q3", "Quesito 3", "Parallelepipedo a base quadrata", "derivate", "Derivate e studio di funzione",
       "Base quadrata di lato $l$, altezza $h$: $S=2l^{2}+4lh\\Rightarrow h=\\frac{S-2l^{2}}{4l}$. La somma degli spigoli è $8l+4h=4(2l+h)$: studia $2l+h$ in funzione di $l$.",
       r"""
<p>Tra tutti i parallelepipedi rettangoli a base quadrata, con superficie totale di area $S$, determinare quello per cui la somma delle lunghezze degli spigoli è minima.</p>
""",
       r"""
<p>Sia $l$ il lato della base quadrata e $h$ l'altezza. La superficie totale è</p>
<p>$$S=2l^{2}+4lh\;\Longrightarrow\;h=\frac{S-2l^{2}}{4l},\qquad 0<l<\sqrt{\frac{S}{2}}.$$</p>
<p>La somma delle lunghezze degli spigoli è</p>
<p>$$L=8l+4h=4(2l+h).$$</p>
<p>Minimizzare $L$ equivale a minimizzare $A(l)=2l+h$:</p>
<p>$$A(l)=2l+\frac{S-2l^{2}}{4l}=\frac{6l^{2}+S}{4l}.$$</p>
<p>$$A'(l)=\frac{12l\cdot 4l-(6l^{2}+S)\cdot 4}{16l^{2}}=\frac{6l^{2}-S}{4l^{2}}.$$</p>
<p>$A'(l)=0\;\Rightarrow\;l^{2}=\frac{S}{6}\;\Rightarrow\;l=\sqrt{\frac{S}{6}}$. Il segno di $A'$ è negativo per $l<\sqrt{\frac{S}{6}}$ e positivo dopo: è un minimo.</p>
<p>Nel corrispondente parallelepipedo:</p>
<p>$$h=\frac{S-2\cdot\frac{S}{6}}{4\sqrt{\frac{S}{6}}}=\frac{\frac{2S}{3}}{4\sqrt{\frac{S}{6}}}=\frac{S}{6\sqrt{\frac{S}{6}}}=\sqrt{\frac{S}{6}}=l.$$</p>
<p>Il minimo si ottiene per il <strong>cubo</strong> di spigolo</p>
<p>$$l=h=\sqrt{\frac{S}{6}},$$</p>
<p>con somma degli spigoli $L_{\min}=12\sqrt{\frac{S}{6}}$.</p>
"""),
    _x("Ordinaria", "Q5", "Quesito 5", "Probabilità: quattro dadi", "probabilita", "Probabilità, combinatorio e statistica",
       "Casi possibili $6^{4}=1296$. Somma $\\le5$: sole uscite $(1,1,1,1)$ o permutazioni di $(2,1,1,1)$. Prodotto multiplo di 3: complementare senza 3 né 6 ($4^{4}$ casi). Massimo 4: casi con tutti $\\le4$ meno quelli con tutti $\\le3$.",
       r"""
<p>Si lanciano $4$ dadi con facce numerate da $1$ a $6$.</p>
<ul>
  <li>Qual è la probabilità che la somma dei $4$ numeri usciti non superi $5$?</li>
  <li>Qual è la probabilità che il prodotto dei $4$ numeri usciti sia multiplo di $3$?</li>
  <li>Qual è la probabilità che il massimo numero uscito sia $4$?</li>
</ul>
""",
       r"""
<p>I casi possibili, equiprobabili, sono $6^{4}=1296$.</p>
<p><strong>Somma $\le 5$:</strong> la somma minima è $4$ (tutti $1$): $1$ caso. Somma $5$: un dado mostra $2$ e tre mostrano $1$: $4$ casi. In totale $5$ casi:</p>
<p>$$P_1=\frac{5}{1296}\approx 0{,}39\%.$$</p>
<p><strong>Prodotto multiplo di 3:</strong> equivale ad avere almeno un dado pari a $3$ o $6$. Passiamo al complementare: nessun dado mostra $3$ né $6$, cioè ogni dado mostra uno di $\{1,2,4,5\}$: $4^{4}=256$ casi.</p>
<p>$$P_2=1-\frac{4^{4}}{6^{4}}=1-\frac{256}{1296}=\frac{1040}{1296}=\frac{65}{81}\approx 80{,}2\%.$$</p>
<p><strong>Massimo $4$:</strong> tutti i dadi mostrano un numero $\le 4$ ($4^{4}$ casi), escludendo i casi in cui tutti sono $\le 3$ ($3^{4}$ casi):</p>
<p>$$P_3=\frac{4^{4}-3^{4}}{6^{4}}=\frac{256-81}{1296}=\frac{175}{1296}\approx 13{,}5\%.$$</p>
"""),
    # ----------------------------- SUPPLETIVA ----------------------------- #
    _x("Suppletiva", "Q1", "Quesito 1", "Limiti e logaritmi", "funzioni", "Funzioni e limiti",
       "Scrivi $x^{a}+x^{b}=x^{a}\\left(1+x^{b-a}\\right)$: $\\log_{x}(x^{a}+x^{b})=a+\\frac{\\ln(1+x^{b-a})}{\\ln x}$. Se $a>b$ il termine tende a $0$; se $a=b$ resta $\\frac{\\ln 2}{\\ln x}\\to0$.",
       r"""
<p>Fissati i numeri reali positivi $a$ e $b$, con $a\ge b$, provare che</p>
<p>$$\lim_{x\to+\infty}\log_{x}\left(x^{a}+x^{b}\right)=a.$$</p>
""",
       r"""
<p>Per il cambiamento di base, $\log_x y=\frac{\ln y}{\ln x}$ per $x>0$, $x\ne1$ e $y>0$. Raccogliendo $x^{a}$:</p>
<p>$$\log_{x}\left(x^{a}+x^{b}\right)=\log_{x}\left[x^{a}\left(1+x^{b-a}\right)\right]=a+\log_{x}\left(1+x^{b-a}\right).$$</p>
<p><strong>Se $a>b$:</strong> $b-a<0$, quindi $x^{b-a}\to 0$ e</p>
<p>$$\log_{x}\left(1+x^{b-a}\right)=\frac{\ln\left(1+x^{b-a}\right)}{\ln x}\xrightarrow[x\to+\infty]{}\frac{0}{+\infty}=0,$$</p>
<p>dunque il limite è $a$.</p>
<p><strong>Se $a=b$:</strong> $x^{a}+x^{b}=2x^{a}$, quindi</p>
<p>$$\log_{x}\left(2x^{a}\right)=a+\frac{\ln 2}{\ln x}\xrightarrow[x\to+\infty]{}a+0=a.$$</p>
<p>In entrambi i casi il limite vale $a$.</p>
"""),
    _x("Suppletiva", "Q3", "Quesito 3", "Rombo e punti medi", "geometria", "Geometria euclidea",
       "Unisci i punti medi dei lati: per il teorema del segmento congiungente i punti medi, i lati del quadrilatero sono paralleli alle diagonali del rombo (e metà di esse). Le diagonali di un rombo sono perpendicolari.",
       r"""
<p>Dimostrare che il quadrilatero avente per vertici i punti medi dei lati di un rombo è un rettangolo.</p>
""",
       r"""
<p>Sia $ABCD$ un rombo e siano $E,F,G,H$ i punti medi dei lati $AB,BC,CD,DA$.</p>
<p>Nel triangolo $ABC$ il segmento $EF$ congiunge i punti medi di due lati, quindi</p>
<p>$$EF\parallel AC,\qquad EF=\frac{1}{2}AC.$$</p>
<p>Analogamente, nel triangolo $ACD$: $HG\parallel AC$ e $HG=\frac{1}{2}AC$. Dunque $EF\parallel HG$ e $EF=HG$: il quadrilatero $EFGH$ è un parallelogramma.</p>
<p>Nello stesso modo, nel triangolo $ABD$ si ha $EH\parallel BD$ (con $EH=\frac{1}{2}BD$), e nel triangolo $CBD$ si ha $FG\parallel BD$.</p>
<p>In un rombo le diagonali sono perpendicolari: $AC\perp BD$. Poiché $EF\parallel AC$ e $EH\parallel BD$, anche $EF\perp EH$.</p>
<p>Il parallelogramma $EFGH$ ha un angolo retto: è un <strong>rettangolo</strong>.</p>
"""),
    _x("Suppletiva", "Q5", "Quesito 5", "Valore medio del massimo di due dadi", "probabilita", "Probabilità, combinatorio e statistica",
       "$X=\\max(i,j)$: il valore $x$ compare in $2x-1$ coppie su $36$, quindi $P(X=x)=\\frac{2x-1}{36}$. La media attesa è $E[X]=\\sum_{x=1}^{6}x\\,\\frac{2x-1}{36}$.",
       r"""
<p>Una persona lancia simultaneamente due dadi da gioco, con facce numerate da $1$ a $6$, poi trascrive su un foglio il massimo dei due numeri usciti. Ripetendo molte volte la procedura, quale ci si può attendere che sarà la media dei valori trascritti?</p>
""",
       r"""
<p>Sia $X$ il massimo dei due punteggi. Le coppie ordinate possibili sono $36$; il valore $x$ compare come massimo in $2x-1$ coppie (quelle con almeno un dado uguale a $x$ e l'altro $\le x$):</p>
<p>$$P(X=x)=\frac{2x-1}{36},\qquad x=1,\dots,6.$$</p>
<p>La media attesa (speranza matematica) è</p>
<p>$$E[X]=\sum_{x=1}^{6}x\cdot\frac{2x-1}{36}=\frac{1}{36}\left(2\sum_{x=1}^{6}x^{2}-\sum_{x=1}^{6}x\right)=\frac{2\cdot 91-21}{36}=\frac{161}{36}\approx 4{,}47.$$</p>
<p>Ripetendo molte volte, la media dei valori trascritti si avvicina a $\dfrac{161}{36}\approx 4{,}47$.</p>
"""),
    # ---------------------------- STRAORDINARIA ---------------------------- #
    _x("Straordinaria", "Q1", "Quesito 1", "Limite in forma esponenziale", "funzioni", "Funzioni e limiti",
       "Scrivi $(1-\\sin x)^{1/x}=e^{\\frac{\\ln(1-\\sin x)}{x}}$: per $x\\to0$, $\\ln(1-\\sin x)\\sim -\\sin x\\sim -x$.",
       r"""
<p>Determinare il valore di questo limite:</p>
<p>$$\lim_{x\to 0}\left(1-\sin x\right)^{\frac{1}{x}}.$$</p>
""",
       r"""
<p>Riscriviamo la potenza in forma esponenziale (base positiva in un intorno di $0$):</p>
<p>$$\left(1-\sin x\right)^{1/x}=e^{\frac{\ln\left(1-\sin x\right)}{x}}.$$</p>
<p>Per $x\to 0$ si ha $\sin x\sim x$ e $\ln(1-\sin x)\sim -\sin x\sim -x$, quindi</p>
<p>$$\lim_{x\to 0}\frac{\ln\left(1-\sin x\right)}{x}=\lim_{x\to 0}\frac{-\sin x}{x}=-\lim_{x\to 0}\frac{\sin x}{x}=-1.$$</p>
<p>Pertanto</p>
<p>$$\lim_{x\to 0}\left(1-\sin x\right)^{1/x}=e^{-1}=\frac{1}{e}.$$</p>
"""),
    _x("Straordinaria", "Q3", "Quesito 3", "Triangolo rettangolo e mediana", "geometria", "Geometria euclidea",
       "$AM=BM=CM=\\frac{BC}{2}$: i triangoli $ABM$ e $ACM$ sono isosceli. Chiama $\\alpha=\\widehat{ABM}$ e $\\beta=\\widehat{ACM}$: $2\\alpha+2\\beta=180^\\circ\\Rightarrow\\alpha+\\beta=90^\\circ=\\widehat{BAC}$.",
       r"""
<p>Dato un triangolo $ABC$, sia $M$ il punto medio del lato $BC$. Dimostrare che, se la lunghezza di $AM$ è la metà di $BC$, allora $ABC$ è un triangolo rettangolo.</p>
""",
       r"""
<p>Poiché $M$ è il punto medio di $BC$, si ha $BM=MC=\frac{BC}{2}$. Per ipotesi $AM=\frac{BC}{2}$, quindi</p>
<p>$$AM=BM=MC.$$</p>
<p>I triangoli $ABM$ e $ACM$ sono isosceli. Detto $\widehat{ABM}=\alpha$ e $\widehat{ACM}=\beta$:</p>
<p>$$\widehat{BAM}=\widehat{ABM}=\alpha,\qquad \widehat{MAC}=\widehat{ACM}=\beta.$$</p>
<p>La somma degli angoli del triangolo $ABC$ è $180^\circ$:</p>
<p>$$\alpha+\beta+\left(\alpha+\beta\right)=180^\circ\;\Longrightarrow\;\alpha+\beta=90^\circ.$$</p>
<p>Ma $\widehat{BAC}=\widehat{BAM}+\widehat{MAC}=\alpha+\beta=90^\circ$: il triangolo $ABC$ è <strong>rettangolo in $A$</strong>.</p>
"""),
    _x("Straordinaria", "Q5", "Quesito 5", "Probabilità con un mazzo di carte", "probabilita", "Probabilità, combinatorio e statistica",
       "Casi possibili $\\binom{40}{6}$. Nessuna rossa: tutte tra le 20 nere → $\\binom{20}{6}$. Esattamente 2 assi: scegli 2 dei 4 assi e 4 delle 36 non-assi → $\\binom{4}{2}\\binom{36}{4}$.",
       r"""
<p>Da un mazzo di $40$ carte da gioco, vengono estratte $6$ carte contemporaneamente.</p>
<ul>
  <li>Qual è la probabilità che nessuna delle carte estratte sia rossa?</li>
  <li>Qual è la probabilità che, tra le carte estratte, vi siano esattamente $2$ assi?</li>
</ul>
""",
       r"""
<p>I casi possibili sono $\binom{40}{6}=3\,838\,380$.</p>
<p><strong>Nessuna carta rossa:</strong> le carte nere sono $20$, quindi i casi favorevoli sono $\binom{20}{6}=38\,760$:</p>
<p>$$p_1=\frac{\binom{20}{6}}{\binom{40}{6}}=\frac{38\,760}{3\,838\,380}=\frac{34}{3367}\approx 0{,}0101\approx 1{,}0\%.$$</p>
<p><strong>Esattamente 2 assi:</strong> si scelgono $2$ assi tra i $4$ e $4$ carte non-assi tra le $36$ rimanenti:</p>
<p>$$p_2=\frac{\binom{4}{2}\binom{36}{4}}{\binom{40}{6}}=\frac{6\cdot 58\,905}{3\,838\,380}=\frac{353\,430}{3\,838\,380}\approx 0{,}0921\approx 9{,}2\%.$$</p>
"""),
]
