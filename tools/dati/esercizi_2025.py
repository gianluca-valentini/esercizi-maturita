# -*- coding: utf-8 -*-
"""Esercizi 2025 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica)."""

def _x(sess, num, etich, arg, key, cat, sugg, testo, sol):
    return {
        "id": "2025-%s-%s" % (sess[:3].lower(), num.lower()),
        "anno": 2025, "sessione": sess, "tipo": "Quesito", "numero": num,
        "etichetta": etich, "argomento": arg, "argomentoKey": key, "categoria": cat,
        "fonte": "Esame di Stato 2025 · Sessione %s · %s" % (sess, etich),
        "fonteBreve": "2025 %s · %s" % (sess, num),
        "suggerimento": sugg, "testoHtml": testo, "soluzioneHtml": sol,
    }

ESERCIZI = [
    # ----------------------------- ORDINARIA ----------------------------- #
    _x("Ordinaria", "Q1", "Quesito 1", "Mediana e punti sui lati", "geometria", "Geometria euclidea",
       "Poiché $\\frac{AB'}{AB}=\\frac{AC'}{AC}=\\frac13$, il teorema di Talete dà $B'C'\\parallel BC$. Con $MB'=MC'$ il triangolo $MB'C'$ è isoscele: usa gli angoli alterni interni e confronta i triangoli $BMB'$ e $CMC'$ (primo criterio).",
       r"""
<p>Dato un triangolo $ABC$, sia $M$ il punto medio del lato $BC$ e siano $B'$ e $C'$ due punti, rispettivamente, sul lato $AB$ e sul lato $AC$, in modo tale che $AB'=\frac{1}{3}AB$ e $AC'=\frac{1}{3}AC$.</p>
<p>Dimostrare che, se i segmenti $MB'$ e $MC'$ sono tra loro congruenti, allora lo sono anche i lati $AB$ e $AC$.</p>
""",
       r"""
<p>Poiché $\frac{AB'}{AB}=\frac{AC'}{AC}=\frac{1}{3}$, per l'inverso del teorema di Talete:</p>
<p>$$B'C'\parallel BC.$$</p>
<p>Per ipotesi $MB'=MC'$: il triangolo $MB'C'$ è isoscele sulla base $B'C'$, quindi</p>
<p>$$\widehat{MB'C'}=\widehat{MC'B'}.$$</p>
<p>Essendo $B'C'\parallel BC$, gli angoli alterni interni rispetto alle trasversali $MB'$ e $MC'$ sono uguali:</p>
<p>$$\widehat{BMB'}=\widehat{MB'C'},\qquad \widehat{CMC'}=\widehat{MC'B'},$$</p>
<p>da cui $\widehat{BMB'}=\widehat{CMC'}$.</p>
<p>Confrontiamo i triangoli $BMB'$ e $CMC'$:</p>
<ul>
  <li>$BM=MC$ (M è il punto medio di $BC$);</li>
  <li>$MB'=MC'$ (ipotesi);</li>
  <li>$\widehat{BMB'}=\widehat{CMC'}$.</li>
</ul>
<p>Per il primo criterio di congruenza i due triangoli sono congruenti; in particolare $BB'=CC'$.</p>
<p>Quindi:</p>
<p>$$AB-AB'=AC-AC'\;\Longrightarrow\;AB-\frac{1}{3}AB=AC-\frac{1}{3}AC\;\Longrightarrow\;\frac{2}{3}AB=\frac{2}{3}AC\;\Longrightarrow\;AB=AC.$$</p>
"""),
    _x("Ordinaria", "Q3", "Quesito 3", "Continuità e derivabilità a tratti", "derivate", "Derivate e studio di funzione",
       "Controlla $x=0$: da sinistra $f\\to0$, da destra $1+\\tan\\frac{3\\pi}{4}=1-1=0$ → continua. Derivate: a sinistra $f'(0^-)=-8$; a destra $f'(x)=\\frac{1}{\\cos^{2}(x+3\\pi/4)}$ che in $0$ vale $2$. Non uguali: punto angoloso.",
       r"""
<p>Una parte del profilo de <em>Forme uniche della continuità nello spazio</em> di Boccioni, in un opportuno sistema di riferimento, può essere approssimata dalla funzione</p>
<p>$$f(x)=\begin{cases}-4x^{2}-8x & -1\le x<0\\[2pt] 1+\tan\left(x+\dfrac{3\pi}{4}\right) & 0<x\le 2.\end{cases}$$</p>
<p>Tracciare il grafico di $f$, dopo averne analizzato la continuità e la derivabilità nell'intervallo $[-1;2]$.</p>
""",
       r"""
<p><strong>Continuità.</strong> Il primo tratto è un polinomio, quindi è continuo. Il secondo tratto $1+\tan\left(x+\frac{3\pi}{4}\right)$ è definito dove $x+\frac{3\pi}{4}\ne\frac{\pi}{2}+k\pi$, cioè $x\ne-\frac{\pi}{4}+k\pi$; in $(0;2]$ l'unico valore critico sarebbe $x=\frac{3\pi}{4}\approx2{,}36>2$, quindi il secondo tratto è continuo su $(0;2]$.</p>
<p>In $x=0$:</p>
<p>$$\lim_{x\to 0^{-}}f(x)=0,\qquad f(0)=0,\qquad \lim_{x\to 0^{+}}\left[1+\tan\left(x+\frac{3\pi}{4}\right)\right]=1+\tan\frac{3\pi}{4}=1-1=0.$$</p>
<p>I due limiti coincidono con $f(0)$: $f$ è <strong>continua</strong> su tutto $[-1;2]$.</p>
<p><strong>Derivabilità.</strong> Per $-1<x<0$: $f'(x)=-8x-8$. Per $0<x\le2$:</p>
<p>$$f'(x)=\frac{1}{\cos^{2}\left(x+\frac{3\pi}{4}\right)}=1+\tan^{2}\left(x+\frac{3\pi}{4}\right).$$</p>
<p>In $x=0$:</p>
<p>$$\lim_{x\to0^{-}}f'(x)=-8,\qquad \lim_{x\to0^{+}}f'(x)=\frac{1}{\cos^{2}\frac{3\pi}{4}}=2.$$</p>
<p>I due limiti sono finiti ma diversi: in $x=0$ c'è un <strong>punto angoloso</strong> (non derivabile). La funzione è derivabile su $[-1;0[$ e su $]0;2]$.</p>
<p><strong>Grafico.</strong> Su $[-1;0[$: parabola $y=-4x^{2}-8x=-4(x+1)^{2}+4$, concavità verso il basso, vertice $V(-1;4)$, passa per $O(0;0)$ ed è decrescente su $(-1;0]$. Su $]0;2]$: grafico di $\tan$ traslato di $\frac{3\pi}{4}$ a sinistra e $1$ in alto, crescente, da $(0;0)$ (con pendenza $2$) fino a $f(2)=1+\tan\left(2+\frac{3\pi}{4}\right)\approx 3{,}72$.</p>
"""),
    _x("Ordinaria", "Q4", "Quesito 4", "Retta normale a una curva", "derivate", "Derivate e studio di funzione",
       "Poni $h(x)=g(x)\\sin^{2}x$: $h(\\pi/4)=2\\cdot\\frac12=1$; $h'(x)=g'\\sin^{2}x+g\\cdot 2\\sin x\\cos x$ e $h'(\\pi/4)=1+2=3$. La normale ha pendenza $-\\frac{1}{3}$.",
       r"""
<p>Assegnata una funzione $g$, derivabile in $\mathbb{R}$ e tale che $g\!\left(\frac{\pi}{4}\right)=g'\!\left(\frac{\pi}{4}\right)=2$, determinare l'equazione della retta normale alla curva $y=g(x)\sin^{2}x$ nel suo punto di ascissa $\frac{\pi}{4}$.</p>
""",
       r"""
<p>Sia $h(x)=g(x)\sin^{2}x$. Nel punto di ascissa $\frac{\pi}{4}$:</p>
<p>$$h\!\left(\frac{\pi}{4}\right)=g\!\left(\frac{\pi}{4}\right)\sin^{2}\frac{\pi}{4}=2\cdot\frac{1}{2}=1\;\Longrightarrow\;P\!\left(\frac{\pi}{4};\,1\right).$$</p>
<p>La derivata è</p>
<p>$$h'(x)=g'(x)\sin^{2}x+g(x)\cdot 2\sin x\cos x,$$</p>
<p>$$h'\!\left(\frac{\pi}{4}\right)=g'\!\left(\frac{\pi}{4}\right)\cdot\frac{1}{2}+g\!\left(\frac{\pi}{4}\right)\cdot 2\cdot\frac{\sqrt2}{2}\cdot\frac{\sqrt2}{2}=2\cdot\frac12+2\cdot 1=3.$$</p>
<p>La retta normale è perpendicolare alla tangente, quindi ha coefficiente angolare $m=-\dfrac{1}{h'(\pi/4)}=-\dfrac13$ e passa per $P$:</p>
<p>$$y-1=-\frac13\left(x-\frac{\pi}{4}\right)\;\Longrightarrow\;y=-\frac13 x+1+\frac{\pi}{12}.$$</p>
"""),
    _x("Ordinaria", "Q5", "Quesito 5", "Curve tangenti con esponenziali", "derivate", "Derivate e studio di funzione",
       "Tangenza: $e^{x}=6-ke^{-x}$ e $e^{x}=ke^{-x}$. Sommando o sostituendo: $2e^{x}=6\\Rightarrow x=\\ln3$, poi $k=e^{2x}=9$. Punto di contatto $(\\ln3;3)$.",
       r"""
<p>Determinare il valore del parametro reale $k$ in modo che le due curve $y=e^{x}$ e $y=6-ke^{-x}$ risultino tangenti tra loro, individuando le coordinate del punto di contatto.</p>
""",
       r"""
<p>Indichiamo $f(x)=e^{x}$ e $g(x)=6-ke^{-x}$. Per la tangenza nel punto di ascissa $x$:</p>
<p>$$\begin{cases}f(x)=g(x)\\ f'(x)=g'(x)\end{cases}\;\Longrightarrow\;\begin{cases}e^{x}=6-ke^{-x}\\ e^{x}=ke^{-x}\end{cases}$$</p>
<p>Dalla seconda $ke^{-x}=e^{x}$. Sostituendo nella prima:</p>
<p>$$e^{x}=6-e^{x}\;\Longrightarrow\;2e^{x}=6\;\Longrightarrow\;e^{x}=3\;\Longrightarrow\;x=\ln 3.$$</p>
<p>Dalla seconda: $k=e^{2x}=e^{2\ln3}=3^{2}=9$.</p>
<p>Il punto di contatto ha ordinata $e^{\ln3}=3$: è $\left(\ln3;\,3\right)$. Quindi $k=9$.</p>
"""),
    _x("Ordinaria", "Q7", "Quesito 7", "Il colpo di Venere", "probabilita", "Probabilità, combinatorio e statistica",
       "Casi possibili $4^{4}=256$. «Colpo di Venere» = 4 numeri diversi: $4!=24$ casi. «4 numeri uguali»: 4 casi (tutti 1, tutti 2, tutti 3, tutti 4).",
       r"""
<p>Cicerone, nel dialogo con il fratello Quinto, parla del <em>colpo di Venere</em>, che consiste nel lanciare $4$ dadi a $4$ facce ottenendo $4$ risultati diversi. Supponendo che le facce di ciascun dado siano equiprobabili, determinare:</p>
<ul>
  <li>la probabilità di ottenere il colpo di Venere nel lancio di $4$ dadi;</li>
  <li>la probabilità di ottenere $4$ numeri tutti uguali.</li>
</ul>
""",
       r"""
<p>I casi possibili sono le quaterne ordinate di esiti tra $1$ e $4$: $4^{4}=256$.</p>
<p><strong>Colpo di Venere</strong> (4 numeri tutti diversi): i casi favorevoli sono le permutazioni di $4$ elementi distinti: $4!=24$.</p>
<p>$$P=\frac{24}{256}=\frac{3}{32}\approx 0{,}09375=9{,}375\%.$$</p>
<p><strong>4 numeri tutti uguali:</strong> i casi favorevoli sono $(1,1,1,1)$, $(2,2,2,2)$, $(3,3,3,3)$, $(4,4,4,4)$: $4$ casi.</p>
<p>$$P=\frac{4}{256}=\frac{1}{64}\approx 0{,}015625=1{,}5625\%.$$</p>
"""),
    _x("Ordinaria", "Q8", "Quesito 8", "Anagrammi di parole", "combinatorio", "Probabilità, combinatorio e statistica",
       "STUDIARE: 8 lettere tutte distinte → $8!$. Con «ARTE» consecutiva: tratta ARTE come un blocco unico insieme a S,U,D,I → $5!$. VACANZA: 7 lettere con la A ripetuta 3 volte → $\\frac{7!}{3!}$.",
       r"""
<p>Quanti sono gli anagrammi, anche senza significato, della parola «STUDIARE»? In quanti di tali anagrammi si può leggere consecutivamente la parola «ARTE», come ad esempio in «SUARTEDI»?</p>
<p>Quanti sono gli anagrammi, anche senza significato, della parola «VACANZA»?</p>
""",
       r"""
<p><strong>«STUDIARE»</strong> ha 8 lettere tutte distinte: il numero di anagrammi è il numero di permutazioni di 8 elementi:</p>
<p>$$8!=40\,320.$$</p>
<p>Per gli anagrammi contenenti «ARTE» di seguito: consideriamo come un unico blocco la stringa «ARTE», insieme alle lettere S, U, D, I: si permutano 5 elementi:</p>
<p>$$5!=120.$$</p>
<p>(Equivalentemente: 5 posizioni possibili per il blocco ARTE × $4!$ permutazioni delle altre lettere $=5\cdot 24=120$.)</p>
<p><strong>«VACANZA»</strong> ha 7 lettere, di cui la A ripetuta 3 volte e le altre 4 distinte: permutazioni con ripetizione:</p>
<p>$$\frac{7!}{3!}=\frac{5040}{6}=840.$$</p>
"""),
    # ----------------------------- SUPPLETIVA ----------------------------- #
    _x("Suppletiva", "Q1", "Quesito 1", "Rettangolo aureo e piegatura", "geometria", "Geometria euclidea",
       "Poni $AB=x$. Dalla piega, $ABPC'$ è aureo; il triangolo rettangolo isoscele e il quadrato danno $C'D=C'P=AB=x$ e $AD=\\varphi x$. Allora $AC'=AD-x=(\\varphi-1)x$ e $\\frac{AB}{AC'}=\\varphi$.",
       r"""
<p>Un rettangolo si dice aureo se il rapporto fra i suoi lati è uguale a $\varphi=\dfrac{1+\sqrt{5}}{2}$. Sia dato un foglio la cui forma è un rettangolo aureo $ABCD$. Dopo aver piegato il foglio come mostrato in figura, verificare che anche il rettangolo $ABPC'$ è aureo. Successivamente, determinare la lunghezza di $AD$, sapendo che $AC'=40\,\text{cm}$.</p>
""",
       r"""
<p>Poniamo $AB=x$. Nel rettangolo aureo $ABCD$ si ha</p>
<p>$$AD=\varphi\,x=\frac{1+\sqrt5}{2}x.$$</p>
<p>Con la piega si forma il quadrato $C'DCP$ (i cui lati valgono $x$) e il triangolo rettangolo isoscele $C'DP$, con $C'D=C'P=AB=x$.</p>
<p>Allora</p>
<p>$$AC'=AD-C'D=\frac{1+\sqrt5}{2}x-x=\frac{\sqrt5-1}{2}x.$$</p>
<p>Verifichiamo che $ABPC'$ è aureo:</p>
<p>$$\frac{AB}{AC'}=\frac{x}{\frac{\sqrt5-1}{2}x}=\frac{2}{\sqrt5-1}=\frac{2(\sqrt5+1)}{(\sqrt5-1)(\sqrt5+1)}=\frac{2(\sqrt5+1)}{4}=\frac{\sqrt5+1}{2}=\varphi.$$</p>
<p>Quindi $ABPC'$ è aureo.</p>
<p>Se $AC'=40\,\text{cm}$:</p>
<p>$$x=AC'\cdot\frac{2}{\sqrt5-1}=40\cdot\frac{\sqrt5+1}{2}=20(\sqrt5+1)\,\text{cm},$$</p>
<p>$$AD=\varphi x=\frac{\sqrt5+1}{2}\cdot 20(\sqrt5+1)=10(6+2\sqrt5)=20(3+\sqrt5)\,\text{cm}\approx 104{,}7\,\text{cm}.$$</p>
"""),
    _x("Suppletiva", "Q2", "Quesito 2", "Zoe ed Eva: dado e punteggi", "probabilita", "Probabilità, combinatorio e statistica",
       "Zoe fa punto con 5 o 6: $p=\\frac{2}{6}=\\frac13$ (Eva $\\frac23$). Per vincere $3-1$: Zoe vince 2 dei primi 3 lanci e poi anche il quarto: $\\binom32 p^{2}q\\cdot p$.",
       r"""
<p>Zoe sfida Eva al seguente gioco: lanciando un dado regolare a sei facce, Zoe segna un punto quando esce il $5$ oppure il $6$, in caso contrario è Eva a segnare un punto. Vince chi arriva prima a $3$ punti. Qual è la probabilità che Zoe vinca con il punteggio $3-1$?</p>
""",
       r"""
<p>Zoe segna con probabilità $p=\frac{2}{6}=\frac{1}{3}$; Eva con probabilità $q=1-p=\frac{2}{3}$.</p>
<p>Per vincere $3-1$ Zoe deve:</p>
<ul>
  <li>vincere esattamente 2 dei primi 3 lanci (e Eva il terzo punto);</li>
  <li>vincere il quarto lancio (il terzo punto di Zoe).</li>
</ul>
<p>Per le prove ripetute:</p>
<p>$$P=\binom{3}{2}p^{2}q\cdot p=\binom{3}{2}\left(\frac{1}{3}\right)^{2}\cdot\frac{2}{3}\cdot\frac{1}{3}=3\cdot\frac{1}{9}\cdot\frac{2}{3}\cdot\frac{1}{3}=\frac{2}{27}\approx 7{,}4\%.$$</p>
"""),
    _x("Suppletiva", "Q3", "Quesito 3", "Matite nei cassetti", "combinatorio", "Probabilità, combinatorio e statistica",
       "Le 9 matite sono tutte diverse e l'ordine non conta: scegli 4 matite per A tra 9, poi 2 per B tra le 5 rimaste, le altre 3 vanno in C: $\\binom94\\binom52\\binom33$.",
       r"""
<p>Ci sono $9$ matite di $9$ colori diversi e $3$ cassetti indicati con $A$, $B$, $C$. Se $4$ matite devono essere messe nel cassetto $A$, $2$ nel cassetto $B$ e $3$ nel cassetto $C$, quante sono le possibili collocazioni?</p>
""",
       r"""
<p>Le matite sono tutte distinte e l'ordine all'interno di un cassetto non conta:</p>
<p>$$N=\binom{9}{4}\cdot\binom{5}{2}\cdot\binom{3}{3}=126\cdot 10\cdot 1=1260.$$</p>
<p>(Per il cassetto $A$ si scelgono 4 matite tra 9, per $B$ 2 tra le 5 rimaste, le ultime 3 vanno in $C$.)</p>
<p>Le possibili collocazioni sono <strong>1260</strong>.</p>
"""),
    _x("Suppletiva", "Q5", "Quesito 5", "Triangolo di Reuleaux", "geometria", "Geometria euclidea",
       "Ogni arco ha raggio $L$ e angolo al centro $60^\\circ$: lunghezza $\\frac13\\pi L$ cadauno, perimetro $\\pi L$. Per l'area: 3 settori circolari (area $\\frac16\\pi L^2$ ciascuno) meno 2 volte il triangolo equilatero.",
       r"""
<p>Il triangolo di Reuleaux è una figura utilizzata come elemento architettonico in diverse chiese gotiche. Si costruisce a partire da un triangolo equilatero di lato $L$, puntando il compasso in ogni suo vertice e tracciando l'arco minore di circonferenza che ha per estremi gli altri due vertici. Il triangolo di Reuleaux è la regione di piano delimitata dai tre archi tracciati.</p>
<p>Dimostrare che il suo contorno ha lunghezza $\pi L$ ed esprimere la sua area in funzione di $L$.</p>
""",
       r"""
<p>Ogni arco appartiene a una circonferenza di raggio $L$ e ha angolo al centro $60^\circ$ (cioè $\frac{2\pi}{6}$ radianti). La sua lunghezza è</p>
<p>$$\ell=\frac{60^\circ}{360^\circ}\cdot 2\pi L=\frac{\pi}{3}L.$$</p>
<p>Il contorno è formato da tre archi uguali:</p>
<p>$$2p=3\cdot\frac{\pi}{3}L=\pi L.$$</p>
<p><strong>Area.</strong> L'area del triangolo di Reuleaux si ottiene sommando l'area del triangolo equilatero centrale e le tre «lunule» restanti. Ciascuna lunula è</p>
<p>$$A_{\text{lunula}}=A_{\text{settore }60^\circ}-A_{\text{triangolo equilatero}}=\frac{1}{6}\pi L^{2}-\frac{\sqrt3}{4}L^{2}.$$</p>
<p>Quindi:</p>
<p>$$A=A_{\text{triangolo}}+3A_{\text{lunula}}=\frac{\sqrt3}{4}L^{2}+3\left(\frac{1}{6}\pi L^{2}-\frac{\sqrt3}{4}L^{2}\right)=\frac{\pi}{2}L^{2}-\frac{\sqrt3}{2}L^{2}=\frac{\pi-\sqrt3}{2}L^{2}.$$</p>
"""),
    _x("Suppletiva", "Q6", "Quesito 6", "Zeri di una funzione esponenziale", "funzioni", "Funzioni e limiti",
       "$g(x)=\\frac{e^{f(x)}-1}{x^{2}}=0\\iff e^{f(x)}=1\\iff f(x)=0$, con $f(x)=\\sin^{2}x-\\sin x\\cos x=\\sin x(\\sin x-\\cos x)=0$. Escludi $x=0$ (non è nel dominio di $g$): resta $x=kr$ e $x=\\frac{\\pi}{4}+k\\pi$.",
       r"""
<p>Sapendo che $f(x)=\sin^{2}x-\sin x\cos x$, determinare gli zeri della funzione $g(x)=\dfrac{e^{f(x)}-1}{x^{2}}$ nell'intervallo $[-\pi;\pi]$.</p>
""",
       r"""
<p>La funzione $g$ ha dominio $\mathbb{R}\setminus\{0\}$. Si ha:</p>
<p>$$g(x)=0\;\Longleftrightarrow\;e^{f(x)}-1=0\;\Longleftrightarrow\;e^{f(x)}=1\;\Longleftrightarrow\;f(x)=0.$$</p>
<p>Ora:</p>
<p>$$f(x)=\sin^{2}x-\sin x\cos x=\sin x\left(\sin x-\cos x\right)=0.$$</p>
<p>Quindi:</p>
<ul>
  <li>$\sin x=0\Rightarrow x=k\pi$: in $[-\pi;\pi]$ si hanno $x=-\pi$, $x=0$ (da escludere, non è nel dominio di $g$), $x=\pi$;</li>
  <li>$\sin x=\cos x\Rightarrow \tan x=1\Rightarrow x=\frac{\pi}{4}+k\pi$: in $[-\pi;\pi]$ si hanno $x=-\frac{3\pi}{4}$ e $x=\frac{\pi}{4}$.</li>
</ul>
<p>Gli zeri di $g$ in $[-\pi;\pi]$ sono:</p>
<p>$$x\in\left\{-\pi;\ -\frac{3\pi}{4};\ \frac{\pi}{4};\ \pi\right\}.$$</p>
"""),
    _x("Suppletiva", "Q7", "Quesito 7", "Parabola, tangente parallela e distanza minima", "geometria", "Geometria analitica nel piano",
       "La retta $3x+2y-1=0$ ha pendenza $-\\frac32$. Imponi $y'=2x+1=-\\frac32$: $x_T=-\\frac54$, $y_T=\\frac{53}{16}$. La distanza minima da una retta si ha dove la tangente è parallela alla retta.",
       r"""
<p>Determinare le coordinate del punto $T$ sulla parabola $p$ di equazione $y=x^{2}+x+3$, nel quale la retta tangente a $p$ risulta parallela alla retta $r$ di equazione $3x+2y-1=0$. Spiegare perché, sulla parabola $p$, il punto $T$ è quello che si trova alla minima distanza dalla retta $r$.</p>
""",
       r"""
<p>La retta $r$ ha coefficiente angolare $m_r=-\frac32$. La derivata della parabola è $y'=2x+1$; per la tangente parallela a $r$:</p>
<p>$$2x_T+1=-\frac32\;\Longrightarrow\;2x_T=-\frac52\;\Longrightarrow\;x_T=-\frac54.$$</p>
<p>L'ordinata:</p>
<p>$$y_T=\left(-\frac54\right)^{2}-\frac54+3=\frac{25}{16}-\frac{20}{16}+\frac{48}{16}=\frac{53}{16}.$$</p>
<p>Dunque $T\left(-\dfrac54;\ \dfrac{53}{16}\right)$.</p>
<p><strong>Perché è il punto a distanza minima:</strong> la distanza di un punto $P(x;\,x^{2}+x+3)$ della parabola da $r$ è</p>
<p>$$d(P,r)=\frac{\left|3x+2(x^{2}+x+3)-1\right|}{\sqrt{9+4}}=\frac{2x^{2}+5x+5}{\sqrt{13}}$$</p>
<p>($2x^{2}+5x+5>0$ sempre). Derivando:</p>
<p>$$d'(x)=\frac{4x+5}{\sqrt{13}}=0\;\Longrightarrow\;x=-\frac54.$$</p>
<p>$d'$ è negativa per $x<-\frac54$ e positiva dopo: $x=-\frac54$ è il minimo. Geometricamente: nel punto di tangenza della retta parallela a $r$, la distanza dalla retta è minima (la parabola e la retta si «avvicinano» al massimo lì).</p>
"""),
    # ---------------------------- STRAORDINARIA ---------------------------- #
    _x("Straordinaria", "Q1", "Quesito 1", "Poligono regolare con angoli di 150°", "geometria", "Geometria euclidea",
       "Angolo interno $\\frac{(n-2)180^\\circ}{n}=150^\\circ\\Rightarrow n=12$ (dodecagono). Perimetro $12\\cdot 4$. L'apotema è l'altezza di un triangolo isoscele con angolo al centro $30^\\circ$: $OH=2\\tan 75^\\circ=2(2+\\sqrt3)$.",
       r"""
<p>Determinare il perimetro e l'area di un poligono regolare di lato $4\,\text{cm}$, sapendo che gli angoli interni sono ampi $150^\circ$.</p>
""",
       r"""
<p>L'angolo interno di un poligono regolare di $n$ lati misura $\frac{(n-2)\cdot 180^\circ}{n}$:</p>
<p>$$\frac{(n-2)\cdot 180^\circ}{n}=150^\circ\;\Longrightarrow\;180n-360=150n\;\Longrightarrow\;30n=360\;\Longrightarrow\;n=12.$$</p>
<p>Il poligono è un dodecagono regolare. Perimetro:</p>
<p>$$2p=12\cdot 4=48\,\text{cm}.$$</p>
<p>Il dodecagono si scompone in 12 triangoli isosceli con base $4$ e angolo al centro $30^\circ$. L'altezza (apotema) di ciascuno si ottiene con la metà della base $2$ e l'angolo alla base $75^\circ$:</p>
<p>$$a=2\tan 75^\circ=2(2+\sqrt3)\,\text{cm}.$$</p>
<p>Area:</p>
<p>$$A=12\cdot\frac{4\cdot 2(2+\sqrt3)}{2}=48(2+\sqrt3)\,\text{cm}^{2}\approx 179{,}1\,\text{cm}^{2}.$$</p>
"""),
    _x("Straordinaria", "Q2", "Quesito 2", "Probabilità con un'urna di palline", "probabilita", "Probabilità, combinatorio e statistica",
       "Casi possibili $\\binom{16}{5}$. Il complementare di «max > 9» è «tutte e 5 ≤ 9»: $\\binom{9}{5}$. Quindi $P=1-\\frac{\\binom95}{\\binom{16}5}=1-\\frac{126}{4368}=1-\\frac{3}{104}$.",
       r"""
<p>Un'urna contiene $16$ palline, numerate da $1$ a $16$. Vengono estratte in blocco $5$ palline dall'urna; qual è la probabilità che il numero più grande tra quelli usciti sia maggiore di $9$?</p>
""",
       r"""
<p>Le estrazioni possibili (in blocco, senza ordine) sono $\binom{16}{5}=4368$.</p>
<p>«Il numero più grande è maggiore di 9» equivale ad «almeno una pallina ha numero $>9$». Passiamo al complementare: «nessun numero è maggiore di 9», cioè tutte le 5 palline sono scelte tra $1,\dots,9$: $\binom{9}{5}=126$ casi.</p>
<p>$$P(E)=1-\frac{\binom{9}{5}}{\binom{16}{5}}=1-\frac{126}{4368}=1-\frac{3}{104}=\frac{101}{104}\approx 0{,}971=97{,}1\%.$$</p>
"""),
    _x("Straordinaria", "Q3", "Quesito 3", "Numeri di tre cifre con 8 o 0", "combinatorio", "Probabilità, combinatorio e statistica",
       "Numeri di tre cifre: $9\\cdot10\\cdot10=900$. Senza «8»: $8\\cdot 9\\cdot 9=648$ → con almeno un 8: $900-648=252$. Senza «0»: $9\\cdot 9\\cdot 9=729$ → con almeno uno 0: $900-729=171$.",
       r"""
<p>Quanti sono i numeri naturali di tre cifre tali che la cifra «$8$» compare almeno una volta? Quanti quelli in cui la cifra «$0$» compare almeno una volta?</p>
""",
       r"""
<p>I numeri di tre cifre (la prima cifra ≠ 0) sono $9\cdot 10\cdot 10=900$.</p>
<p><strong>Con almeno una cifra 8:</strong> contiamo il complementare, i numeri senza alcun 8: la prima cifra ha 8 scelte (1–7,9), la seconda e la terza 9 scelte ciascuna (tutte tranne 8):</p>
<p>$$900-8\cdot 9\cdot 9=900-648=252.$$</p>
<p><strong>Con almeno uno 0:</strong> complementare, numeri senza alcuno 0: la prima cifra ha 9 scelte (1–9), la seconda e la terza 9 scelte (1–9):</p>
<p>$$900-9\cdot 9\cdot 9=900-729=171.$$</p>
<p>I numeri richiesti sono <strong>252</strong> (con almeno un 8) e <strong>171</strong> (con almeno uno 0).</p>
"""),
    _x("Straordinaria", "Q5", "Quesito 5", "Flusso a tangente orizzontale", "derivate", "Derivate e studio di funzione",
       "Dominio: $x<\\frac1k$. $f_k'(x)=\\frac{-2k^{2}x^{2}+2kx-k}{1-kx}$. Il numeratore ha discriminante $4k^{2}(1-2k)$: un solo punto stazionario (doppio) quando $k=\\frac12$, in $x=1$ (flesso a tangente orizzontale).",
       r"""
<p>Si consideri la famiglia di funzioni $f_k(x)=\ln(1-kx)+kx^{2}$, dove $k$ è un parametro reale non nullo. Determinare il valore di $k$ in modo che il grafico della funzione abbia un punto di flesso a tangente orizzontale.</p>
""",
       r"""
<p>Il dominio è $1-kx>0$. La derivata prima è</p>
<p>$$f_k'(x)=-\frac{k}{1-kx}+2kx=\frac{-k+2kx-2k^{2}x^{2}}{1-kx}.$$</p>
<p>Un flesso a tangente orizzontale è un punto stazionario (derivata nulla) in cui la derivata non cambia segno. I punti stazionari si hanno quando</p>
<p>$$-2k^{2}x^{2}+2kx-k=0,$$</p>
<p>equazione di secondo grado con discriminante</p>
<p>$$\Delta=4k^{2}-8k^{3}=4k^{2}(1-2k).$$</p>
<ul>
  <li>Per $k<\frac12$ ($k\ne0$): $\Delta>0$, due punti stazionari distinti (nessun flesso orizzontale);</li>
  <li>per $k>\frac12$: $\Delta<0$, nessun punto stazionario;</li>
  <li>per $k=\frac12$: $\Delta=0$, un'unica soluzione doppia $x=\dfrac{2k}{4k^{2}}=\dfrac{1}{2k}=1$, e la derivata ha segno costante (non cambia segno): è un <strong>flesso a tangente orizzontale</strong> (discendente).</li>
</ul>
<p>Il valore richiesto è $k=\dfrac12$ (con punto di flesso in $x=1$).</p>
"""),
    _x("Straordinaria", "Q6", "Quesito 6", "Iperbole: retta normale", "geometria", "Geometria analitica nel piano",
       "Curva $y=\\frac3x$: $y'=-\\frac{3}{x^{2}}$. La normale ha pendenza $\\frac{x^{2}}{3}$, che deve valere $3$ (pendenza della retta data): $x^{2}=9$, $x=\\pm3$. Verifica il passaggio per $y=3x-8$: solo $(3;1)$.",
       r"""
<p>Sia $\gamma$ il grafico rappresentativo della curva di equazione $xy=3$. Determinare le coordinate del punto in cui la retta di equazione $y=3x-8$ è normale a $\gamma$.</p>
""",
       r"""
<p>La curva è l'iperbole $y=\frac3x$ con derivata $y'=-\frac{3}{x^{2}}$.</p>
<p>La retta $y=3x-8$ ha coefficiente angolare $m=3$. Se è normale alla curva in un punto di ascissa $x_0$, la tangente alla curva deve avere coefficiente angolare $-\frac13$:</p>
<p>$$y'(x_0)=-\frac{3}{x_0^{2}}=-\frac13\;\Longrightarrow\;x_0^{2}=9\;\Longrightarrow\;x_0=\pm3.$$</p>
<p>Verifichiamo quale punto appartiene alla retta $y=3x-8$:</p>
<ul>
  <li>$x_0=3$: $y_0=\frac33=1$ e $3\cdot3-8=1$ ✓;</li>
  <li>$x_0=-3$: $y_0=-1$ e $3(-3)-8=-17\ne-1$ ✗.</li>
</ul>
<p>Il punto cercato è quindi $(3;\,1)$.</p>
"""),
    _x("Straordinaria", "Q7", "Quesito 7", "Funzione a tratti continua e derivabile", "derivate", "Derivate e studio di funzione",
       "Continuità in $x=1$: $f(1^-)=2e^{1-1}+a=2+a$ e $f(1^+)=b+3$ → $a=b+1$. Derivabilità: derivata sinistra in $1$: $2(2x-1)e^{x^2-x}\\to2$; destra: $2bx+1\\to2b+1$ → $b=\\frac12$.",
       r"""
<p>Data la funzione</p>
<p>$$f(x)=\begin{cases}2e^{x^{2}-x}+a & \text{per } x\le 1\\[2pt] bx^{2}+x+2 & \text{per } x>1\end{cases}$$</p>
<p>determinare il valore dei parametri reali $a$ e $b$ affinché la funzione sia continua e derivabile in tutto $\mathbb{R}$.</p>
""",
       r"""
<p>I due tratti sono continui e derivabili nei rispettivi intervalli; controlliamo il punto di raccordo $x=1$.</p>
<p><strong>Continuità in $x=1$:</strong></p>
<p>$$f(1)=2e^{1-1}+a=2+a,\qquad \lim_{x\to1^{+}}\left(bx^{2}+x+2\right)=b+3.$$</p>
<p>Occorre $2+a=b+3$, cioè $a=b+1$.</p>
<p><strong>Derivabilità in $x=1$:</strong> calcoliamo le derivate:</p>
<p>$$f'(x)=\begin{cases}2(2x-1)e^{x^{2}-x} & x<1\\ 2bx+1 & x>1.\end{cases}$$</p>
<p>Somma dei limiti in $1$:</p>
<p>$$f'_{-}(1)=2(2-1)e^{0}=2,\qquad f'_{+}(1)=2b+1.$$</p>
<p>Occorre $2b+1=2\Rightarrow 2b=1\Rightarrow b=\frac12$; quindi $a=b+1=\frac32$.</p>
<p>I valori cercati sono $a=\dfrac32$, $b=\dfrac12$.</p>
"""),
    _x("Straordinaria", "Q8", "Quesito 8", "Simmetria rispetto al flesso", "derivate", "Derivate e studio di funzione",
       "Dominio $x\\ne0,-1$. $f'(x)=\\frac{-2x^{2}-2x-1}{(x^{2}+x)^{2}}$, $f''(x)=\\frac{2(2x+1)(x^{2}+x+1)}{(x^{2}+x)^{3}}$: cambia segno in $x=-\\frac12$, flesso $F\\left(-\\frac12;0\\right)$. Verifica la simmetria centrale sostituendo $x\\mapsto -1-x$, $y\\mapsto -y$.",
       r"""
<p>Dimostrare che la curva di equazione $y=\dfrac{2x+1}{x^{2}+x}$ è simmetrica rispetto al suo punto di flesso.</p>
""",
       r"""
<p>Il dominio è $\mathbb{R}\setminus\{0,-1\}$. Calcoliamo le derivate:</p>
<p>$$y'=\frac{2(x^{2}+x)-(2x+1)^{2}}{(x^{2}+x)^{2}}=\frac{-2x^{2}-2x-1}{(x^{2}+x)^{2}},$$</p>
<p>$$y''=\frac{(-4x-2)(x^{2}+x)^{2}-(-2x^{2}-2x-1)\cdot 2(x^{2}+x)(2x+1)}{(x^{2}+x)^{4}}=\frac{2(2x+1)(x^{2}+x+1)}{(x^{2}+x)^{3}}.$$</p>
<p>Poiché $x^{2}+x+1>0$ sempre, $y''$ ha lo stesso segno di $\dfrac{2x+1}{(x^{2}+x)^{3}}$ e cambia segno per $x=-\frac12$: l'unico punto di flesso è</p>
<p>$$F\left(-\frac12;\ \frac{2\left(-\frac12\right)+1}{\frac14-\frac12}\right)=F\left(-\frac12;\,0\right).$$</p>
<p><strong>Simmetria centrale di centro $F$:</strong> la trasformazione che scambia $(x;y)$ con $(x';y')$ simmetrici rispetto a $F$ è</p>
<p>$$\begin{cases}x'=-1-x\\ y'=-y.\end{cases}$$</p>
<p>Applichiamola alla curva: se $(x';y')$ sta sulla curva trasformata, cioè</p>
<p>$$y'=\frac{2x'+1}{x'^{2}+x'},$$</p>
<p>sostituendo $x'=-1-x$ e $y'=-y$:</p>
<p>$$-y=\frac{2(-1-x)+1}{(-1-x)^{2}+(-1-x)}=\frac{-2x-1}{x^{2}+x}\;\Longrightarrow\;y=\frac{2x+1}{x^{2}+x}.$$</p>
<p>Si ritrova l'equazione di partenza: la curva è simmetrica rispetto al suo flesso $F\left(-\frac12;0\right)$.</p>
"""),
]
