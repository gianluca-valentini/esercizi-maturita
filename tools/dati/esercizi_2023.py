# -*- coding: utf-8 -*-
"""Esercizi 2023 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica)."""

def _x(sess, num, etich, arg, key, cat, sugg, testo, sol):
    return {
        "id": "2023-%s-%s" % (sess[:3].lower(), num.lower()),
        "anno": 2023, "sessione": sess, "tipo": "Quesito", "numero": num,
        "etichetta": etich, "argomento": arg, "argomentoKey": key, "categoria": cat,
        "fonte": "Esame di Stato 2023 · Sessione %s · %s" % (sess, etich),
        "fonteBreve": "2023 %s · %s" % (sess, num),
        "suggerimento": sugg, "testoHtml": testo, "soluzioneHtml": sol,
    }

ESERCIZI = [
    # ----------------------------- ORDINARIA ----------------------------- #
    _x("Ordinaria", "Q1", "Quesito 1", "Quadrato sull'ipotenusa", "geometria", "Geometria euclidea",
       "Ruota di $90^\\circ$ attorno a $O$: il quadrato manda $B$ in $C$, e la retta $AB$ va nella retta per $C$ perpendicolare ad $AB$, cioè $AC$ (poiché $A$ è retto). La rotazione conserva le distanze: $d(O,AB)=d(O,AC)$.",
       r"""
<p>Sia $ABC$ un triangolo rettangolo in $A$. Sia $O$ il centro del quadrato $BCDE$ costruito sull'ipotenusa, dalla parte opposta al vertice $A$. Dimostrare che $O$ è equidistante dalle rette $AB$ e $AC$.</p>
""",
       r"""
<p>Nel quadrato $BCDE$ le diagonali $BD$ e $CE$ sono congruenti, perpendicolari e si tagliano a metà in $O$: in particolare</p>
<p>$$OB=OC,\qquad \widehat{BOC}=90^\circ.$$</p>
<p>Consideriamo la rotazione di centro $O$ e angolo $90^\circ$ che porta $B$ in $C$ (la rotazione di $+90^\circ$ oppure $-90^\circ$ secondo l'orientamento del quadrato).</p>
<p>Poiché $A$ è retto e il quadrato è costruito dalla parte opposta ad $A$ rispetto a $BC$, questa rotazione manda la retta $AB$ (che passa per $B$) nella retta passante per $C$ e perpendicolare ad $AB$: ma la retta per $C$ perpendicolare ad $AB$ è proprio $AC$ (infatti $AC\perp AB$ e $C\in AC$). Dunque la rotazione manda la retta $AB$ nella retta $AC$.</p>
<p>Una rotazione è un'isometria e ha come punto fisso $O$: quindi la distanza di $O$ dal fascio di rette si conserva, cioè</p>
<p>$$d(O,\,AB)=d(O,\,AC).$$</p>
<p>Pertanto $O$ è equidistante dalle rette $AB$ e $AC$.</p>
<p><em>Verifica con le coordinate:</em> posti $A(0;0)$, $B(b;0)$, $C(0;c)$ con $b,c>0$, il quadrato dalla parte opposta ad $A$ ha centro $O\\left(\\frac{b+c}{2};\\frac{b+c}{2}\\right)$: la sua distanza dall'asse $x$ ($AB$) e dall'asse $y$ ($AC$) vale in entrambi i casi $\\frac{b+c}{2}$.</p>
"""),
_x("Ordinaria", "Q2", "Quesito 2", "Dado truccato (facce pari doppie)", "probabilita", "Probabilità, combinatorio e statistica",
       "Se una faccia dispari ha probabilità $p$, una pari ha probabilità $2p$: $3p+3\\cdot2p=1\\Rightarrow p=\\frac19$. Poi somma le probabilità delle facce che servono.",
       r"""
<p>Un dado truccato, con le facce numerate da $1$ a $6$, gode della proprietà di avere ciascuna faccia pari che si presenta con probabilità doppia rispetto a ciascuna faccia dispari. Calcolare le probabilità di ottenere, lanciando una volta il dado, rispettivamente:</p>
<ul>
  <li>un numero primo;</li>
  <li>un numero almeno pari a $3$;</li>
  <li>un numero al più pari a $3$.</li>
</ul>
""",
       r"""
<p>Sia $p$ la probabilità di ciascuna faccia dispari ($1,3,5$); ciascuna faccia pari ($2,4,6$) ha probabilità $2p$. Dalla somma delle probabilità:</p>
<p>$$3p+3\cdot 2p=9p=1\;\Longrightarrow\;p=\frac{1}{9},\qquad 2p=\frac{2}{9}.$$</p>
<p>Quindi $P(1)=P(3)=P(5)=\frac19$ e $P(2)=P(4)=P(6)=\frac29$.</p>
<p><strong>Numero primo</strong> (2, 3, 5):</p>
<p>$$P=\frac{2}{9}+\frac{1}{9}+\frac{1}{9}=\frac{4}{9}.$$</p>
<p><strong>Numero almeno pari a 3</strong> (3, 4, 5, 6):</p>
<p>$$P=\frac{1}{9}+\frac{2}{9}+\frac{1}{9}+\frac{2}{9}=\frac{6}{9}=\frac{2}{3}.$$</p>
<p><strong>Numero al più pari a 3</strong> (1, 2, 3):</p>
<p>$$P=\frac{1}{9}+\frac{2}{9}+\frac{1}{9}=\frac{4}{9}.$$</p>
"""),
    _x("Ordinaria", "Q4", "Quesito 4", "Parallelepipedo: area minima e diagonale", "derivate", "Derivate e studio di funzione",
       "Base quadrata di lato $l$, volume $V$: $h=\\frac{V}{l^{2}}$, superficie $S(l)=2l^{2}+\\frac{4V}{l}$ con minimo per $l=\\sqrt[3]{V}$ (il cubo). La diagonale è $d(l)=\\sqrt{2l^{2}+\\frac{V^{2}}{l^{4}}}$: studia $d'(l)$ e trovi lo stesso minimo $l=\\sqrt[3]{V}$.",
       r"""
<p>Tra tutti i parallelepipedi a base quadrata di volume $V$, stabilire se quello di area totale minima ha anche diagonale di lunghezza minima.</p>
""",
       r"""
<p>Sia $l>0$ il lato della base quadrata e $h$ l'altezza; dal volume $V=l^{2}h$ si ha $h=\frac{V}{l^{2}}$.</p>
<p><strong>Area totale:</strong></p>
<p>$$S(l)=2l^{2}+4lh=2l^{2}+\frac{4V}{l}.$$</p>
<p>$$S'(l)=4l-\frac{4V}{l^{2}}=\frac{4\left(l^{3}-V\right)}{l^{2}}.$$</p>
<p>$S'<0$ per $l<\sqrt[3]{V}$, $S'>0$ per $l>\sqrt[3]{V}$: il minimo si ha per</p>
<p>$$l=\sqrt[3]{V}\;\Longrightarrow\;h=\frac{V}{l^{2}}=l,$$</p>
<p>cioè il <strong>cubo</strong>.</p>
<p><strong>Diagonale:</strong> $d(l)=\sqrt{2l^{2}+h^{2}}=\sqrt{2l^{2}+\frac{V^{2}}{l^{4}}}$.</p>
<p>Derivando (la radice è crescente, basta studiare il radicando $g(l)=2l^{2}+\frac{V^{2}}{l^{4}}$):</p>
<p>$$d'(l)=\frac{1}{2\sqrt{g(l)}}\left(4l-\frac{4V^{2}}{l^{5}}\right).$$</p>
<p>$d'(l)=0\;\Longleftrightarrow\;l^{6}=V^{2}\;\Longleftrightarrow\;l=\sqrt[3]{V}$: lo stesso valore. Anche la diagonale è minima (e vale $d_{\min}=\sqrt{3}\,\sqrt[3]{V}$) per il cubo.</p>
<p>Risposta: <strong>sì</strong>, il parallelepipedo di area totale minima (il cubo) ha anche la diagonale minima.</p>
"""),
    _x("Ordinaria", "Q5", "Quesito 5", "Tangente a una semicirconferenza", "derivate", "Derivate e studio di funzione",
       "Il punto di ascissa $3$ è $P(3;4)$. Metodo 1 (derivata): $y'=-\\frac{x}{\\sqrt{25-x^{2}}}$, in $x=3$ vale $-\\frac34$. Metodo 2 (geometria): il raggio $OP$ ha pendenza $\\frac43$, la tangente è perpendicolare: pendenza $-\\frac34$.",
       r"""
<p>Determinare l'equazione della retta tangente alla curva di equazione $y=\sqrt{25-x^{2}}$ nel suo punto di ascissa $3$, utilizzando due metodi diversi.</p>
""",
       r"""
<p>La curva $y=\sqrt{25-x^{2}}$ è la semicirconferenza superiore di centro $O(0;0)$ e raggio $5$. Per $x=3$:</p>
<p>$$y=\sqrt{25-9}=4\;\Longrightarrow\;P(3;4).$$</p>
<p><strong>Metodo 1 (derivata).</strong></p>
<p>$$y'=\frac{-2x}{2\sqrt{25-x^{2}}}=-\frac{x}{\sqrt{25-x^{2}}},\qquad y'(3)=-\frac{3}{4}.$$</p>
<p>La tangente è</p>
<p>$$y-4=-\frac{3}{4}(x-3)\;\Longrightarrow\;y=-\frac{3}{4}x+\frac{25}{4}.$$</p>
<p><strong>Metodo 2 (geometria).</strong> Il raggio $OP$ ha coefficiente angolare $m_{OP}=\frac{4-0}{3-0}=\frac{4}{3}$. La tangente alla circonferenza è perpendicolare al raggio nel punto di tangenza, quindi il suo coefficiente angolare è</p>
<p>$$m=-\frac{1}{m_{OP}}=-\frac{3}{4}.$$</p>
<p>Imponendo il passaggio per $P(3;4)$:</p>
<p>$$y-4=-\frac{3}{4}(x-3)\;\Longrightarrow\;y=-\frac{3}{4}x+\frac{25}{4}.$$</p>
<p>I due metodi danno la stessa retta: $\;y=-\dfrac{3}{4}x+\dfrac{25}{4}$ (equivalente a $3x+4y-25=0$).</p>
"""),
    _x("Ordinaria", "Q6", "Quesito 6", "Limite con parametri", "funzioni", "Funzioni e limiti",
       "Sviluppa $\\sin x=x-\\frac{x^{3}}{6}+o(x^{3})$: il numeratore è $(1-b)x-\\left(a+\\frac16\\right)x^{3}+o(x^{3})$. Per avere limite finito $b=1$; allora il limite è $-\\left(a+\\frac16\\right)=1$.",
       r"""
<p>Determinare i valori dei parametri reali $a$ e $b$ affinché:</p>
<p>$$\lim_{x\to 0}\frac{\sin x-(ax^{3}+bx)}{x^{3}}=1.$$</p>
""",
       r"""
<p>Usando lo sviluppo di Taylor $\sin x=x-\frac{x^{3}}{6}+o(x^{3})$, il numeratore diventa</p>
<p>$$\sin x-ax^{3}-bx=(1-b)x-\left(\frac{1}{6}+a\right)x^{3}+o(x^{3}).$$</p>
<p>Dividendo per $x^{3}$:</p>
<p>$$\frac{\sin x-(ax^{3}+bx)}{x^{3}}=\frac{1-b}{x^{2}}-\left(\frac{1}{6}+a\right)+o(1).$$</p>
<p>Perché il limite sia finito occorre $1-b=0$, cioè $b=1$. Allora il limite vale</p>
<p>$$-\left(\frac{1}{6}+a\right)=1\;\Longrightarrow\;a=-\frac{7}{6}.$$</p>
<p>I valori cercati sono $a=-\dfrac{7}{6}$ e $b=1$.</p>
"""),
    _x("Ordinaria", "Q7", "Quesito 7", "Funzione a tratti con $\\arctan$", "derivate", "Derivate e studio di funzione",
       "Continuità in $0$: $-1+\\arctan 0=b\\Rightarrow b=-1$. Derivabilità: $f'_{-}(0)=\\frac{1}{1+0}=1$ e $f'_{+}(0)=a\\Rightarrow a=1$. Con $a=1$ si ha $f'(x)>0$ ovunque: funzione crescente, quindi nessun intervallo con $f(a)=f(b)$ per Rolle.",
       r"""
<p>Si consideri la funzione</p>
<p>$$f(x)=\begin{cases}-1+\arctan x & \text{se } x<0\\ ax+b & \text{se } x\ge 0\end{cases}$$</p>
<p>Determinare per quali valori dei parametri reali $a$, $b$ la funzione è derivabile. Stabilire se esiste un intervallo di $\mathbb{R}$ in cui la funzione $f$ soddisfa le ipotesi del teorema di Rolle. Motivare la risposta.</p>
""",
       r"""
<p><strong>Continuità in $x=0$.</strong> Deve essere</p>
<p>$$\lim_{x\to 0^{-}}\left(-1+\arctan x\right)=-1=f(0)=b\;\Longrightarrow\;b=-1.$$</p>
<p><strong>Derivabilità in $x=0$.</strong> Calcoliamo le derivate dei due tratti:</p>
<p>$$f'(x)=\begin{cases}\dfrac{1}{1+x^{2}} & x<0\\ a & x>0.\end{cases}$$</p>
<p>I limiti in $0$:</p>
<p>$$\lim_{x\to 0^{-}}f'(x)=\frac{1}{1+0}=1,\qquad \lim_{x\to 0^{+}}f'(x)=a.$$</p>
<p>Per la derivabilità in $0$ occorre $a=1$. Quindi $a=1$, $b=-1$ e $f$ è derivabile su tutto $\mathbb{R}$.</p>
<p><strong>Teorema di Rolle.</strong> Con $a=1$, $b=-1$ la derivata è</p>
<p>$$f'(x)=\begin{cases}\dfrac{1}{1+x^{2}}>0 & x<0\\ 1>0 & x>0,\end{cases}$$</p>
<p>quindi $f$ è strettamente crescente su $\mathbb{R}$. Di conseguenza, per ogni intervallo $[u;v]$ con $u<v$ si ha $f(u)<f(v)$, cioè $f(u)\ne f(v)$: l'ipotesi $f(a)=f(b)$ del teorema di Rolle non è mai soddisfatta.</p>
<p>Non esiste quindi alcun intervallo di $\mathbb{R}$ in cui valgano le ipotesi del teorema di Rolle.</p>
"""),
    _x("Ordinaria", "Q8", "Quesito 8", "Polinomio con tre zeri reali", "derivate", "Derivate e studio di funzione",
       "Derivata $f_a'(x)=5(x^{4}-a)$: zeri in $x=\\pm\\sqrt[4]{a}$. Il minimo è in $x=\\sqrt[4]{a}$ e il massimo in $x=-\\sqrt[4]{a}$. Per avere tre zeri distinti serve $f(-\\sqrt[4]{a})>0$ (sempre vero) e $f(\\sqrt[4]{a})<0$, cioè $a<4a^{5/4}\\iff a>\\frac{1}{256}$.",
       r"""
<p>Data la funzione $f_a(x)=x^{5}-5ax+a$, definita nell'insieme dei numeri reali, stabilire per quali valori del parametro $a>0$ la funzione possiede tre zeri reali distinti.</p>
""",
       r"""
<p>La funzione è polinomiale, quindi continua e derivabile su $\mathbb{R}$.</p>
<p>$$f_a'(x)=5x^{4}-5a=0\;\Longrightarrow\;x^{4}=a\;\Longrightarrow\;x=\pm\sqrt[4]{a}.$$</p>
<p>$f'>0$ per $x<-\sqrt[4]{a}$ e $x>\sqrt[4]{a}$; $f'<0$ in mezzo.</p>
<p>Dunque $x=-\sqrt[4]{a}$ è un <strong>massimo</strong> e $x=\sqrt[4]{a}$ un <strong>minimo</strong>:</p>
<p>$$f_a\!\left(-\sqrt[4]{a}\right)=-\left(\sqrt[4]{a}\right)^{5}+5a\sqrt[4]{a}+a=4a^{5/4}+a>0,$$</p>
<p>$$f_a\!\left(\sqrt[4]{a}\right)=\left(\sqrt[4]{a}\right)^{5}-5a\sqrt[4]{a}+a=a-4a^{5/4}=a\left(1-4\sqrt[4]{a}\right).$$</p>
<p>Poiché $\lim_{x\to\pm\infty}f_a(x)=\pm\infty$ e il massimo è sempre positivo, per avere <strong>tre</strong> zeri distinti occorre e basta che il minimo sia negativo:</p>
<p>$$a-4a^{5/4}<0\;\Longrightarrow\;a\left(1-4\sqrt[4]{a}\right)<0\;\Longrightarrow\;\sqrt[4]{a}>\frac{1}{4}\;\Longrightarrow\;a>\frac{1}{256}.$$</p>
<p>Per $a=\frac{1}{256}$ la funzione ha uno zero doppio (in $x=\frac14$) e uno semplice; per $0<a<\frac{1}{256}$ ha un solo zero reale.</p>
<p>Quindi tre zeri reali distinti per $a>\dfrac{1}{256}$.</p>
"""),
    # ----------------------------- SUPPLETIVA ----------------------------- #
    _x("Suppletiva", "Q1", "Quesito 1", "Baricentri e segmento parallelo", "geometria", "Geometria euclidea",
       "Per la proprietà del baricentro $AG:GM=2:1$ in $ABP$ e $AG':G'M'=2:1$ in $APC$ (con $M$ e $M'$ punti medi di $BP$, $CP$). I triangoli $AGG'$ e $AMM'$ sono simili: quindi $GG'\\parallel MM'$ e $M, M'$ stanno su $BC$.",
       r"""
<p>Dato un triangolo $ABC$, sia $P$ un punto del lato $BC$ e siano $G'$ e $G''$ i baricentri dei triangoli $ABP$ e $ACP$. Dimostrare che il segmento $G'G''$ è parallelo a $BC$.</p>
""",
       r"""
<p>Indichiamo con $M$ il punto in cui la mediana $AM$ del triangolo $ABP$ incontra $BP$ (cioè $M$ è il punto medio di $BP$), e con $M'$ il punto medio di $PC$ (piedi delle mediane $AM'$ del triangolo $APC$).</p>
<p>Per la proprietà del baricentro, in $ABP$:</p>
<p>$$AG:GM=2:1,$$</p>
<p>e in $APC$:</p>
<p>$$AG':G'M'=2:1.$$</p>
<p>Ne segue $AG:GM=AG':G'M'$ e, per la proprietà del comporre, $AG:AM=AG':AM'$.</p>
<p>I triangoli $AGG'$ e $AMM'$ hanno l'angolo in $A$ in comune e i lati che lo comprendono in proporzione: sono simili (secondo criterio). Quindi</p>
<p>$$\widehat{AGG'}=\widehat{AMM'}\;\Longrightarrow\;GG'\parallel MM'.$$</p>
<p>Poiché $M$ e $M'$ sono punti di $BC$, la retta $MM'$ è proprio $BC$. Dunque $G'G''\parallel BC$.</p>
"""),
    _x("Suppletiva", "Q2", "Quesito 2", "Probabilità: dado e 8 lanci", "probabilita", "Probabilità, combinatorio e statistica",
       "Prove di Bernoulli con $p=\\frac16$ e $q=\\frac56$. «Tre volte su 8» è $\\binom{8}{3}p^{3}q^{5}$. «La terza volta all'ottavo lancio» = due 5 nei primi 7 lanci e 5 all'ottavo: $\\binom{7}{2}p^{2}q^{5}\\cdot p$.",
       r"""
<p>Un dado regolare a $6$ facce viene lanciato $8$ volte. Qual è la probabilità di ottenere tre volte la faccia «5»? Qual è la probabilità di ottenere la faccia «5» per la terza volta all'ottavo lancio?</p>
""",
       r"""
<p>In ogni lancio $p=\frac16$ (esce 5) e $q=\frac56$. Il numero di uscite della faccia 5 in 8 lanci segue una distribuzione binomiale.</p>
<p><strong>Tre volte su 8:</strong></p>
<p>$$P=\binom{8}{3}\left(\frac{1}{6}\right)^{3}\left(\frac{5}{6}\right)^{5}=\frac{56\cdot 5^{5}}{6^{8}}=\frac{175\,000}{1\,679\,616}\approx 0{,}104\approx 10{,}4\%.$$</p>
<p><strong>La terza volta all'ottavo lancio:</strong> due 5 nei primi 7 lanci e un 5 all'ottavo:</p>
<p>$$P=\binom{7}{2}\left(\frac{1}{6}\right)^{2}\left(\frac{5}{6}\right)^{5}\cdot\frac{1}{6}=\frac{21\cdot 5^{5}}{6^{8}}=\frac{65\,625}{1\,679\,616}\approx 0{,}039\approx 3{,}9\%.$$</p>
"""),
    _x("Suppletiva", "Q4", "Quesito 4", "Sfera inscritta in un cono", "geometria", "Geometria euclidea",
       "Sezione assiale: sfera di raggio $r$, cono con vertice $V$ a distanza $x=VO$. Per similitudine $HB=\\frac{(x+r)r}{\\sqrt{x^{2}-r^{2}}}$ e $V(x)=\\frac13\\pi\\frac{(x+r)^{2}}{x-r}r^{2}$. Derivando si trova il minimo per $x=3r$.",
       r"""
<p>Una sfera, di raggio $r$ fissato, è inscritta nel cono $S$ di volume minimo. Qual è la distanza del vertice del cono dalla superficie della sfera?</p>
""",
       r"""
<p>Consideriamo la sezione del cono con un piano passante per l'asse: si ottiene un triangolo isoscele con la circonferenza (sezione della sfera) inscritta. Sia $O$ il centro della sfera, $H$ il centro della base del cono, $V$ il vertice, $K$ il punto di tangenza della sfera con il lato del cono.</p>
<p>Poniamo $VO=x$ (con $x>r$); allora $VH=x+r$ e $OK=OH=r$. Nel triangolo rettangolo $VOK$:</p>
<p>$$VK=\sqrt{VO^{2}-OK^{2}}=\sqrt{x^{2}-r^{2}}.$$</p>
<p>I triangoli rettangoli $VOK$ e $VHB$ sono simili (hanno l'angolo in $V$ in comune), quindi</p>
<p>$$HB=\frac{VH\cdot OK}{VK}=\frac{(x+r)\,r}{\sqrt{x^{2}-r^{2}}}.$$</p>
<p>Il volume del cono è</p>
<p>$$V(x)=\frac{1}{3}\pi\,HB^{2}\cdot VH=\frac{1}{3}\pi\,\frac{r^{2}(x+r)^{2}}{x^{2}-r^{2}}(x+r)=\frac{1}{3}\pi r^{2}\,\frac{(x+r)^{2}}{x-r}.$$</p>
<p>Derivando:</p>
<p>$$V'(x)=\frac{1}{3}\pi r^{2}\,\frac{(x+r)(x-3r)}{(x-r)^{2}}.$$</p>
<p>Per $x>r$, $V'(x)=0$ per $x=3r$; $V'<0$ per $r<x<3r$ e $V'>0$ per $x>3r$: è il minimo. La distanza del vertice dalla superficie della sfera è</p>
<p>$$d=VO-r=3r-r=2r.$$</p>
"""),
    _x("Suppletiva", "Q5", "Quesito 5", "Tangente a una cubica", "derivate", "Derivate e studio di funzione",
       "Tangenza: stesso valore e stessa derivata. $y'=3x^{2}+k=1$ e $x-2=x^{3}+kx$. Dalla seconda con $k=1-3x^{2}$: $x-2=x^{3}+x-3x^{3}\\Rightarrow 2x^{3}=2\\Rightarrow x=1$, quindi $k=1-3=-2$.",
       r"""
<p>Determinare il valore del parametro reale $k$ in modo che la retta di equazione cartesiana $y=x-2$ risulti tangente alla curva $y=x^{3}+kx$.</p>
""",
       r"""
<p>Per la tangenza nel punto di ascissa $x_0$ devono valere contemporaneamente:</p>
<p>$$\begin{cases}3x_0^{2}+k=1\\ x_0-2=x_0^{3}+kx_0\end{cases}$$</p>
<p>Dalla prima: $k=1-3x_0^{2}$. Sostituendo nella seconda:</p>
<p>$$x_0-2=x_0^{3}+\left(1-3x_0^{2}\right)x_0=x_0^{3}+x_0-3x_0^{3}\;\Longrightarrow\;x_0-2=x_0-2x_0^{3}$$</p>
<p>$$\Longrightarrow\;2x_0^{3}=2\;\Longrightarrow\;x_0=1.$$</p>
<p>Pertanto</p>
<p>$$k=1-3\cdot 1^{2}=-2.$$</p>
<p>Il punto di tangenza è $(1;-1)$. Quindi $k=-2$.</p>
"""),
    _x("Suppletiva", "Q8", "Quesito 8", "Massimi/minimi e derivata nulla", "derivate", "Derivate e studio di funzione",
       "Fermat: se $f$ è derivabile e ha un estremo locale in $x_0$ interno, allora $f'(x_0)=0$ (A⇒B vera). Il viceversa è falso: $f(x)=x^{3}$ ha $f'(0)=0$ ma in $0$ c'è un flesso, non un estremo.",
       r"""
<p>Sia $f$ una funzione reale di variabile reale continua e derivabile in un intervallo $(a;b)$. Si considerino le seguenti affermazioni:</p>
<p>A: «$f$ ha un punto di massimo o di minimo locale in $x_0\in(a;b)$»<br>
B: «esiste $x_0\in(a;b)$ tale che $f'(x_0)=0$».</p>
<p>Stabilire quali fra le seguenti affermazioni sono vere per ogni $f$ continua e derivabile in un intervallo $(a;b)$:</p>
<p>1. $A\Rightarrow B$ &nbsp;&nbsp; 2. $B\Rightarrow A$ &nbsp;&nbsp; 3. $A\Leftrightarrow B$</p>
<p>Motivare opportunamente la risposta facendo riferimento a teoremi o controesempi.</p>
""",
       r"""
<p><strong>1. $A\Rightarrow B$: VERA.</strong> È l'enunciato del teorema di Fermat: se $f$ è derivabile in un punto interno $x_0$ di massimo o minimo locale, allora $f'(x_0)=0$.</p>
<p><strong>2. $B\Rightarrow A$: FALSA.</strong> Il teorema di Fermat dà una condizione <em>necessaria</em> ma non sufficiente. Controesempio: $f(x)=x^{3}$ è continua e derivabile su $\mathbb{R}$ e $f'(x)=3x^{2}$ si annulla in $x_0=0$, ma $0$ non è né massimo né minimo locale (è un flesso a tangente orizzontale).</p>
<p><strong>3. $A\Leftrightarrow B$: FALSA</strong>, perché cade l'implicazione $B\Rightarrow A$ (stesso controesempio).</p>
<p>Quindi l'unica affermazione vera per ogni $f$ è la 1 ($A\Rightarrow B$).</p>
"""),
    # ---------------------------- STRAORDINARIA ---------------------------- #
    _x("Straordinaria", "Q1", "Quesito 1", "Triangolo e triangolo di contatto", "geometria", "Geometria euclidea",
       "Gli angoli di $ABC$ sono $\\alpha=\\frac{x}{2}$, $\\beta=x$, $\\gamma=\\frac{x}{3}$ (con $x$ angolo maggiore?): risolvi $x+\\frac{x}{2}+\\frac{x}{3}=180^\\circ$ → $54^\\circ,108^\\circ,18^\\circ$. Nel quadrilatero formato da due raggi e dai punti di tangenza, gli angoli al centro sono supplementari a quelli di $ABC$; l'angolo del triangolo di contatto è metà dell'angolo al centro.",
       r"""
<p>Nel triangolo $ABC$, l'ampiezza di uno dei tre angoli è la metà di un secondo angolo del triangolo ed è pari al triplo del terzo angolo. Detti $A'$, $B'$, $C'$ i punti di tangenza tra i lati di $ABC$ e il suo cerchio inscritto, determinare le ampiezze degli angoli del triangolo $A'B'C'$.</p>
""",
       r"""
<p>Indichiamo gli angoli di $ABC$ con $\alpha,\beta,\gamma$ in modo che $\alpha=\frac{\beta}{2}$ e $\alpha=3\gamma$. Allora $\beta=2\alpha$ e $\gamma=\frac{\alpha}{3}$. Dalla somma:</p>
<p>$$\alpha+2\alpha+\frac{\alpha}{3}=180^\circ\;\Longrightarrow\;\frac{10}{3}\alpha=180^\circ\;\Longrightarrow\;\alpha=54^\circ.$$</p>
<p>Quindi $\beta=108^\circ$ e $\gamma=18^\circ$.</p>
<p>Nel quadrilatero $OB'AC'$ (dove $O$ è l'incentro e $B',C'$ i punti di tangenza sui lati $AC,AB$), gli angoli in $B'$ e $C'$ sono retti (raggio perpendicolare alla tangente). Quindi</p>
<p>$$\widehat{B'OC'}=180^\circ-\alpha=180^\circ-54^\circ=126^\circ.$$</p>
<p>L'angolo $\widehat{B'A'C'}$ del triangolo di contatto è un angolo alla circonferenza che insiste sull'arco $B'C'$: è metà dell'angolo al centro $\widehat{B'OC'}$:</p>
<p>$$\widehat{B'A'C'}=\frac{126^\circ}{2}=63^\circ.$$</p>
<p>Analogamente, per gli altri vertici:</p>
<p>$$\widehat{A'B'C'}=\frac{180^\circ-108^\circ}{2}=36^\circ,\qquad \widehat{A'C'B'}=\frac{180^\circ-18^\circ}{2}=81^\circ.$$</p>
<p>Gli angoli del triangolo $A'B'C'$ misurano dunque $63^\circ$, $36^\circ$, $81^\circ$.</p>
"""),
    _x("Straordinaria", "Q2", "Quesito 2", "Probabilità: gruppi di studenti", "combinatorio", "Probabilità, combinatorio e statistica",
       "Casi possibili: $\\binom{18}{5}\\binom{13}{6}\\binom{7}{7}$. Fissa una coppia (es. Alice e Barbara) e contala insieme in uno dei tre gruppi escludendo Chiara: per ogni gruppo scegli i compagni e poi l'altro gruppo. Moltiplica per le 3 coppie possibili.",
       r"""
<p>Una classe è formata da $18$ studenti; durante la lezione di musica vengono creati (in modo completamente casuale) tre gruppi formati rispettivamente da $5$, $6$ e $7$ studenti. Se Alice, Barbara e Chiara sono tre studentesse della classe, determinare la probabilità che solo due di loro facciano parte di uno stesso gruppo.</p>
""",
       r"""
<p>I casi possibili (equiprobabili) sono i modi di scegliere il gruppo da 5, poi quello da 6 (i rimanenti 7 formano l'ultimo):</p>
<p>$$N=\binom{18}{5}\binom{13}{6}\binom{7}{7}=\binom{18}{5}\binom{13}{6}.$$</p>
<p>Contiamo i casi favorevoli per una coppia fissata, per esempio Alice e Barbara insieme e Chiara in un altro gruppo. La coppia può trovarsi in uno qualunque dei tre gruppi:</p>
<ul>
  <li><strong>coppia nel gruppo da 5:</strong> si scelgono gli altri 3 componenti tra i 15 studenti esclusi Chiara: $\binom{15}{3}$; poi il gruppo da 6 tra i 13 rimasti: $\binom{13}{6}$. Casi: $\binom{15}{3}\binom{13}{6}$;</li>
  <li><strong>coppia nel gruppo da 6:</strong> si scelgono gli altri 4 tra i 15 (no Chiara): $\binom{15}{4}$; poi il gruppo da 5 tra i 12 rimasti: $\binom{12}{5}$. Casi: $\binom{15}{4}\binom{12}{5}$;</li>
  <li><strong>coppia nel gruppo da 7:</strong> si scelgono gli altri 5 tra i 15 (no Chiara): $\binom{15}{5}$; poi il gruppo da 6 tra gli 11 rimasti: $\binom{11}{6}$. Casi: $\binom{15}{5}\binom{11}{6}$.</li>
</ul>
<p>Le coppie possibili sono 3 (A-B, A-C, B-C), quindi i casi favorevoli totali sono</p>
<p>$$F=3\left[\binom{15}{3}\binom{13}{6}+\binom{15}{4}\binom{12}{5}+\binom{15}{5}\binom{11}{6}\right].$$</p>
<p>La probabilità cercata è</p>
<p>$$p=\frac{F}{N}=\frac{3\left(455\cdot 1716+1365\cdot 792+3003\cdot 462\right)}{8568\cdot 1716}=\frac{541}{816}\approx 0{,}663\approx 66{,}3\%.$$</p>
"""),
_x("Straordinaria", "Q4", "Quesito 4", "Parallelepipedo di diagonale fissata", "derivate", "Derivate e studio di funzione",
       "Base quadrata di lato $x$ e altezza $h$: $d^{2}=2x^{2}+h^{2}\\Rightarrow h=\\sqrt{d^{2}-2x^{2}}$, $V(x)=x^{2}\\sqrt{d^{2}-2x^{2}}$. Studia $V'(x)$: si annulla per $3x^{2}=d^{2}$; lì $h=\\sqrt{d^{2}-2d^{2}/3}=d/\\sqrt3=x$: è il cubo.",
       r"""
<p>Tra tutti i parallelepipedi rettangoli a base quadrata di diagonale fissata $d$, dimostrare che il cubo è quello di volume massimo.</p>
""",
       r"""
<p>Sia $x>0$ il lato della base quadrata e $h$ l'altezza. La diagonale della base è $x\sqrt{2}$; per Pitagora nello spazio:</p>
<p>$$d^{2}=2x^{2}+h^{2}\;\Longrightarrow\;h=\sqrt{d^{2}-2x^{2}},\qquad 0<x<\frac{d}{\sqrt{2}}.$$</p>
<p>Il volume è</p>
<p>$$V(x)=x^{2}\sqrt{d^{2}-2x^{2}}.$$</p>
<p>Deriviamo:</p>
<p>$$V'(x)=2x\sqrt{d^{2}-2x^{2}}+x^{2}\cdot\frac{-4x}{2\sqrt{d^{2}-2x^{2}}}=\frac{2x\left(d^{2}-3x^{2}\right)}{\sqrt{d^{2}-2x^{2}}}.$$</p>
<p>$V'(x)>0$ per $x<\frac{d}{\sqrt{3}}$ e $V'(x)<0$ per $x>\frac{d}{\sqrt{3}}$: il massimo si ha per</p>
<p>$$x=\frac{d}{\sqrt{3}},$$</p>
<p>e in corrispondenza</p>
<p>$$h=\sqrt{d^{2}-2\cdot\frac{d^{2}}{3}}=\frac{d}{\sqrt{3}}=x.$$</p>
<p>Base quadrata e altezza uguali: il parallelepipedo di volume massimo è il <strong>cubo</strong> di spigolo $\dfrac{d}{\sqrt{3}}$ (volume massimo $\dfrac{d^{3}}{3\sqrt{3}}$).</p>
"""),
    _x("Straordinaria", "Q7", "Quesito 7", "Dominio e discontinuità", "funzioni", "Funzioni e limiti",
       "Dominio: $x^{3}-x=x(x-1)(x+1)\\ne0\\Rightarrow x\\ne0,\\pm1$. In $x=0$ il limite è $-1$ (eliminabile). In $x=1$ il limite è $\\pm\\infty$ (seconda specie). In $x=-1$ i limiti sono $-\\frac12$ e $+\\frac12$ (prima specie, salto 1).",
       r"""
<p>Determinare il dominio della funzione $f(x)=\dfrac{x|x+1|}{x^{3}-x}$ e stabilire la tipologia delle sue discontinuità.</p>
""",
       r"""
<p>Il denominatore si annulla per $x^{3}-x=x(x-1)(x+1)=0$, cioè $x=0$, $x=1$, $x=-1$. Poiché il numeratore è definito su tutto $\mathbb{R}$, il dominio è</p>
<p>$$D=\mathbb{R}\setminus\{-1;0;1\}.$$</p>
<p>Per $x\ne0$ si può semplificare:</p>
<p>$$f(x)=\frac{|x+1|}{x^{2}-1}.$$</p>
<p><strong>$x=0$ (eliminabile, terza specie):</strong></p>
<p>$$\lim_{x\to 0}f(x)=\frac{|1|}{-1}=-1.$$</p>
<p>Il limite è finito e uguale da entrambe le parti, ma la funzione non è definita in $0$.</p>
<p><strong>$x=1$ (seconda specie):</strong> per $x>1$ e $x<1$ il numeratore tende a $2$, il denominatore a $0$ con segni opposti:</p>
<p>$$\lim_{x\to 1^{-}}f(x)=-\infty,\qquad \lim_{x\to 1^{+}}f(x)=+\infty.$$</p>
<p>La retta $x=1$ è asintoto verticale.</p>
<p><strong>$x=-1$ (prima specie, a salto):</strong></p>
<p>per $x\to -1^{+}$: $x+1>0$, $|x+1|=x+1$, quindi $f(x)=\frac{x+1}{(x-1)(x+1)}=\frac{1}{x-1}\to -\frac12$;</p>
<p>per $x\to -1^{-}$: $x+1<0$, $|x+1|=-(x+1)$, quindi $f(x)=-\frac{1}{x-1}\to +\frac12$.</p>
<p>I due limiti sono finiti e diversi: in $x=-1$ c'è una discontinuità di prima specie con salto pari a $1$.</p>
"""),
    _x("Straordinaria", "Q8", "Quesito 8", "Derivabilità e continuità", "funzioni", "Funzioni e limiti",
       "«Derivabile ⇒ continua» è un teorema. «Continua ⇒ derivabile» è falso: $f(x)=|x|$ è continua ma non derivabile in $0$. Quindi anche l'equivalenza è falsa.",
       r"""
<p>Si considerino le seguenti affermazioni sulla funzione $y=f(x)$:</p>
<p>A: «$f(x)$ è derivabile per $x=x_0$»<br>
B: «$f(x)$ è continua per $x=x_0$».</p>
<p>Indicare quali, tra le seguenti affermazioni, non costituisce un teorema. Spiegare la scelta effettuata anche attraverso opportuni controesempi:</p>
<p>$A\Rightarrow B$ (Se $A$ allora $B$) · $B\Rightarrow A$ (Se $B$ allora $A$) · $A\Leftrightarrow B$ ($B$ se e solo se $A$).</p>
""",
       r"""
<p><strong>$A\Rightarrow B$ è vera e costituisce un teorema:</strong> «se $f$ è derivabile in $x_0$, allora è continua in $x_0$». La derivabilità in un punto implica la continuità in quel punto (la dimostrazione usa il limite del rapporto incrementale).</p>
<p><strong>$B\Rightarrow A$ è falsa, quindi non è un teorema.</strong> Controesempio: $f(x)=|x|$ è continua in $x_0=0$, ma non derivabile in $0$ (derivata destra $1$, sinistra $-1$).</p>
<p><strong>$A\Leftrightarrow B$ è falsa</strong> (non è un teorema), perché cade l'implicazione $B\Rightarrow A$: la continuità è condizione necessaria ma non sufficiente per la derivabilità.</p>
<p>Conclusione: solo $A\Rightarrow B$ è un teorema; $B\Rightarrow A$ e $A\Leftrightarrow B$ non lo sono (controesempio $f(x)=|x|$ in $0$).</p>
"""),
]
