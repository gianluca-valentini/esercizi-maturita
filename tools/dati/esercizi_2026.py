# -*- coding: utf-8 -*-
"""Esercizi 2026 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica).

Inclusi: algebra, geometria, funzioni/logaritmi, derivate, probabilità e combinatorio.
Esclusi (regola attuale): integrali/aree/volumi/equazioni differenziali e geometria analitica nello spazio.
"""

ESERCIZI = [
    {
        "id": "2026-ord-q1",
        "anno": 2026,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q1",
        "etichetta": "Quesito 1",
        "argomento": "Geometria euclidea e aree",
        "argomentoKey": "geometria",
        "categoria": "Geometria euclidea",
        "fonte": "Esame di Stato 2026 · Sessione Ordinaria · Quesito 1",
        "fonteBreve": "2026 Ordinaria · Q1",
        "suggerimento": "Il centro $O$ sta sulla diagonale $AC$ e il bordo passa per $A$: quindi $OA$ è il raggio $\\frac{2}{3}$. I triangoli $AOE$ e $AOF$ sono isosceli con angoli alla base di $45^\\circ$: $E$, $O$, $F$ sono allineati! L'area coperta è triangolo $AEF$ + semicerchio.",
        "testoHtml": r"""
<p>Cecilia mostra a Nicolò una variante del gioco «Cover the spot»: disegna su un foglio un quadrato $ABCD$ di lato $\sqrt{2}\text{ dm}$ e poi ritaglia tre cartoncini circolari di raggio $\frac{2}{3}\text{ dm}$. Lo scopo del gioco è quello di coprire, con i tre cerchi, la maggior parte possibile del quadrato. Cecilia posiziona inizialmente un cartoncino in modo che il centro sia sulla diagonale $AC$ del quadrato e il bordo passi per $A$. Prima di posizionare il secondo cartoncino, afferma che ha già coperto più della metà del quadrato, mentre Nicolò dice che non è così.</p>
<p>Chi ha ragione? Motivare la risposta.</p>
""",
        "soluzioneHtml": r"""
<p>Il quadrato $ABCD$ di lato $\sqrt{2}\text{ dm}$ ha area</p>
<p>$$A_Q=AB^{2}=\left(\sqrt{2}\right)^{2}=2\text{ dm}^{2}$$</p>
<p>e la sua diagonale misura $AC=\sqrt{2}\cdot\sqrt{2}=2\text{ dm}$.</p>
<p>Sia $O$ il centro del cartoncino circolare: poiché $O$ sta su $AC$ e il bordo passa per $A$, il raggio è $OA=\frac{2}{3}\text{ dm}$.</p>
<p>Chiamiamo $E$ e $F$ i punti di intersezione della circonferenza con i lati $AB$ e $AD$: $OE=OF=OA=\frac{2}{3}\text{ dm}$ (raggi).</p>
<p>I triangoli $AOE$ e $AOF$ sono isosceli; poiché $\widehat{OAE}=\widehat{OAF}=\frac{\pi}{4}$ (la diagonale forma $45^\circ$ con i lati), anche gli angoli alla base sono $\frac{\pi}{4}$ e pertanto</p>
<p>$$\widehat{AOE}=\widehat{AOF}=\pi-2\cdot\frac{\pi}{4}=\frac{\pi}{2}.$$</p>
<p>Ne segue che $\widehat{EOF}=\frac{\pi}{2}+\frac{\pi}{2}=\pi$: $E$, $O$, $F$ sono allineati ed $EF$ è un diametro.</p>
<p>Il cateto del triangolo rettangolo isoscele $AEF$ misura</p>
<p>$$AE=AO\sqrt{2}=\frac{2}{3}\sqrt{2}=\frac{2\sqrt{2}}{3}\text{ dm},$$</p>
<p>quindi</p>
<p>$$A_1=\text{area}(AEF)=\frac{1}{2}\,AE^{2}=\frac{1}{2}\cdot\frac{8}{9}=\frac{4}{9}\text{ dm}^{2}.$$</p>
<p>Il semicerchio ha area</p>
<p>$$A_2=\frac{1}{2}\pi\,OA^{2}=\frac{1}{2}\pi\left(\frac{2}{3}\right)^{2}=\frac{2\pi}{9}\text{ dm}^{2}.$$</p>
<p>L'area coperta dal cartoncino è quindi</p>
<p>$$A_C=A_1+A_2=\frac{4+2\pi}{9}\text{ dm}^{2}\approx 1{,}14\text{ dm}^{2}.$$</p>
<p>Confrontandola con la metà del quadrato ($1\text{ dm}^2$):</p>
<p>$$\frac{A_C}{A_Q}=\frac{\frac{4+2\pi}{9}}{2}=\frac{4+2\pi}{18}\approx 0{,}57>\frac{1}{2}$$</p>
<p>(equivalentemente $4+2\pi>9$, cioè $2\pi>5$).</p>
<p>Ha ragione <strong>Cecilia</strong>: il primo cartoncino copre più della metà del quadrato.</p>
""",
    },
    {
        "id": "2026-ord-q3",
        "anno": 2026,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q3",
        "etichetta": "Quesito 3",
        "argomento": "Logaritmi ed esponenziali",
        "argomentoKey": "funzioni",
        "categoria": "Funzioni e limiti",
        "fonte": "Esame di Stato 2026 · Sessione Ordinaria · Quesito 3",
        "fonteBreve": "2026 Ordinaria · Q3",
        "suggerimento": "Dalla definizione di magnitudo ricava $\\frac{A}{A_0}=10^{M}$; poi $\\frac{A_1}{A_2}=10^{0{,}5}=\\sqrt{10}$. Per l'energia usa $\\frac{E_1}{E_2}=10^{\\log_{10}(E_1/E_0)-\\log_{10}(E_2/E_0)}$ e calcola la variazione percentuale.",
        "testoHtml": r"""
<p>Nel 1976, 50 anni fa, due scosse di terremoto, a maggio e a settembre, di magnitudo $M_1=6{,}5$ e $M_2=6{,}0$ della scala Richter, colpirono un vasto territorio a nord di Udine.</p>
<p>La magnitudo $M$ di un terremoto, secondo la scala Richter, è data da $M=\log_{10}\left(\frac{A}{A_0}\right)$, dove $A$ rappresenta il massimo delle ampiezze registrate da un sismografo e $A_0$ è un'ampiezza di riferimento.</p>
<p>Si determini il rapporto $\frac{A_1}{A_2}$ tra le ampiezze prodotte dai due eventi sismici friulani.</p>
<p>Dalla legge empirica di Gutenberg-Richter $\log_{10}\frac{E}{E_0}=1{,}5M+4{,}8$, dove $E$ è l'energia liberata dal terremoto ed $E_0$ un'energia di riferimento, si determini la variazione percentuale dell'energia liberata tra il primo e il secondo terremoto.</p>
""",
        "soluzioneHtml": r"""
<p>Dalla definizione di magnitudo:</p>
<p>$$M=\log_{10}\frac{A}{A_0}\;\Longrightarrow\;\frac{A}{A_0}=10^{M}.$$</p>
<p>Quindi</p>
<p>$$\frac{A_1}{A_0}=10^{6{,}5},\qquad \frac{A_2}{A_0}=10^{6{,}0}$$</p>
<p>e il rapporto tra le ampiezze è</p>
<p>$$\frac{A_1}{A_2}=\frac{A_0\cdot 10^{6{,}5}}{A_0\cdot 10^{6{,}0}}=10^{0{,}5}=\sqrt{10}\approx 3{,}16.$$</p>
<p>Per l'energia, dalla legge di Gutenberg-Richter:</p>
<p>$$\log_{10}\frac{E_1}{E_0}=1{,}5\cdot 6{,}5+4{,}8=14{,}55\;\Longrightarrow\;\frac{E_1}{E_0}=10^{14{,}55},$$</p>
<p>$$\log_{10}\frac{E_2}{E_0}=1{,}5\cdot 6{,}0+4{,}8=13{,}8\;\Longrightarrow\;\frac{E_2}{E_0}=10^{13{,}8}.$$</p>
<p>La variazione percentuale tra il primo e il secondo terremoto è</p>
<p>$$\frac{E_2-E_1}{E_1}\cdot 100=\left(\frac{E_2}{E_1}-1\right)\cdot 100.$$</p>
<p>Poiché</p>
<p>$$\frac{E_2}{E_1}=\frac{10^{13{,}8}}{10^{14{,}55}}=10^{-0{,}75}=\frac{1}{10^{3/4}}=\frac{1}{\sqrt[4]{1000}}\approx 0{,}178,$$</p>
<p>si ha</p>
<p>$$\left(\frac{E_2}{E_1}-1\right)\cdot 100\approx(0{,}178-1)\cdot 100\approx -82{,}2\%.$$</p>
<p>Il secondo terremoto ha liberato circa l'$82{,}2\%$ di energia in meno rispetto al primo.</p>
""",
    },
    {
        "id": "2026-ord-q5",
        "anno": 2026,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q5",
        "etichetta": "Quesito 5",
        "argomento": "Logaritmi, asintoti e tangenti",
        "argomentoKey": "derivate",
        "categoria": "Derivate e studio di funzione",
        "fonte": "Esame di Stato 2026 · Sessione Ordinaria · Quesito 5",
        "fonteBreve": "2026 Ordinaria · Q5",
        "suggerimento": "Riscrivi $h\\ln(x^{2}+k)^{5}=5h\\ln(x^{2}+k)$: è pari. Per avere asintoti verticali in $x=\\pm\\sqrt{3}$ serve $x^{2}+k>0$ con bordo in $\\pm\\sqrt{3}$, cioè $k=-3$. Le intersezioni con l'asse $x$ danno $x=\\pm 2$; scrivi le due tangenti e intersecale in $C$.",
        "testoHtml": r"""
<p>Determinare i valori dei parametri reali $h$, $k$, con $h\ne 0$, in modo che la curva di equazione</p>
<p>$$y=h\ln\left(x^{2}+k\right)^{5}$$</p>
<p>abbia le rette $x=-\sqrt{3}$ e $x=\sqrt{3}$ come asintoti verticali e le rette tangenti nei punti $A$ e $B$ di intersezione con l'asse delle ascisse si incontrino in $C(0;-4)$.</p>
""",
        "soluzioneHtml": r"""
<p>L'equazione si può riscrivere come</p>
<p>$$f(x)=h\ln\left(x^{2}+k\right)^{5}=5h\ln\left(x^{2}+k\right).$$</p>
<p>La funzione è pari: $f(-x)=f(x)$, quindi il grafico è simmetrico rispetto all'asse $y$.</p>
<p><strong>Dominio e asintoti verticali.</strong> Il dominio è dato da $x^{2}+k>0$:</p>
<ul>
  <li>se $k>0$: $x^{2}+k>0$ per ogni $x$, dominio $\mathbb{R}$;</li>
  <li>se $k=0$: dominio $\mathbb{R}\setminus\{0\}$;</li>
  <li>se $k<0$: dominio $\left]-\infty;-\sqrt{-k}\right[\cup\left]\sqrt{-k};+\infty\right[$.</li>
</ul>
<p>Gli asintoti verticali possono trovarsi solo agli estremi del dominio. Poiché $x=\pm\sqrt{3}$ devono essere asintoti, occorre $k<0$ e $\sqrt{-k}=\sqrt{3}$, cioè $-k=3$ e quindi</p>
<p>$$k=-3.$$</p>
<p>Infatti $f(x)=5h\ln(x^{2}-3)$ e, per $x\to\pm\sqrt{3}$, $\ln(x^{2}-3)\to-\infty$: le rette $x=-\sqrt{3}$ e $x=\sqrt{3}$ sono asintoti verticali.</p>
<p><strong>Punti di intersezione con l'asse $x$.</strong> Poniamo $f(x)=0$: poiché $h\ne 0$,</p>
<p>$$\ln(x^{2}-3)=0\;\Longrightarrow\;x^{2}-3=1\;\Longrightarrow\;x^{2}=4\;\Longrightarrow\;x=\pm 2,$$</p>
<p>quindi $A(-2;0)$ e $B(2;0)$.</p>
<p><strong>Tangenti in $A$ e $B$.</strong> La derivata è</p>
<p>$$f'(x)=5h\cdot\frac{1}{x^{2}-3}\cdot 2x=\frac{10h\,x}{x^{2}-3}.$$</p>
<p>In $A$: $f'(-2)=\dfrac{10h(-2)}{4-3}=-20h$, quindi la tangente è</p>
<p>$$t_A:\ y=-20h(x+2)=-20hx-40h.$$</p>
<p>Per la simmetria rispetto all'asse $y$, la tangente in $B$ è</p>
<p>$$t_B:\ y=20h(x-2)=20hx-40h.$$</p>
<p>Il punto di incontro $C$ si trova mettendo a sistema $t_A$ e $t_B$:</p>
<p>$$-20hx-40h=20hx-40h\;\Longrightarrow\;40hx=0\;\Longrightarrow\;x=0,\qquad y=-40h.$$</p>
<p>Poiché $C$ deve essere $(0;-4)$:</p>
<p>$$-40h=-4\;\Longrightarrow\;h=\frac{1}{10}.$$</p>
<p>I valori richiesti sono quindi $h=\dfrac{1}{10}$ e $k=-3$.</p>
""",
    },
    {
        "id": "2026-ord-q6",
        "anno": 2026,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q6",
        "etichetta": "Quesito 6",
        "argomento": "Polinomi e asintoti",
        "argomentoKey": "algebra",
        "categoria": "Algebra",
        "fonte": "Esame di Stato 2026 · Sessione Ordinaria · Quesito 6",
        "fonteBreve": "2026 Ordinaria · Q6",
        "suggerimento": "Se $f$ ha un asintoto obliquo, $p$ ha grado $2$: scrivi $f(x)=3x-2+\\frac{r}{2x+1}$ con $r$ costante e imponi il passaggio per $P(1;0)$ per trovare $r$.",
        "testoHtml": r"""
<p>Determinare l'espressione del polinomio $p(x)$ tale che il grafico della funzione</p>
<p>$$f(x)=\frac{p(x)}{2x+1}$$</p>
<p>passi per il punto $P(1;0)$ e abbia per asintoto obliquo la retta di equazione $y=3x-2$.</p>
""",
        "soluzioneHtml": r"""
<p>Poiché $f(x)=\dfrac{p(x)}{2x+1}$ è un rapporto tra polinomi e ha un asintoto obliquo, il grado di $p(x)$ deve superare di $1$ il grado del denominatore: $p$ ha grado $2$ e possiamo scrivere</p>
<p>$$f(x)=\frac{p(x)}{2x+1}=a(x)+\frac{r(x)}{2x+1},$$</p>
<p>dove $a(x)$ è l'equazione dell'asintoto obliquo, $a(x)=3x-2$, e $r(x)$ è un polinomio di grado minore di quello di $2x+1$, cioè una costante $r$:</p>
<p>$$f(x)=3x-2+\frac{r}{2x+1}.$$</p>
<p>Imponiamo il passaggio per $P(1;0)$:</p>
<p>$$0=3\cdot 1-2+\frac{r}{2\cdot 1+1}=1+\frac{r}{3}\;\Longrightarrow\;r=-3.$$</p>
<p>Quindi</p>
<p>$$f(x)=3x-2-\frac{3}{2x+1}=\frac{(3x-2)(2x+1)-3}{2x+1}=\frac{6x^{2}+3x-4x-2-3}{2x+1}=\frac{6x^{2}-x-5}{2x+1}.$$</p>
<p>Il polinomio cercato è</p>
<p>$$p(x)=6x^{2}-x-5.$$</p>
""",
    },
    {
        "id": "2026-ord-q7",
        "anno": 2026,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q7",
        "etichetta": "Quesito 7",
        "argomento": "Probabilità e carte",
        "argomentoKey": "probabilita",
        "categoria": "Probabilità, combinatorio e statistica",
        "fonte": "Esame di Stato 2026 · Sessione Ordinaria · Quesito 7",
        "fonteBreve": "2026 Ordinaria · Q7",
        "suggerimento": "Per il punto a) conta le terne di coppe su tutte le terne possibili: $\\binom{10}{3}/\\binom{40}{3}$. Per il punto b) fissa i tre assi e scegli le altre 7 carte tra le 37 rimanenti: $\\binom{37}{7}/\\binom{40}{10}$.",
        "testoHtml": r"""
<p>Giuseppe, Lorenzo, Massimo e Vincenzo sono impegnati in una partita di scopone. All'inizio del gioco, a ciascun giocatore vengono casualmente distribuite $10$ carte di un mazzo da $40$ (diviso in $4$ semi: bastoni, coppe, denari e spade).</p>
<ol type="a">
  <li>Determinare la probabilità che le prime $3$ carte distribuite a Massimo siano tutte e $3$ di coppe.</li>
  <li>Determinare la probabilità che, tra le $10$ carte distribuite a Lorenzo, siano presenti i $3$ assi di bastoni, spade e denari.</li>
</ol>
""",
        "soluzioneHtml": r"""
<p>Le carte di un mazzo da $40$ si dividono in $10$ carte per seme.</p>
<p><strong>a.</strong> Le possibili terne di carte (non ordinate) sono $\binom{40}{3}$, mentre le terne di coppe sono $\binom{10}{3}$: la probabilità che le prime tre carte distribuite a Massimo siano tutte di coppe è</p>
<p>$$P_a=\frac{\binom{10}{3}}{\binom{40}{3}}=\frac{\frac{10!}{3!\,7!}}{\frac{40!}{3!\,37!}}=\frac{10\cdot 9\cdot 8}{40\cdot 39\cdot 38}=\frac{3}{247}\approx 1{,}21\%.$$</p>
<p><strong>b.</strong> I tre assi richiesti (bastoni, spade, denari) sono fissati: si tratta di scegliere le altre $7$ carte tra le $37$ rimanenti. Le mani possibili di Lorenzo sono $\binom{40}{10}$, quindi</p>
<p>$$P_b=\frac{\binom{37}{7}}{\binom{40}{10}}=\frac{\frac{37!}{7!\,30!}}{\frac{40!}{10!\,30!}}=\frac{10\cdot 9\cdot 8}{40\cdot 39\cdot 38}=\frac{3}{247}\approx 1{,}21\%.$$</p>
<p>Curiosamente, le due probabilità sono uguali!</p>
""",
    },
    {
        "id": "2026-ord-q8",
        "anno": 2026,
        "sessione": "Ordinaria",
        "tipo": "Quesito",
        "numero": "Q8",
        "etichetta": "Quesito 8",
        "argomento": "Calcolo combinatorio",
        "argomentoKey": "combinatorio",
        "categoria": "Probabilità, combinatorio e statistica",
        "fonte": "Esame di Stato 2026 · Sessione Ordinaria · Quesito 8",
        "fonteBreve": "2026 Ordinaria · Q8",
        "suggerimento": "I gironi sono distinguibili: le squadre di 2ª fascia si assegnano in $4!$ modi. Per la 3ª fascia scegli 2 squadre per il girone A, poi 2 per B, poi 2 per C: $\\binom{8}{2}\\binom{6}{2}\\binom{4}{2}\\binom{2}{2}$. Moltiplica i due risultati.",
        "testoHtml": r"""
<p>A un torneo internazionale di pallavolo partecipano $16$ squadre, che devono essere suddivise in $4$ gironi (indicati con le lettere A, B, C, D) di $4$ squadre ciascuno.</p>
<p>Le $16$ squadre partecipanti sono inizialmente ripartite in $3$ fasce, in base all'attuale ranking: $4$ squadre di 1ª fascia, $4$ di 2ª fascia e $8$ di 3ª fascia. Le $4$ squadre di 1ª fascia vengono inserite, rispettivamente, nei gironi A, B, C, D, secondo l'ordine di ranking (senza alcun sorteggio). Le altre squadre di ogni girone vengono invece sorteggiate, in modo che in ciascuno di essi vi siano una squadra di 2ª fascia e due squadre di 3ª fascia.</p>
<p>Quante sono, complessivamente, le possibili composizioni dei gironi A, B, C, D?</p>
""",
        "soluzioneHtml": r"""
<p>L'assegnazione delle squadre di 1ª fascia è fissata (1-A, 2-B, 3-C, 4-D), quindi i gironi sono distinguibili tra loro.</p>
<p><strong>2ª fascia:</strong> le $4$ squadre vanno assegnate una per girone: sono le permutazioni di $4$ oggetti distinti nei $4$ gironi,</p>
<p>$$P_4=4!=24.$$</p>
<p><strong>3ª fascia:</strong> le $8$ squadre vanno divise in $4$ gironi, $2$ per girone. I modi sono</p>
<p>$$C_{8,2}\cdot C_{6,2}\cdot C_{4,2}\cdot C_{2,2}=\binom{8}{2}\binom{6}{2}\binom{4}{2}\binom{2}{2}=28\cdot 15\cdot 6\cdot 1=2520.$$</p>
<p>(Equivalentemente: le permutazioni di $A,A,B,B,C,C,D,D$, cioè $\frac{8!}{2!\,2!\,2!\,2!}=2520$.)</p>
<p>Il numero complessivo di composizioni possibili dei gironi è</p>
<p>$$24\cdot 2520=60\,480.$$</p>
""",
    },
]
