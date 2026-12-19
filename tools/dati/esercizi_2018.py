# -*- coding: utf-8 -*-
"""Esercizi 2018 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica).

Inclusi: geometria (volumi), funzioni/limiti, derivate, probabilità.
Esclusi: integrali, aree, volumi con integrali, equazioni differenziali, geometria analitica nello spazio.
"""

def _x(num, etich, arg, key, cat, sess, sugg, testo, sol):
    return {
        "id": "2018-%s-%s" % (sess[:3].lower(), num.lower()),
        "anno": 2018, "sessione": sess, "tipo": "Quesito", "numero": num,
        "etichetta": etich, "argomento": arg, "argomentoKey": key, "categoria": cat,
        "fonte": "Esame di Stato 2018 · Sessione %s · %s" % (sess, etich),
        "fonteBreve": "2018 %s · %s" % (sess, num),
        "suggerimento": sugg, "testoHtml": testo, "soluzioneHtml": sol,
    }

ESERCIZI = [
    # ----------------------------- ORDINARIA ----------------------------- #
    _x("Q1", "Quesito 1", "Volumi: cilindro in un cono", "geometria", "Geometria euclidea", "Ordinaria",
       "Cono di altezza $H$ e raggio $R$, cilindro inscritto di raggio $r$ e altezza $h$: per similitudine $h=H\\left(1-\\frac{r}{R}\\right)$. Studia il rapporto $\\frac{V_{cil}}{V_{cono}}=\\frac{3r^{2}(R-r)}{R^{3}}$ al variare di $r$.",
       r"""
<p>Dimostrare che il volume di un cilindro inscritto in un cono è minore della metà del volume del cono.</p>
""",
       r"""
<p>Siano $H$ e $R$ altezza e raggio di base del cono, $h$ e $r$ quelli del cilindro inscritto ($0<r<R$).</p>
<p>Per la similitudine dei triangoli nella sezione assiale:</p>
<p>$$\frac{h}{H}=\frac{R-r}{R}\;\Longrightarrow\;h=H\left(1-\frac{r}{R}\right).$$</p>
<p>I volumi sono</p>
<p>$$V_{cono}=\frac{1}{3}\pi R^{2}H,\qquad V_{cil}=\pi r^{2}h=\pi r^{2}H\left(1-\frac{r}{R}\right),$$</p>
<p>quindi il rapporto è</p>
<p>$$f(r)=\frac{V_{cil}}{V_{cono}}=\frac{3r^{2}\left(R-r\right)}{R^{3}}.$$</p>
<p>Studiamone il massimo:</p>
<p>$$f'(r)=\frac{3\left(2Rr-3r^{2}\right)}{R^{3}}=\frac{3r(2R-3r)}{R^{3}}=0\;\Longrightarrow\;r=\frac{2}{3}R.$$</p>
<p>$f'$ è positiva per $r<\frac{2}{3}R$ e negativa dopo: è il massimo. In corrispondenza:</p>
<p>$$f\!\left(\frac{2}{3}R\right)=\frac{3\cdot\frac{4}{9}R^{2}\left(R-\frac{2}{3}R\right)}{R^{3}}=\frac{3\cdot 4}{9}\cdot\frac{1}{3}=\frac{4}{9}.$$</p>
<p>Pertanto $V_{cil}\le\frac{4}{9}V_{cono}<\frac{1}{2}V_{cono}$: il volume del cilindro inscritto è sempre minore della metà del volume del cono.</p>
"""),
    _x("Q2", "Quesito 2", "Probabilità: dadi a tetraedro", "probabilita", "Probabilità, combinatorio e statistica", "Ordinaria",
       "Le probabilità delle facce 1,2,3,4 stanno tra loro come $8:4:2:1$: detta $q$ quella di 4, $p_1=8q$, $p_2=4q$, $p_3=2q$, $p_4=q$ e $15q=1$. Poi $P(\\text{uguali})=\\sum p_i^{2}$.",
       r"""
<p>Si dispone di due dadi uguali non bilanciati a forma di tetraedro regolare con le facce numerate da $1$ a $4$. Lanciando ciascuno dei due dadi, la probabilità che esca $1$ è il doppio della probabilità che esca $2$, che a sua volta è il doppio della probabilità che esca $3$, che a sua volta è il doppio della probabilità che esca $4$. Se si lanciano i due dadi contemporaneamente, qual è la probabilità che escano due numeri uguali tra loro?</p>
""",
       r"""
<p>Sia $q$ la probabilità della faccia $4$. Allora</p>
<p>$$p_3=2q,\quad p_2=2p_3=4q,\quad p_1=2p_2=8q.$$</p>
<p>Dalla somma uguale a $1$:</p>
<p>$$8q+4q+2q+q=15q=1\;\Longrightarrow\;q=\frac{1}{15}.$$</p>
<p>Quindi $p_1=\frac{8}{15}$, $p_2=\frac{4}{15}$, $p_3=\frac{2}{15}$, $p_4=\frac{1}{15}$.</p>
<p>I due lanci sono indipendenti: la probabilità che Escano due numeri uguali è</p>
<p>$$P=\sum_{i=1}^{4}p_i^{2}=\frac{64+16+4+1}{225}=\frac{85}{225}=\frac{17}{45}\approx 0{,}378\approx 37{,}8\%.$$</p>
"""),
    _x("Q3", "Quesito 3", "Retta tangente a una cubica", "derivate", "Derivate e studio di funzione", "Ordinaria",
       "Imponi $f'(x)=-4$: $3x^{2}-8x=-4$ dà le ascisse di tangenza $x=\\frac23$ e $x=2$. Per ciascuna calcola $y=f(x)$ e ricava $k=y+4x$.",
       r"""
<p>Determinare i valori di $k$ tali che la retta di equazione $y=-4x+k$ sia tangente alla curva di equazione $y=x^{3}-4x^{2}+5$.</p>
""",
       r"""
<p>Poniamo $f(x)=x^{3}-4x^{2}+5$; la tangente deve avere lo stesso coefficiente angolare della retta, cioè $-4$:</p>
<p>$$f'(x)=3x^{2}-8x=-4\;\Longrightarrow\;3x^{2}-8x+4=0\;\Longrightarrow\;x=\frac{4\pm\sqrt{16-12}}{3}=\frac{4\pm 2}{3}.$$</p>
<p>Quindi $x_1=\frac{2}{3}$ e $x_2=2$.</p>
<p>I punti della curva:</p>
<p>$$f\!\left(\frac{2}{3}\right)=\frac{8}{27}-\frac{16}{9}+5=\frac{8-48+135}{27}=\frac{95}{27},\qquad f(2)=8-16+5=-3.$$</p>
<p>Imponendo il passaggio della retta per ciascun punto:</p>
<p>$$\frac{95}{27}=-4\cdot\frac{2}{3}+k\;\Longrightarrow\;k=\frac{95}{27}+\frac{8}{3}=\frac{95+72}{27}=\frac{167}{27};$$</p>
<p>$$-3=-4\cdot 2+k\;\Longrightarrow\;k=5.$$</p>
<p>I valori cercati sono $k=5$ e $k=\dfrac{167}{27}$.</p>
"""),
    _x("Q4", "Quesito 4", "Limiti di una funzione", "funzioni", "Funzioni e limiti", "Ordinaria",
       "Per $x\\to+\\infty$ il numeratore tende a $+\\infty$ (l'esponenziale $e^{\\sin x}$ è limitato) e il denominatore resta tra $4$ e $6$. Per $x\\to-\\infty$ il denominatore esplode come $e^{-x}$, il numeratore è circa $3x$: il rapporto tende a $0$.",
       r"""
<p>Considerata la funzione</p>
<p>$$f(x)=\frac{3x-e^{\sin x}}{5+e^{-x}-\cos x},$$</p>
<p>determinare, se esistono, i valori di $\lim_{x\to+\infty}f(x)$ e $\lim_{x\to-\infty}f(x)$, giustificando adeguatamente le risposte fornite.</p>
""",
       r"""
<p>Osserviamo che $-1\le\sin x\le 1$, quindi $\frac{1}{e}\le e^{\sin x}\le e$ è limitato, e $-1\le-\cos x\le 1$.</p>
<p><strong>$x\to+\infty$:</strong> il numeratore $3x-e^{\sin x}\to+\infty$ (perché $3x\to+\infty$ e $e^{\sin x}$ è limitato); il denominatore $5+e^{-x}-\cos x\in[4;6]$ (in quanto $e^{-x}\to 0$). Per il confronto:</p>
<p>$$f(x)\ge\frac{3x-e}{6}\to+\infty\;\Longrightarrow\;\lim_{x\to+\infty}f(x)=+\infty.$$</p>
<p><strong>$x\to-\infty$:</strong> riscriviamo</p>
<p>$$f(x)=\frac{3x-e^{\sin x}}{e^{-x}+5-\cos x}.$$</p>
<p>Il numeratore tende a $-\infty$ ed è $O(x)$; il denominatore tende a $+\infty$ come $e^{-x}$ (poiché $5-\cos x\in[4;6]$). Moltiplicando numeratore e denominatore per $e^{x}$:</p>
<p>$$f(x)=\frac{(3x-e^{\sin x})e^{x}}{1+(5-\cos x)e^{x}}\to\frac{0}{1+0}=0,$$</p>
<p>perché $x e^{x}\to 0$ e $e^{x}\to 0$ per $x\to-\infty$. Quindi</p>
<p>$$\lim_{x\to-\infty}f(x)=0.$$</p>
"""),
    _x("Q5", "Quesito 5", "Massima area con una staccionata", "derivate", "Derivate e studio di funzione", "Ordinaria",
       "Sia $x$ il raggio del semicerchio (metà del lato del rettangolo) e $y$ l'altro lato: $2x+2y+\\pi x=2\\Rightarrow y=1-\\frac{2+\\pi}{2}x$. L'area è $2xy+\\frac12\\pi x^{2}$, una parabola: massimo nel vertice.",
       r"""
<p>Con una staccionata lunga $2$ metri si vuole recintare una superficie avente la forma di un rettangolo sormontato da una semicirconferenza. Determinare le dimensioni dei lati del rettangolo che consentono di recintare la superficie di area massima.</p>
""",
       r"""
<p>Chiamiamo $x$ il raggio del semicerchio (metà del lato orizzontale del rettangolo) e $y$ l'altezza del rettangolo.</p>
<p>Il perimetro della figura è</p>
<p>$$2p=2x+2y+\pi x=2\;\Longrightarrow\;y=1-\frac{2+\pi}{2}x.$$</p>
<p>Poiché $x>0$ e $y>0$, si ha $0<x<\dfrac{2}{2+\pi}$.</p>
<p>L'area della figura è</p>
<p>$$A(x)=2x\,y+\frac{1}{2}\pi x^{2}=2x\left(1-\frac{2+\pi}{2}x\right)+\frac{\pi}{2}x^{2}=2x-\left(2+\frac{\pi}{2}\right)x^{2}.$$</p>
<p>È una parabola con la concavità verso il basso: il massimo è nel vertice, di ascissa</p>
<p>$$x_V=-\frac{2}{2\left(-\left(2+\frac{\pi}{2}\right)\right)}=\frac{1}{2+\frac{\pi}{2}}=\frac{2}{4+\pi}.$$</p>
<p>Corrispondentemente:</p>
<p>$$AB=2x_V=\frac{4}{4+\pi}\approx 0{,}56\text{ m},\qquad y=1-\frac{2+\pi}{2}\cdot\frac{2}{4+\pi}=\frac{2}{4+\pi}\approx 0{,}28\text{ m}.$$</p>
<p>Il rettangolo di area massima ha quindi base $\frac{4}{4+\pi}$ m e altezza $\frac{2}{4+\pi}$ m (con raggio del semicerchio $\frac{2}{4+\pi}$ m).</p>
"""),
    _x("Q8", "Quesito 8", "Probabilità: partite fino a 10 punti", "probabilita", "Probabilità, combinatorio e statistica", "Ordinaria",
       "Ogni partita è vinta con probabilità $\\frac12$. Per vincere in al più 12 partite i risultati possibili sono $10-0$, $10-1$, $10-2$: usa la binomiale (vincendo l'ultima partita) e somma per i due giocatori.",
       r"""
<p>In un gioco a due giocatori, ogni partita vinta frutta $1$ punto e vince chi per primo raggiunge $10$ punti. Due giocatori che in ciascuna partita hanno la stessa probabilità di vincere si sfidano. Qual è la probabilità che uno dei due giocatori vinca in un numero di partite minore o uguale a $12$?</p>
""",
       r"""
<p>Ogni partita è vinta da ciascun giocatore con probabilità $\frac{1}{2}$. Calcoliamo la probabilità che vinca un giocatore prefissato (A) entro $12$ partite; i risultati possibili sono $10-0$, $10-1$, $10-2$.</p>
<p>$$P(10-0)=\left(\frac{1}{2}\right)^{10}=\frac{1}{2^{10}},$$</p>
<p>$$P(10-1)=\binom{10}{9}\left(\frac{1}{2}\right)^{10}\cdot\frac{1}{2}=\frac{10}{2^{11}},$$</p>
<p>$$P(10-2)=\binom{11}{9}\left(\frac{1}{2}\right)^{11}\cdot\frac{1}{2}=\frac{55}{2^{12}}.$$</p>
<p>Somma per A:</p>
<p>$$P_A=\frac{4+20+55}{4096}=\frac{79}{4096}.$$</p>
<p>I due giocatori sono simmetrici, quindi la probabilità che <em>uno</em> dei due vinca entro $12$ partite è</p>
<p>$$2P_A=\frac{79}{2048}\approx 0{,}0386\approx 3{,}9\%.$$</p>
"""),
    # ----------------------------- SUPPLETIVA ----------------------------- #
    _x("Q1", "Quesito 1", "Perimetro massimo di un rettangolo", "derivate", "Derivate e studio di funzione", "Suppletiva",
       "Rettangolo con base da $x$ a $\\pi-x$ e altezza $4\\sin x$: $2p=2(\\pi-2x)+8\\sin x$. Derivata: $-4+8\\cos x=0\\Rightarrow x=\\frac{\\pi}{3}$.",
       r"""
<p>Considerati nel piano cartesiano i punti $A(0;0)$ e $B(\pi;0)$, sia $R$ la regione piana delimitata dal segmento $AB$ e dall'arco di curva avente equazione $y=4\sin x$, con $0\le x\le\pi$. Calcolare il massimo perimetro che può avere un rettangolo inscritto in $R$ avente un lato contenuto nel segmento $AB$.</p>
""",
       r"""
<p>Un rettangolo inscritto ha vertici $C(x;0)$, $F(\pi-x;0)$ sulla base e $D(x;4\sin x)$, $E(\pi-x;4\sin x)$ sull'arco, con $0\le x\le\frac{\pi}{2}$.</p>
<p>Il perimetro è</p>
<p>$$2p(x)=2(\pi-2x)+2\cdot 4\sin x=2\pi-4x+8\sin x.$$</p>
<p>Derivando:</p>
<p>$$2p'(x)=-4+8\cos x=0\;\Longrightarrow\;\cos x=\frac{1}{2}\;\Longrightarrow\;x=\frac{\pi}{3}.$$</p>
<p>$2p'$ è positivo per $x<\frac{\pi}{3}$ e negativo per $x>\frac{\pi}{3}$: è un massimo. Il perimetro massimo vale</p>
<p>$$2p\!\left(\frac{\pi}{3}\right)=2\pi-4\cdot\frac{\pi}{3}+8\cdot\frac{\sqrt{3}}{2}=\frac{2\pi}{3}+4\sqrt{3}\approx 9{,}02.$$</p>
"""),
    _x("Q5", "Quesito 5", "Probabilità e logaritmi", "probabilita", "Probabilità, combinatorio e statistica", "Suppletiva",
       "La probabilità che non esca mai 3 in $n$ lanci è $\\left(\\frac56\\right)^{n}$. Imponi $\\left(\\frac56\\right)^{n}<10^{-4}$ e risolvi con i logaritmi: $n>\\frac{-4\\ln 10}{\\ln(5/6)}\\approx 50{,}5$.",
       r"""
<p>Si lancia $n$ volte un dado regolare a sei facce. Qual è il più piccolo valore di $n$ tale che la probabilità che non esca mai il numero $3$ sia minore dello $0{,}01\%$?</p>
""",
       r"""
<p>In un lancio la probabilità che non esca $3$ è $\frac{5}{6}$; in $n$ lanci indipendenti:</p>
<p>$$p_n=\left(\frac{5}{6}\right)^{n}.$$</p>
<p>Si richiede $p_n<0{,}01\%=\frac{0{,}01}{100}=10^{-4}$:</p>
<p>$$\left(\frac{5}{6}\right)^{n}<10^{-4}\;\Longrightarrow\;n\ln\frac{5}{6}<\ln 10^{-4}=-4\ln 10.$$</p>
<p>Poiché $\ln\frac{5}{6}<0$, dividendo cambia il verso:</p>
<p>$$n>\frac{-4\ln 10}{\ln\frac{5}{6}}\approx\frac{-9{,}2103}{-0{,}1823}\approx 50{,}5.$$</p>
<p>Il più piccolo intero che soddisfa la disuguaglianza è</p>
<p>$$n=51.$$</p>
"""),
    _x("Q6", "Quesito 6", "Tangente con valore assoluto", "derivate", "Derivate e studio di funzione", "Suppletiva",
       "Il punto di tangenza è $T(1;-2)$. Da $f(1)=-2$ ricavi $|a+b|=1$; derivando $f(x)=x|ax^{2}+b|-3$ (con $D|g|=g'\\cdot g/|g|$) e imponendo $f'(1)=7$ ricavi $a=3$, $b=-2$.",
       r"""
<p>Data la funzione $f(x)=x\left|ax^{2}+b\right|-3$, determinare il valore dei coefficienti $a$ e $b$ per i quali il grafico della funzione è tangente nel punto di ascissa $x=1$ alla retta di equazione $y=7x-9$.</p>
""",
       r"""
<p>Il punto di tangenza sta sulla retta: $y=7\cdot 1-9=-2$, quindi $T(1;-2)$. Imponendo $f(1)=-2$:</p>
<p>$$1\cdot\left|a+b\right|-3=-2\;\Longrightarrow\;\left|a+b\right|=1.$$</p>
<p>Per la derivata, con $g(x)=ax^{2}+b$, si usa $D|g|=g'\cdot\dfrac{g}{|g|}$:</p>
<p>$$f'(x)=\left|g(x)\right|+x\cdot\frac{g(x)}{\left|g(x)\right|}\cdot g'(x)=\left|ax^{2}+b\right|+x\cdot\frac{ax^{2}+b}{\left|ax^{2}+b\right|}\cdot 2ax.$$</p>
<p>In $x=1$, tenendo conto che $\left|a+b\right|=1$:</p>
<p>$$f'(1)=1+2a\cdot\frac{a+b}{\left|a+b\right|}=1+2a\cdot\operatorname{sgn}(a+b).$$</p>
<p>Imponendo $f'(1)=7$: $2a\cdot\operatorname{sgn}(a+b)=6\;\Rightarrow\;a\cdot\operatorname{sgn}(a+b)=3$.</p>
<ul>
  <li>se $a+b=1$: $a=3$, $b=1-3=-2$;</li>
  <li>se $a+b=-1$: $-a=3\Rightarrow a=-3$, $b=-1-(-3)=2$ (stessa funzione: $|-3x^{2}+2|=|3x^{2}-2|$).</li>
</ul>
<p>I valori cercati sono quindi $a=3$, $b=-2$ (equivalentemente $a=-3$, $b=2$).</p>
"""),
    # ---------------------------- STRAORDINARIA ---------------------------- #
    _x("Q1", "Quesito 1", "Probabilità: dadi sbilanciati", "probabilita", "Probabilità, combinatorio e statistica", "Straordinaria",
       "Somma delle probabilità: $4k+2\\cdot\\frac{k}{2}=5k=1\\Rightarrow k=\\frac15$. Poi $P(\\text{uguali})=4k^{2}+2\\left(\\frac{k}{2}\\right)^{2}$.",
       r"""
<p>Si dispone di due dadi uguali non bilanciati. Lanciando ciascuno dei due dadi, le probabilità di uscita dei numeri $1$, $2$, $3$ e $4$ sono pari a $k$, mentre le probabilità di uscita dei numeri $5$ e $6$ sono pari a $\frac{k}{2}$. Determinare il valore di $k$ e stabilire qual è la probabilità che, lanciando i due dadi contemporaneamente, escano due numeri uguali tra loro.</p>
""",
       r"""
<p>La somma delle probabilità deve essere $1$:</p>
<p>$$4k+2\cdot\frac{k}{2}=4k+k=5k=1\;\Longrightarrow\;k=\frac{1}{5}=0{,}2.$$</p>
<p>Le probabilità sono $k=\frac15$ per i numeri $1,\dots,4$ e $\frac{k}{2}=\frac{1}{10}$ per $5,6$.</p>
<p>La probabilità che i due dadi mostrino lo stesso numero è</p>
<p>$$P=\sum_{i=1}^{6}p_i^{2}=4\left(\frac{1}{5}\right)^{2}+2\left(\frac{1}{10}\right)^{2}=\frac{4}{25}+\frac{2}{100}=\frac{16}{100}+\frac{2}{100}=\frac{18}{100}=\frac{9}{50}=0{,}18.$$</p>
"""),
    _x("Q3", "Quesito 3", "Angolo tra due tangenti", "derivate", "Derivate e studio di funzione", "Straordinaria",
       "Verifica che i due tratti si raccordano in $x=4$ (entrambi valgono $4$). Calcola i coefficienti angolari: $f_1'(4)=0$ (tangente orizzontale), $f_2'(4)=-1$: l'angolo è $45^\\circ$.",
       r"""
<p>Considerando la funzione $f:\\mathbb{R}\\to\\mathbb{R}$ definita come</p>
<p>$$f(x)=\begin{cases}-\dfrac{x^{2}}{4}+2x & \text{per } x<4\\[4pt] e^{4-x}+3 & \text{per } x\ge 4\end{cases}$$</p>
<p>determinare l'angolo formato dalle tangenti nel punto angoloso del grafico della funzione.</p>
""",
       r"""
<p>I due tratti si incontrano in $x=4$:</p>
<p>$$f_1(4)=-\frac{16}{4}+8=4,\qquad f_2(4)=e^{0}+3=4.$$</p>
<p>Deriviamo i due tratti:</p>
<p>$$f_1'(x)=-\frac{x}{2}+2\;\Rightarrow\;f_1'(4)=0,$$</p>
<p>$$f_2'(x)=-e^{4-x}\;\Rightarrow\;f_2'(4)=-1.$$</p>
<p>La tangente da sinistra è orizzontale (pendenza $0$), quella da destra ha pendenza $-1$ (parallela alla bisettrice del secondo e quarto quadrante).</p>
<p>L'angolo acuto tra esse è quindi $\arctan(1)=45^{\circ}$ (in radianti $\frac{\pi}{4}$). Il punto $(4;4)$ è un punto angoloso.</p>
"""),
    _x("Q4", "Quesito 4", "Derivata di $x\\sin x$ dalla definizione", "derivate", "Derivate e studio di funzione", "Straordinaria",
       "Scrivi il rapporto incrementale, usa $\\sin(x+h)=\\sin x\\cos h+\\cos x\\sin h$, raccogli e usa i limiti notevoli $\\frac{\\cos h-1}{h}\\to 0$, $\\frac{\\sin h}{h}\\to 1$.",
       r"""
<p>Calcolare la derivata della funzione $f(x)=x\sin x$, adoperando la definizione di derivata.</p>
""",
       r"""
<p>Per definizione:</p>
<p>$$f'(x)=\lim_{h\to 0}\frac{(x+h)\sin(x+h)-x\sin x}{h}.$$</p>
<p>Con $\sin(x+h)=\sin x\cos h+\cos x\sin h$:</p>
<p>$$=\lim_{h\to 0}\frac{x\sin x\cos h+h\sin x\cos h+(x+h)\cos x\sin h-x\sin x}{h}$$</p>
<p>$$=\lim_{h\to 0}\left[x\sin x\,\frac{\cos h-1}{h}+\sin x\cos h+(x+h)\cos x\,\frac{\sin h}{h}\right].$$</p>
<p>Poiché $\frac{\cos h-1}{h}\to 0$, $\cos h\to 1$, $\frac{\sin h}{h}\to 1$ e $h\cos x\frac{\sin h}{h}\to 0$:</p>
<p>$$f'(x)=0+\sin x\cdot 1+x\cos x\cdot 1=\sin x+x\cos x.$$</p>
"""),
    _x("Q6", "Quesito 6", "Tangente nel punto di flesso", "derivate", "Derivate e studio di funzione", "Straordinaria",
       "Per $f(x)=xe^{-x}$: $f'(x)=(1-x)e^{-x}$, $f''(x)=(x-2)e^{-x}$: il flesso è in $x=2$. Poi $y=f(2)+f'(2)(x-2)$.",
       r"""
<p>Determinare l'equazione della retta tangente al grafico della funzione $f(x)=x\,e^{-x}$ nel suo punto di flesso.</p>
""",
       r"""
<p>Calcoliamo le derivate successive:</p>
<p>$$f'(x)=e^{-x}+x e^{-x}(-1)=(1-x)e^{-x},$$</p>
<p>$$f''(x)=-e^{-x}-(1-x)e^{-x}=(x-2)e^{-x}.$$</p>
<p>$f''$ si annulla in $x=2$, è negativa per $x<2$ e positiva per $x>2$: in $x=2$ c'è il flesso.</p>
<p>In tale punto:</p>
<p>$$f(2)=2e^{-2}=\frac{2}{e^{2}},\qquad f'(2)=(1-2)e^{-2}=-\frac{1}{e^{2}}.$$</p>
<p>La tangente è</p>
<p>$$y-\frac{2}{e^{2}}=-\frac{1}{e^{2}}(x-2)\;\Longrightarrow\;y=-\frac{x}{e^{2}}+\frac{4}{e^{2}}.$$</p>
"""),
    _x("Q9", "Quesito 9", "Tangenti e area di un triangolo", "derivate", "Derivate e studio di funzione", "Straordinaria",
       "Per $f(x)=\\frac{ax+1}{x}$ si ha $f'(x)=-\\frac{1}{x^{2}}$: pendenza $-1$ in $x=\\pm 1$ (parallele a $y=-x$). La tangente in $x=1$ è $y=-x+a+2$, che interseca gli assi in $(a+2;0)$ e $(0;a+2)$: area $\\frac12(a+2)^{2}>3$.",
       r"""
<p>Considerando la funzione</p>
<p>$$f(x)=\frac{ax+1}{x}$$</p>
<p>definita in $\mathbb{R}\setminus\{0\}$ e a valori in $\mathbb{R}$, mostrare che le tangenti al suo grafico nei punti di ascissa $-1$ e $1$ sono parallele alla bisettrice del secondo e del quarto quadrante, indipendentemente dal valore del parametro $a$. Individuare inoltre il valore minimo del parametro $a$ per cui la tangente al grafico nel punto di ascissa $1$ forma con gli assi cartesiani un triangolo di area maggiore di $3$.</p>
""",
       r"""
<p>La derivata è</p>
<p>$$f'(x)=\frac{a\cdot x-(ax+1)}{x^{2}}=-\frac{1}{x^{2}},$$</p>
<p>che non dipende da $a$. In $x=\pm 1$: $f'(\pm 1)=-1$: le tangenti hanno coefficiente angolare $-1$, quindi sono parallele alla bisettrice $y=-x$ del secondo e quarto quadrante.</p>
<p><strong>Tangente in $x=1$:</strong> $f(1)=a+1$,</p>
<p>$$y=-1(x-1)+(a+1)=-x+a+2.$$</p>
<p>Intersezioni con gli assi:</p>
<p>$$x=0\Rightarrow y=a+2,\qquad y=0\Rightarrow x=a+2.$$</p>
<p>Il triangolo con gli assi ha area</p>
<p>$$A=\frac{1}{2}(a+2)^{2}.$$</p>
<p>Richiedendo $A>3$:</p>
<p>$$\frac{1}{2}(a+2)^{2}>3\;\Longrightarrow\;(a+2)^{2}>6\;\Longrightarrow\;a<-2-\sqrt{6}\ \text{oppure}\ a>\sqrt{6}-2.$$</p>
<p>Tra i numeri reali non esiste un minimo (l'insieme è illimitato inferiormente); se $a>0$, l'estremo inferiore (non raggiunto) è</p>
<p>$$a=\sqrt{6}-2\approx 0{,}45.$$</p>
"""),
    _x("Q10", "Quesito 10", "Derivata di $e^{ax}$ dalla definizione", "derivate", "Derivate e studio di funzione", "Straordinaria",
       "Raccogli $e^{ax}$ nel rapporto incrementale e usa $\\lim_{h\\to0}\\frac{e^{ah}-1}{h}=a$ (limite notevole $\\frac{e^{t}-1}{t}\\to1$ con $t=ah$).",
       r"""
<p>Dimostrare che la derivata della funzione $f(x)=e^{ax}$ è la funzione $f'(x)=a\\,e^{ax}$.</p>
""",
       r"""
<p>Per definizione:</p>
<p>$$f'(x)=\lim_{h\to 0}\frac{e^{a(x+h)}-e^{ax}}{h}=\lim_{h\to 0}\frac{e^{ax}\left(e^{ah}-1\right)}{h}=e^{ax}\lim_{h\to 0}\frac{e^{ah}-1}{h}.$$</p>
<p>Ponendo $t=ah$ (per $h\to0$ si ha $t\to0$):</p>
<p>$$\lim_{h\to 0}\frac{e^{ah}-1}{h}=a\lim_{t\to 0}\frac{e^{t}-1}{t}=a\cdot 1=a,$$</p>
<p>grazie al limite notevole $\frac{e^t-1}{t}\to1$. Quindi</p>
<p>$$f'(x)=a\,e^{ax}.$$</p>
"""),
]
