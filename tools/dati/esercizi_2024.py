# -*- coding: utf-8 -*-
"""Esercizi 2024 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica)."""

def _x(sess, num, etich, arg, key, cat, sugg, testo, sol):
    return {
        "id": "2024-%s-%s" % (sess[:3].lower(), num.lower()),
        "anno": 2024, "sessione": sess, "tipo": "Quesito", "numero": num,
        "etichetta": etich, "argomento": arg, "argomentoKey": key, "categoria": cat,
        "fonte": "Esame di Stato 2024 · Sessione %s · %s" % (sess, etich),
        "fonteBreve": "2024 %s · %s" % (sess, num),
        "suggerimento": sugg, "testoHtml": testo, "soluzioneHtml": sol,
    }

ESERCIZI = [
    # ----------------------------- ORDINARIA ----------------------------- #
    _x("Ordinaria", "Q1", "Quesito 1", "Triangolo rettangolo e altezza", "geometria", "Geometria euclidea",
       "In un triangolo rettangolo l'altezza relativa all'ipotenusa è anche mediana se il triangolo è isoscele, e la mediana vale metà ipotenusa. Viceversa usa il 2° teorema di Euclide: $BH^{2}=AH\\cdot HC$ con $BH=\\frac{AH+HC}{2}$.",
       r"""
<p>È dato un triangolo $ABC$, rettangolo in $B$. Dimostrare che tale triangolo è isoscele se e solo se l'altezza $BH$ relativa all'ipotenusa è congruente a metà ipotenusa.</p>
""",
       r"""
<p><strong>Se $ABC$ è isoscele</strong> (con $AB=BC$), l'altezza $BH$ relativa alla base $AC$ è anche mediana. In un triangolo rettangolo la mediana relativa all'ipotenusa è congruente a metà ipotenusa, quindi</p>
<p>$$BH=\frac{1}{2}AC.$$</p>
<p><strong>Viceversa</strong>, supponiamo che $BH=\frac{1}{2}AC$. Posti $AH=x$ e $HC=y$, si ha $AC=x+y$ e</p>
<p>$$BH=\frac{x+y}{2}.$$</p>
<p>Per il secondo teorema di Euclide: $BH^{2}=AH\cdot HC=xy$. Sostituendo:</p>
<p>$$\left(\frac{x+y}{2}\right)^{2}=xy\;\Longrightarrow\;(x+y)^{2}=4xy\;\Longrightarrow\;x^{2}+2xy+y^{2}-4xy=0$$</p>
<p>$$\Longrightarrow\;(x-y)^{2}=0\;\Longrightarrow\;x=y.$$</p>
<p>Dunque $AH=HC$: l'altezza $BH$ è anche mediana, quindi il triangolo è isoscele (in particolare $AB=BC$).</p>
"""),
    _x("Ordinaria", "Q2", "Quesito 2", "Moneta truccata: massimo di probabilità", "probabilita", "Probabilità, combinatorio e statistica",
       "Prove ripetute: $P(X=2)=\\binom{5}{2}p^{2}(1-p)^{3}=10p^{2}(1-p)^{3}$. Studia $f(p)=10p^{2}(1-p)^{3}$: $f'(p)=10p(1-p)^{2}(2-5p)=0$ dà il massimo per $p=\\frac{2}{5}$.",
       r"""
<p>Si lancia $5$ volte una moneta truccata che dà testa con probabilità $p$.</p>
<ul>
  <li>Qual è la probabilità di ottenere testa esattamente $2$ volte?</li>
  <li>Per quale valore di $p$ la probabilità di ottenere testa esattamente $2$ volte è massima?</li>
</ul>
""",
       r"""
<p>Il numero di teste in $5$ lanci segue una distribuzione binomiale:</p>
<p>$$P(X=2)=\binom{5}{2}p^{2}(1-p)^{3}=10p^{2}(1-p)^{3},\qquad 0\le p\le 1.$$</p>
<p>Studiamo $f(p)=10p^{2}(1-p)^{3}$:</p>
<p>$$f'(p)=10\left[2p(1-p)^{3}-3p^{2}(1-p)^{2}\right]=10p(1-p)^{2}\left[2(1-p)-3p\right]=10p(1-p)^{2}(2-5p).$$</p>
<p>$f'=0$ per $p=0$, $p=1$ (dove $f=0$, minimi) e $p=\frac{2}{5}=0{,}4$. In $p=\frac{2}{5}$ la derivata cambia segno da $+$ a $-$: è il massimo.</p>
<p>La probabilità massima si ha quindi per</p>
<p>$$p=\frac{2}{5}=0{,}4\approx 40\%$$</p>
<p>e vale $f\!\left(\frac{2}{5}\right)=10\cdot\frac{4}{25}\cdot\left(\frac{3}{5}\right)^{3}=\frac{1080}{3125}=0{,}3456$.</p>
"""),
    _x("Ordinaria", "Q4", "Quesito 4", "Equazione con coseno", "funzioni", "Funzioni e limiti",
       "Studia $f(x)=x^{3}+x-\\cos x$: $f'(x)=3x^{2}+1+\\sin x>0$, quindi $f$ è strettamente crescente. $f(0)=-1<0$ e $f(\\pi/2)>0$: per il teorema degli zeri esiste uno zero in $(0;\\pi/2)$, ed è unico.",
       r"""
<p>Dimostrare che l'equazione $x^{3}+x-\cos x=0$ ammette un'unica soluzione positiva.</p>
""",
       r"""
<p>Consideriamo $f(x)=x^{3}+x-\cos x$, definita e continua su $\mathbb{R}$. La derivata è</p>
<p>$$f'(x)=3x^{2}+1+\sin x.$$</p>
<p>Poiché $3x^{2}\ge 0$ e $1+\sin x\ge 0$ (e in $x=0$ è $f'(0)=1>0$), risulta $f'(x)>0$ per ogni $x\ge 0$: $f$ è strettamente crescente su $[0;+\infty[$.</p>
<p>Inoltre</p>
<p>$$f(0)=0+0-1=-1<0,\qquad f\!\left(\frac{\pi}{2}\right)=\frac{\pi^{3}}{8}+\frac{\pi}{2}-0>0.$$</p>
<p>Per il teorema degli zeri (continuità e cambio di segno) esiste almeno una soluzione in $\left]0;\frac{\pi}{2}\right[$. Per la stretta crescenza di $f$ la soluzione è unica (e quindi positiva).</p>
"""),
    _x("Ordinaria", "Q5", "Quesito 5", "Polinomio di quarto grado", "derivate", "Derivate e studio di funzione",
       "Scrivi $p(x)=ax^{4}+bx^{3}+cx^{2}+dx+k$ e imponi le 5 condizioni: $p(0)=p'(0)=p(1)=p'(2)=0$ e $p(2)=-2$. Si ottiene $a=1$, $b=-\\frac72$, $c=\\frac52$, $d=k=0$.",
       r"""
<p>Determinare la funzione polinomiale di quarto grado $y=p(x)$ sapendo che, in un sistema di riferimento cartesiano, il suo grafico verifica le seguenti condizioni:</p>
<ul>
  <li>è tangente all'asse $x$ nell'origine;</li>
  <li>passa per il punto $(1;0)$;</li>
  <li>ha un punto stazionario in $(2;-2)$.</li>
</ul>
""",
       r"""
<p>Sia $p(x)=ax^{4}+bx^{3}+cx^{2}+dx+k$. Le condizioni si traducono in:</p>
<ul>
  <li>tangente all'asse $x$ nell'origine: $p(0)=0$ e $p'(0)=0$;</li>
  <li>passa per $(1;0)$: $p(1)=0$;</li>
  <li>punto stazionario in $(2;-2)$: $p(2)=-2$ e $p'(2)=0$.</li>
</ul>
<p>Poiché $p'(x)=4ax^{3}+3bx^{2}+2cx+d$:</p>
<p>$$p(0)=0\;\Longrightarrow\;k=0,\qquad p'(0)=0\;\Longrightarrow\;d=0.$$</p>
<p>Le altre condizioni diventano:</p>
<p>$$\begin{cases}a+b+c=0 & (p(1)=0)\\ 16a+8b+4c=-2 & (p(2)=-2)\\ 32a+12b+4c=0 & (p'(2)=0)\end{cases}$$</p>
<p>Dalla prima $c=-a-b$; sostituendo:</p>
<p>$$16a+8b+4(-a-b)=-2\;\Longrightarrow\;12a+4b=-2\;\Longrightarrow\;6a+2b=-1,$$</p>
<p>$$32a+12b+4(-a-b)=0\;\Longrightarrow\;28a+8b=0\;\Longrightarrow\;7a+2b=0.$$</p>
<p>Sottraendo la seconda dalla prima: $-a=-1\Rightarrow a=1$; poi $2b=-7\Rightarrow b=-\frac{7}{2}$; infine $c=-a-b=-1+\frac{7}{2}=\frac{5}{2}$.</p>
<p>Il polinomio cercato è</p>
<p>$$p(x)=x^{4}-\frac{7}{2}x^{3}+\frac{5}{2}x^{2}.$$</p>
"""),
    _x("Ordinaria", "Q7", "Quesito 7", "Orbita ellittica della Terra", "geometria", "Geometria analitica nel piano",
       "Sole in un fuoco dell'ellisse: $2a=r_{afelio}+r_{perielio}$ (somma delle distanze dai fuochi), $2c=r_{afelio}-r_{perielio}$, poi $b^{2}=a^{2}-c^{2}$. Unità comoda: $10^{11}\\,$m.",
       r"""
<p>Il prossimo 5 luglio la Terra raggiungerà l'afelio, il punto della propria orbita in cui è massima la distanza dal Sole, pari a circa $1{,}52\cdot 10^{11}\,\text{m}$. Il perielio è invece il punto che si trova alla minima distanza dal Sole, pari a circa $1{,}47\cdot 10^{11}\,\text{m}$. Determinare, in un opportuno sistema di riferimento, l'equazione che rappresenta la traiettoria della Terra intorno al Sole.</p>
""",
       r"""
<p>Per la prima legge di Keplero l'orbita è un'ellisse con il Sole in uno dei due fuochi. Scegliamo un sistema cartesiano con il centro dell'ellisse nell'origine e i fuochi sull'asse $x$, con il Sole nel fuoco $S(c;0)$.</p>
<p>L'afelio è il vertice più lontano dal Sole e il perielio quello più vicino: la loro distanza dal fuoco vale rispettivamente $a+c$ e $a-c$. Quindi</p>
<p>$$2a=r_{a}+r_{p}=1{,}52+1{,}47=2{,}99\;\Longrightarrow\;a=1{,}495\ \ (\times 10^{11}\,\text{m}),$$</p>
<p>$$2c=r_{a}-r_{p}=1{,}52-1{,}47=0{,}05\;\Longrightarrow\;c=0{,}025\ \ (\times 10^{11}\,\text{m}).$$</p>
<p>Inoltre</p>
<p>$$b^{2}=a^{2}-c^{2}=1{,}495^{2}-0{,}025^{2}=2{,}235025-0{,}000625=2{,}2344\approx 2{,}23.$$</p>
<p>L'equazione dell'orbita (con le coordinate in unità di $10^{11}\,\text{m}$) è</p>
<p>$$\frac{x^{2}}{2{,}24}+\frac{y^{2}}{2{,}23}=1$$</p>
<p>(con le misure in metri: $\dfrac{x^{2}}{2{,}24\cdot 10^{22}}+\dfrac{y^{2}}{2{,}23\cdot 10^{22}}=1$).</p>
<p>Se invece si vuole l'origine nel Sole, basta traslare: $\dfrac{(x+0{,}025)^{2}}{2{,}24}+\dfrac{y^{2}}{2{,}23}=1$.</p>
"""),
    _x("Ordinaria", "Q8", "Quesito 8", "Esagoni regolari e pavimentazione", "geometria", "Geometria euclidea",
       "L'esagono regolare si scompone in 6 triangoli equilateri di lato $R$; l'apotema è l'altezza di un triangolo equilatero: $r=\\frac{\\sqrt3}{2}R$. Con $R=60\\,$mm: $r=30\\sqrt3\\approx 51{,}96\\,$mm. Angolo interno $120^\\circ$ divide $360^\\circ$.",
       r"""
<p>Scrive Carlo Emilio Gadda in uno dei racconti de <em>L'Adalgisa – Disegni milanesi</em>: «Le stanze del servizio, il bagno, i corridoi, l'anticamera e l'uno de' due gabinetti, eran pavimentati con piastrelle rosse di piccolo formato: esagonali [...]. L'apotèma di quelle mattonelle misurava centimetri 5,196: mentreché il raggio del circolo circoscritto raggiungeva 60 millimetri».</p>
<p>Esprimere la relazione esatta tra raggio del cerchio circoscritto ed apotema (ossia il raggio del cerchio inscritto) per un esagono regolare. Verificare il risultato ottenuto alla luce delle misure indicate dallo scrittore. Spiegare perché, utilizzando piastrelle esagonali regolari tutte congruenti, è possibile pavimentare un piano. Con quali altri poligoni regolari, tra loro congruenti, è possibile pavimentare un piano? Motivare la risposta.</p>
""",
       r"""
<p>Un esagono regolare è formato da $6$ triangoli equilateri di lato uguale al raggio $R$ della circonferenza circoscritta. L'apotema $r$ (raggio della circonferenza inscritta) è l'altezza di uno di questi triangoli equilateri:</p>
<p>$$r=\frac{\sqrt{3}}{2}\,R.$$</p>
<p>Con $R=60\,\text{mm}$:</p>
<p>$$r=\frac{\sqrt{3}}{2}\cdot 60=30\sqrt{3}\,\text{mm}\approx 51{,}96\,\text{mm}=5{,}196\,\text{cm},$$</p>
<p>esattamente il valore riportato da Gadda: le misure sono coerenti.</p>
<p><strong>Pavimentazione.</strong> L'angolo interno di un esagono regolare misura</p>
<p>$$\frac{(6-2)\cdot 180^\circ}{6}=120^\circ,$$</p>
<p>e $360^\circ/120^\circ=3$: attorno a ogni vertice si sistemano esattamente $3$ esagoni, senza spazi né sovrapposizioni. Quindi il piano si può pavimentare con esagoni regolari congruenti.</p>
<p><strong>Altri poligoni regolari.</strong> Un $n$-gono regolare pavimenta il piano se e solo se il suo angolo interno $\alpha=\frac{(n-2)180^\circ}{n}$ divide $360^\circ$:</p>
<ul>
  <li>$n=3$: $\alpha=60^\circ$ (6 triangoli attorno a un vertice) ✓;</li>
  <li>$n=4$: $\alpha=90^\circ$ (4 quadrati) ✓;</li>
  <li>$n=6$: $\alpha=120^\circ$ (3 esagoni) ✓;</li>
  <li>$n=5$: $\alpha=108^\circ$ non divide $360^\circ$ ✗; per $n\ge 7$: $\alpha\ge 128{,}57^\circ$ e non può essere un divisore di $360^\circ$ ✗.</li>
</ul>
<p>Gli unici poligoni regolari congruenti che pavimentano il piano sono quindi <strong>triangoli equilateri, quadrati ed esagoni regolari</strong>.</p>
"""),
    # ----------------------------- SUPPLETIVA ----------------------------- #
    _x("Suppletiva", "Q1", "Quesito 1", "Triangolo con lati $a$ e $\\sqrt{3}a$", "trigonometria", "Goniometria e trigonometria",
       "Per la prima: con $\\widehat{ACB}=\\frac\\pi6$ il teorema dei seni dà $\\sin\\widehat{BAC}=\\frac{\\sqrt3}{2}$, quindi $\\widehat{BAC}=\\frac\\pi3$ oppure $\\frac{2\\pi}3$: solo nel primo caso il triangolo è rettangolo. Per la seconda: se l'angolo retto è in $A$, $AC=\\sqrt2\\,a$ e $\\widehat{ACB}=\\arcsin\\frac1{\\sqrt3}\\ne\\frac\\pi6$.",
       r"""
<p>È dato un triangolo $ABC$ di lati $AB=a$ e $BC=\sqrt{3}\,a$. Quale delle seguenti affermazioni è corretta?</p>
<ul>
  <li>se $\widehat{ACB}=\frac{\pi}{6}$ allora il triangolo è rettangolo;</li>
  <li>se il triangolo è rettangolo, allora $\widehat{ACB}=\frac{\pi}{6}$.</li>
</ul>
<p>Motivare le risposte.</p>
""",
       r"""
<p><strong>Prima affermazione: falsa.</strong> Supponiamo $\widehat{ACB}=\frac{\pi}{6}$. Per il teorema dei seni:</p>
<p>$$\frac{AB}{\sin\widehat{ACB}}=\frac{BC}{\sin\widehat{BAC}}\;\Longrightarrow\;\frac{a}{\frac12}=\frac{\sqrt{3}\,a}{\sin\widehat{BAC}}\;\Longrightarrow\;\sin\widehat{BAC}=\frac{\sqrt{3}}{2}.$$</p>
<p>Quindi $\widehat{BAC}=\frac{\pi}{3}$ oppure $\widehat{BAC}=\frac{2\pi}{3}$.</p>
<ul>
  <li>Se $\widehat{BAC}=\frac{\pi}{3}$, allora $\widehat{ABC}=\pi-\frac{\pi}{6}-\frac{\pi}{3}=\frac{\pi}{2}$: il triangolo è rettangolo;</li>
  <li>se $\widehat{BAC}=\frac{2\pi}{3}$, allora $\widehat{ABC}=\frac{\pi}{6}$: il triangolo non è rettangolo (ha angoli $30^\circ,30^\circ,120^\circ$).</li>
</ul>
<p>L'ipotesi non implica necessariamente che il triangolo sia rettangolo.</p>
<p><strong>Seconda affermazione: falsa.</strong> Se il triangolo è rettangolo, l'angolo retto non può essere in $C$ (perché $BC=\sqrt3\,a>AB=a$, e all'angolo maggiore corrisponde il lato maggiore). Se l'angolo retto è in $A$, allora $BC$ è l'ipotenusa:</p>
<p>$$\sin\widehat{ACB}=\frac{AB}{BC}=\frac{a}{\sqrt3\,a}=\frac{1}{\sqrt3}\;\Longrightarrow\;\widehat{ACB}\approx 35{,}26^\circ\ne 30^\circ.$$</p>
<p>(Solo se l'angolo retto fosse in $B$ si avrebbe $\tan\widehat{ACB}=\frac{AB}{BC}=\frac{1}{\sqrt3}$, cioè $\widehat{ACB}=30^\circ$.)</p>
<p><strong>Conclusione:</strong> nessuna delle due affermazioni è corretta.</p>
"""),
    _x("Suppletiva", "Q2", "Quesito 2", "Probabilità con le monete", "probabilita", "Probabilità, combinatorio e statistica",
       "Casi possibili $\\binom{15}{6}=5005$. Somma esattamente 10 €: servono 4 monete da 2 € e 2 da 1 €: $\\binom64\\binom92$. Somma > 10 €: 6 monete da 2 € (12 €) oppure 5 da 2 € e 1 da 1 € (11 €): calcola il complementare.",
       r"""
<p>In un salvadanaio ci sono $15$ monete, di cui $9$ sono da $1$ euro e le altre $6$ da $2$ euro. Se ne estraggono $6$ contemporaneamente.</p>
<ul>
  <li>Qual è la probabilità che il valore totale delle monete estratte sia esattamente $10$ euro?</li>
  <li>Qual è la probabilità che il valore totale delle monete estratte sia al massimo $10$ euro?</li>
</ul>
""",
       r"""
<p>I casi possibili sono $\binom{15}{6}=5005$.</p>
<p><strong>Totale esattamente 10 €:</strong> indicando con $x$ il numero di monete da 2 €, il totale è $2x+(6-x)=6+x$. Deve essere $6+x=10\Rightarrow x=4$: 4 monete da 2 € e 2 da 1 €.</p>
<p>$$P(X=10)=\frac{\binom{6}{4}\binom{9}{2}}{\binom{15}{6}}=\frac{15\cdot 36}{5005}=\frac{540}{5005}=\frac{108}{1001}\approx 0{,}108=10{,}8\%.$$</p>
<p><strong>Totale al massimo 10 €:</strong> conviene il complementare «totale maggiore di 10 €», che si ha con:</p>
<ul>
  <li>6 monete da 2 € (12 €): $\binom{6}{6}=1$ caso;</li>
  <li>5 monete da 2 € e 1 da 1 € (11 €): $\binom{6}{5}\binom{9}{1}=54$ casi.</li>
</ul>
<p>$$P(X>10)=\frac{1+54}{5005}=\frac{55}{5005}=\frac{11}{1001}.$$</p>
<p>$$P(X\le 10)=1-\frac{11}{1001}=\frac{990}{1001}\approx 0{,}989=98{,}9\%.$$</p>
"""),
    _x("Suppletiva", "Q4", "Quesito 4", "Logaritmo, dominio e Rolle", "derivate", "Derivate e studio di funzione",
       "Dominio: $\\frac{ax-7}{x^{2}}>0\\iff ax-7>0\\iff x>\\frac7a$. Per Rolle su $[1;7]$: $a>7$ e $f(1)=f(7)\\Rightarrow a-7=\\frac{a-1}{7}\\Rightarrow a=8$. Poi $f'(x)=0$ dà $c=\\frac{14}{8}=\\frac74$.",
       r"""
<p>Determinare il dominio della funzione $f(x)=\ln\left(\dfrac{ax-7}{x^{2}}\right)$ con $a$ parametro reale positivo. Successivamente, individuare il valore di $a$ in corrispondenza del quale risultano soddisfatte le ipotesi del teorema di Rolle nell'intervallo $[1;7]$ e le coordinate del punto che ne verifica la tesi.</p>
""",
       r"""
<p><strong>Dominio.</strong> L'argomento del logaritmo deve essere positivo: poiché $x^{2}>0$ per $x\ne 0$, il segno della frazione è quello di $ax-7$. Quindi</p>
<p>$$ax-7>0\;\Longrightarrow\;x>\frac{7}{a},\qquad D=\left(\frac{7}{a};+\infty\right).$$</p>
<p><strong>Teorema di Rolle su $[1;7]$.</strong> Servono continuità su $[1;7]$, derivabilità su $]1;7[$ e $f(1)=f(7)$.</p>
<p>Per la continuità su $[1;7]$ occorre che $\frac{7}{a}<1$, cioè $a>7$.</p>
<p>La derivata è</p>
<p>$$f'(x)=\frac{a}{ax-7}-\frac{2}{x}=\frac{ax-2(ax-7)}{x(ax-7)}=\frac{-ax+14}{x(ax-7)}$$</p>
<p>ed è definita su $]1;7[$ per $a>7$.</p>
<p>Imponiamo $f(1)=f(7)$:</p>
<p>$$\ln(a-7)=\ln\left(\frac{7a-7}{49}\right)=\ln\left(\frac{a-1}{7}\right)$$</p>
<p>$$\Longrightarrow\;a-7=\frac{a-1}{7}\;\Longrightarrow\;7a-49=a-1\;\Longrightarrow\;6a=48\;\Longrightarrow\;a=8.$$</p>
<p>Con $a=8$ (maggiore di $7$) le ipotesi di Rolle sono soddisfatte. Cerchiamo il punto $c$:</p>
<p>$$f'(c)=0\;\Longrightarrow\;-8c+14=0\;\Longrightarrow\;c=\frac{7}{4}\in\,]1;7[.$$</p>
<p>Ordinata del punto:</p>
<p>$$f\!\left(\frac{7}{4}\right)=\ln\left(\frac{8\cdot\frac{7}{4}-7}{\left(\frac{7}{4}\right)^{2}}\right)=\ln\left(\frac{14-7}{\frac{49}{16}}\right)=\ln\frac{16}{7}.$$</p>
<p>Il punto garantito dal teorema di Rolle è quindi $\left(\dfrac{7}{4};\ \ln\dfrac{16}{7}\right)$.</p>
"""),
    _x("Suppletiva", "Q5", "Quesito 5", "Funzione razionale con parametri", "derivate", "Derivate e studio di funzione",
       "Asintoto orizzontale $y=2$: $\\lim_{x\\to\\infty}f(x)=\\frac a2=2\\Rightarrow a=4$. Punto stazionario in $x=1$: $f'(1)=0$; con $a=4$ si ricava $b=-5$. Poi cerca gli asintoti verticali: $2x^{2}+5x-1=0$.",
       r"""
<p>Determinare i valori dei parametri reali $a$ e $b$ della funzione</p>
<p>$$f(x)=\frac{ax^{2}+bx+3}{2x^{2}+5x-1}$$</p>
<p>in modo che essa abbia la retta $y=2$ come asintoto orizzontale e un punto stazionario per $x=1$. In corrispondenza dei valori trovati, stabilire se $f(x)$ presenta ulteriori asintoti.</p>
""",
       r"""
<p><strong>Asintoto orizzontale $y=2$</strong>: per $x\to\pm\infty$ il limite è il rapporto dei coefficienti di grado 2:</p>
<p>$$\lim_{x\to\pm\infty}f(x)=\frac{a}{2}=2\;\Longrightarrow\;a=4.$$</p>
<p><strong>Punto stazionario in $x=1$:</strong> $f'(1)=0$. Con $a=4$, indicando $N=4x^{2}+bx+3$ e $D=2x^{2}+5x-1$:</p>
<p>$$f'(x)=\frac{(8x+b)D-(4x^{2}+bx+3)(4x+5)}{D^{2}}.$$</p>
<p>In $x=1$: $D(1)=6$, $N(1)=7+b$, $N'(1)=8+b$, $D'(1)=9$, quindi</p>
<p>$$(8+b)\cdot 6-(7+b)\cdot 9=0\;\Longrightarrow\;48+6b-63-9b=0\;\Longrightarrow\;-3b=15\;\Longrightarrow\;b=-5.$$</p>
<p>La funzione è</p>
<p>$$f(x)=\frac{4x^{2}-5x+3}{2x^{2}+5x-1}.$$</p>
<p><strong>Altri asintoti.</strong> Il denominatore si annulla per</p>
<p>$$2x^{2}+5x-1=0\;\Longrightarrow\;x=\frac{-5\pm\sqrt{33}}{4},$$</p>
<p>che non annullano il numeratore: due asintoti verticali di equazioni $x=\dfrac{-5-\sqrt{33}}{4}$ e $x=\dfrac{-5+\sqrt{33}}{4}$.</p>
<p>Non ci sono asintoti obliqui (c'è già quello orizzontale $y=2$) né altri asintoti.</p>
"""),
    _x("Suppletiva", "Q6", "Quesito 6", "Iperbole e triangoli equivalenti", "geometria", "Geometria analitica nel piano",
       "Tangente in $P(a;\\frac{k}{a})$: $y'=-\\frac{k}{x^{2}}\\Rightarrow y'(a)=-\\frac{k}{a^{2}}$; la tangente è $y=-\\frac{k}{a^{2}}x+\\frac{2k}{a}$, con intercette $A(2a;0)$ e $B(0;\\frac{2k}{a})$. Le aree dei due triangoli valgono $|k|$.",
       r"""
<p>In un sistema di assi cartesiani $Oxy$, si consideri l'iperbole equilatera di equazione $xy=k$, con $k$ parametro reale non nullo. Sia $t$ la retta tangente all'iperbole in un suo punto $P$. Detti $A$ e $B$ i punti in cui $t$ interseca gli assi del riferimento, dimostrare che i triangoli $APO$ e $BPO$ sono equivalenti e che la loro area non dipende dalla scelta di $P$.</p>
""",
       r"""
<p>Scriviamo l'iperbole come $y=\frac{k}{x}$ e sia $P\left(a;\frac{k}{a}\right)$ con $a\ne 0$ un suo punto generico.</p>
<p>La derivata è $y'=-\frac{k}{x^{2}}$, quindi in $P$:</p>
<p>$$m_t=-\frac{k}{a^{2}}.$$</p>
<p>La tangente è</p>
<p>$$y-\frac{k}{a}=-\frac{k}{a^{2}}(x-a)\;\Longrightarrow\;y=-\frac{k}{a^{2}}x+\frac{2k}{a}.$$</p>
<p>Intersezioni con gli assi:</p>
<p>$$y=0\;\Longrightarrow\;x=2a\;\Rightarrow\;A(2a;0);\qquad x=0\;\Longrightarrow\;y=\frac{2k}{a}\;\Rightarrow\;B\left(0;\frac{2k}{a}\right).$$</p>
<p>Area del triangolo $APO$ (base $OA$, altezza $|y_P|$):</p>
<p>$$S_{APO}=\frac{1}{2}\cdot|OA|\cdot|y_P|=\frac{1}{2}\cdot|2a|\cdot\left|\frac{k}{a}\right|=|k|.$$</p>
<p>Area del triangolo $BPO$ (base $OB$, altezza $|x_P|$):</p>
<p>$$S_{BPO}=\frac{1}{2}\cdot|OB|\cdot|x_P|=\frac{1}{2}\cdot\left|\frac{2k}{a}\right|\cdot|a|=|k|.$$</p>
<p>Le due aree sono uguali e valgono $|k|$, indipendentemente dalla scelta di $P$: i triangoli sono equivalenti e la loro area non dipende da $P$.</p>
"""),
    # ---------------------------- STRAORDINARIA ---------------------------- #
    _x("Straordinaria", "Q1", "Quesito 1", "Angoli alla circonferenza e triangoli simili", "geometria", "Geometria euclidea",
       "$\\widehat{ACB}=\\widehat{ADB}$ (stesso arco $AB$). Poiché $AC\\parallel BD$, gli angoli alterni interni danno $\\widehat{DAC}=\\widehat{BDA}$ e $\\widehat{DBC}=\\widehat{BCA}$: quindi $ACO$ e $BOD$ sono isosceli. Infine $\\widehat{AOC}=\\widehat{BOD}$ (opposti al vertice): sono simili.",
       r"""
<p>Sia data una circonferenza $\Gamma$ e siano $A\widehat{C}B$ e $A\widehat{D}B$ angoli alla circonferenza che insistono sull'arco $AB$, con $AC$ parallelo a $DB$. Detto $O$ il punto di intersezione di $BC$ e $AD$, dimostrare che i triangoli $ACO$ e $BOD$ sono isosceli e simili fra di loro.</p>
""",
       r"""
<p>Per il teorema dell'angolo alla circonferenza, gli angoli che insistono sullo stesso arco $AB$ sono congruenti:</p>
<p>$$\widehat{ACB}=\widehat{ADB}.$$</p>
<p>Poiché $AC\parallel BD$, tagliate dalla trasversale $AD$, gli angoli alterni interni sono uguali:</p>
<p>$$\widehat{DAC}=\widehat{BDA}.$$</p>
<p>Nel triangolo $ACO$: $\widehat{ACO}=\widehat{ACB}=\widehat{ADB}=\widehat{DAC}=\widehat{CAO}$, quindi il triangolo $ACO$ ha due angoli uguali ed è <strong>isoscele</strong> (con $AO=CO$).</p>
<p>Analogamente, con la trasversale $BC$: $\widehat{DBC}=\widehat{BCA}=\widehat{ADB}=\widehat{BDO}$, quindi anche $BOD$ è <strong>isoscele</strong> (con $BO=DO$).</p>
<p>Infine i triangoli $ACO$ e $BOD$ hanno:</p>
<ul>
  <li>gli angoli $\widehat{AOC}$ e $\widehat{BOD}$ congruenti (opposti al vertice);</li>
  <li>gli angoli alla base congruenti per quanto dimostrato.</li>
</ul>
<p>Hanno quindi i tre angoli congruenti e sono <strong>simili</strong>.</p>
"""),
    _x("Straordinaria", "Q2", "Quesito 2", "Due dadi: probabilità delle somme", "probabilita", "Probabilità, combinatorio e statistica",
       "Casi possibili $36$. Somma 10: $(4,6),(5,5),(6,4)$. Multiplo di 2 o 3: complementare con somme $5,7,11$ ($4+6+2=12$ casi). Multiplo di 2 e di 3 = multiplo di 6: somme $6$ ($5$ casi) e $12$ ($1$ caso).",
       r"""
<p>Lanciando due dadi regolari a sei facce, qual è la probabilità di:</p>
<ul>
  <li>ottenere somma $10$;</li>
  <li>ottenere per somma un numero multiplo di $2$ o di $3$;</li>
  <li>ottenere per somma un numero multiplo di $2$ e di $3$.</li>
</ul>
""",
       r"""
<p>Le coppie possibili sono $6^{2}=36$, equiprobabili.</p>
<p><strong>Somma 10:</strong> casi favorevoli $(4;6)$, $(5;5)$, $(6;4)$: $3$ casi.</p>
<p>$$P=\frac{3}{36}=\frac{1}{12}.$$</p>
<p><strong>Multiplo di 2 o di 3:</strong> le somme possibili vanno da 2 a 12; sono escluse solo $5$, $7$ e $11$ (non multiple né di 2 né di 3). Contiamole:</p>
<ul>
  <li>somma 5: $(1;4),(2;3),(3;2),(4;1)$ → 4 casi;</li>
  <li>somma 7: $(1;6),(2;5),(3;4),(4;3),(5;2),(6;1)$ → 6 casi;</li>
  <li>somma 11: $(5;6),(6;5)$ → 2 casi.</li>
</ul>
<p>In totale $12$ casi non favorevoli:</p>
<p>$$P=1-\frac{12}{36}=\frac{24}{36}=\frac{2}{3}.$$</p>
<p><strong>Multiplo di 2 e di 3</strong> (cioè multiplo di 6): somme $6$ e $12$.</p>
<p>Somma 6: $(1;5),(2;4),(3;3),(4;2),(5;1)$ → 5 casi; somma 12: $(6;6)$ → 1 caso.</p>
<p>$$P=\frac{5+1}{36}=\frac{6}{36}=\frac{1}{6}.$$</p>
"""),
    _x("Straordinaria", "Q5", "Quesito 5", "Continuità senza derivabilità", "derivate", "Derivate e studio di funzione",
       "$f(x)=|x-1|+\\sqrt[3]{x^{3}+x^{2}}$ è continua su $\\mathbb R$. Studia $g'(x)=\\frac{3x^{2}+2x}{3(x^{3}+x^{2})^{2/3}}$: in $x=0$ i limiti sono $+\\infty$ e $-\\infty$ (cuspide); in $x=-1$ $+\\infty$ da entrambi i lati (flesso a tangente verticale); in $x=1$ il modulo dà due derivate finite diverse (punto angoloso).",
       r"""
<p>Individuare e classificare i punti in cui la funzione $f(x)=|x-1|+\sqrt[3]{x^{3}+x^{2}}$ è continua ma non derivabile.</p>
""",
       r"""
<p>La funzione è somma di funzioni continue su $\mathbb{R}$ (valore assoluto e funzione composta con radice cubica, definita ovunque): è quindi continua su tutto $\mathbb{R}$.</p>
<p>Scriviamo $g(x)=\sqrt[3]{x^{3}+x^{2}}=\sqrt[3]{x^{2}(x+1)}$. Per $x\ne 0$ e $x\ne -1$:</p>
<p>$$g'(x)=\frac{3x^{2}+2x}{3\left(x^{3}+x^{2}\right)^{2/3}}.$$</p>
<p>Analizziamo i punti critici:</p>
<ul>
  <li><strong>$x=0$</strong>: $g'(x)=\dfrac{x(3x+2)}{3|x|^{4/3}(x+1)^{2/3}}$. Per $x\to0^{+}$ si ha $g'(x)\to+\infty$, per $x\to0^{-}$ si ha $g'(x)\to-\infty$: limite infinito con segni opposti ⇒ <strong>punto di cuspide</strong>.</li>
  <li><strong>$x=-1$</strong>: il numeratore tende a $3+(-2)=1$, il denominatore a $0^{+}$ da entrambe le parti: $g'(x)\to+\infty$ per $x\to-1^{\pm}$ ⇒ <strong>flesso a tangente verticale</strong>.</li>
  <li><strong>$x=1$</strong>: per il modulo $|x-1|$ le derivate laterali sono
    $$f'_{-}(1)=-1+g'(1)=-1+\frac{5}{3\cdot 2^{2/3}},\qquad f'_{+}(1)=+1+g'(1)=1+\frac{5}{3\cdot 2^{2/3}},$$
    finite ma diverse ⇒ <strong>punto angoloso</strong>.</li>
</ul>
<p>Punti di non derivabilità (con classificazione): $x=0$ cuspide; $x=-1$ flesso a tangente verticale; $x=1$ punto angoloso.</p>
"""),
    _x("Straordinaria", "Q7", "Quesito 7", "Iperbole e tangenti nei vertici", "geometria", "Geometria analitica nel piano",
       "Se $k>0$ i vertici stanno su $y=x$ ($x=\\pm\\sqrt k$): $y'=-\\frac{k}{x^{2}}=-1$, tangenti perpendicolari a $y=x$. Se $k<0$ i vertici stanno su $y=-x$ ($x=\\pm\\sqrt{-k}$): $y'=+1$, tangenti perpendicolari a $y=-x$.",
       r"""
<p>In un sistema di riferimento cartesiano $Oxy$, l'equazione $xy=k$, con $k$ parametro reale non nullo, rappresenta un'iperbole equilatera riferita ai propri asintoti. Si dimostri che le rette tangenti nei suoi vertici sono perpendicolari alle bisettrici dei quadranti del sistema di riferimento considerato.</p>
""",
       r"""
<p>Scriviamo l'iperbole come $y=\dfrac{k}{x}$, con $x\ne0$ e $k\ne0$; la derivata è $y'=-\dfrac{k}{x^{2}}$.</p>
<p><strong>Caso $k>0$.</strong> I vertici dell'iperbole stanno sulla bisettrice $y=x$ del primo e terzo quadrante:</p>
<p>$$\begin{cases}y=x\\ xy=k\end{cases}\;\Longrightarrow\;x^{2}=k\;\Longrightarrow\;x=\pm\sqrt{k}.$$</p>
<p>Nei vertici $x=\pm\sqrt{k}$ la derivata vale</p>
<p>$$y'(\pm\sqrt{k})=-\frac{k}{k}=-1.$$</p>
<p>Le tangenti hanno coefficiente angolare $-1$: sono perpendicolari alla retta $y=x$ (coefficiente $1$, con $1\cdot(-1)=-1$).</p>
<p><strong>Caso $k<0$.</strong> I vertici stanno sulla bisettrice $y=-x$:</p>
<p>$$\begin{cases}y=-x\\ xy=k\end{cases}\;\Longrightarrow\;-x^{2}=k\;\Longrightarrow\;x=\pm\sqrt{-k}.$$</p>
<p>In corrispondenza:</p>
<p>$$y'(\pm\sqrt{-k})=-\frac{k}{-k}=1.$$</p>
<p>Le tangenti hanno coefficiente $1$: sono perpendicolari alla retta $y=-x$ (coefficiente $-1$, con $1\cdot(-1)=-1$).</p>
<p>In entrambi i casi le tangenti nei vertici sono perpendicolari alla bisettrice su cui si trovano i vertici stessi.</p>
"""),
    _x("Straordinaria", "Q8", "Quesito 8", "Derivate e divisibilità", "algebra", "Algebra",
       "Per $f(x)=x^{p}$ si ha $f^{(p-1)}(x)=p!\\,x=p(p-1)\\cdots 2\\,x$, multiplo di $p$. Quindi $f^{(p-1)}(x)+1\\equiv 1\\pmod p$: non è mai divisibile per $p$. Verifica per $p=2,3,5,7$: $2x+1$, $6x+1$, $120x+1$, $5040x+1$.",
       r"""
<p>Scrive Paolo Giordano ne <em>La solitudine dei numeri primi</em>: «I numeri primi sono divisibili soltanto per 1 e per sé stessi. [...]».</p>
<p>Si considerino la funzione $f(x)=x^{p}$ e la sua derivata $(p-1)$-esima $f^{(p-1)}$. Si può dimostrare che, se $p$ è un numero primo, allora $p$ divide $f^{(p-1)}(x)+1$. Verificare la correttezza di tale affermazione per tutti i numeri primi minori di $10$.</p>
""",
       r"""
<p>Calcoliamo la derivata $(p-1)$-esima di $f(x)=x^{p}$ (con $p\ge2$ primo):</p>
<p>$$f^{(p-1)}(x)=p(p-1)(p-2)\cdots 2\cdot x=p!\,x.$$</p>
<p>Poiché $p!$ è multiplo di $p$, per ogni $x$ intero si ha $f^{(p-1)}(x)\equiv0\pmod p$, dunque</p>
<p>$$f^{(p-1)}(x)+1\equiv 1\pmod p:$$</p>
<p>il numero $f^{(p-1)}(x)+1$ <strong>non è mai divisibile per $p$</strong>.</p>
<p>Verifica per i primi minori di $10$:</p>
<ul>
  <li>$p=2$: $f'(x)=2x$, $2x+1$ è dispari → non divisibile per 2;</li>
  <li>$p=3$: $f''(x)=6x$, $6x+1$ non è divisibile per 3 (dà resto 1);</li>
  <li>$p=5$: $f^{(4)}(x)=120x$, $120x+1$ termina con la cifra 1 → non divisibile per 5;</li>
  <li>$p=7$: $f^{(6)}(x)=5040x$, con $5040$ divisibile per 7, quindi $5040x+1\equiv1\pmod 7$ → non divisibile per 7.</li>
</ul>
<p><strong>Conclusione:</strong> l'affermazione «$p$ divide $f^{(p-1)}(x)+1$» è <strong>falsa</strong> per tutti i primi considerati (e in generale per ogni primo $p$); è vero il contrario: $f^{(p-1)}(x)$ è divisibile per $p$, mentre $f^{(p-1)}(x)+1$ non lo è mai.</p>
"""),
]
