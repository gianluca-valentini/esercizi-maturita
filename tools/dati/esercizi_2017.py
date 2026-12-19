# -*- coding: utf-8 -*-
"""Esercizi 2017 — Esame di Stato, Liceo Scientifico (seconda prova di Matematica).

Inclusi: geometria (volumi), funzioni/limiti, derivate, probabilità e combinatorio.
Esclusi: integrali, aree, volumi con integrali, equazioni differenziali, geometria analitica nello spazio.
"""

def _x(eid, sess, num, etich, arg, key, cat, sugg, testo, sol, breve=None, tipo="Quesito"):
    return {
        "id": eid, "anno": 2017, "sessione": sess, "tipo": tipo, "numero": num,
        "etichetta": etich, "argomento": arg, "argomentoKey": key, "categoria": cat,
        "fonte": f"Esame di Stato 2017 · Sessione {sess} · {etich}",
        "fonteBreve": breve or f"2017 {sess} · {num}",
        "suggerimento": sugg, "testoHtml": testo, "soluzioneHtml": sol,
    }

ESERCIZI = [
    # ----------------------------- ORDINARIA ----------------------------- #
    _x("2017-ord-q2", "Ordinaria", "Q2", "Quesito 2",
       "Volumi: cilindro e semisfera", "geometria", "Geometria euclidea",
       "Cilindro inscritto nella semisfera di raggio $R$: se l'altezza è $h$, il raggio è $r=\\sqrt{R^{2}-h^{2}}$ (Pitagora)! Studia il rapporto $f(h)=\\frac{V_{torta}}{V_{cupola}}$ e trovarne il massimo.",
       r"""
<p>Una torta di forma cilindrica è collocata sotto una cupola di plastica di forma semisferica. Dimostrare che la torta occupa meno dei $\frac{3}{5}$ del volume della semisfera.</p>
""",
       r"""
<p>Sia $R$ il raggio della cupola semisferica. Il volume della cupola è</p>
<p>$$V_{cupola}=\frac{2}{3}\pi R^{3}.$$</p>
<p>Consideriamo la torta cilindrica più grande possibile: la circonferenza della base superiore è tangente alla cupola. Se $h$ è l'altezza della torta e $r$ il raggio di base, il teorema di Pitagora dà</p>
<p>$$r^{2}=R^{2}-h^{2},\qquad 0\le h\le R,$$</p>
<p>quindi</p>
<p>$$V_{torta}=\pi r^{2}h=\pi\left(R^{2}-h^{2}\right)h=\pi\left(R^{2}h-h^{3}\right).$$</p>
<p>Studiamo il rapporto</p>
<p>$$f(h)=\frac{V_{torta}}{V_{cupola}}=\frac{\pi\left(R^{2}h-h^{3}\right)}{\frac{2}{3}\pi R^{3}}=\frac{3}{2}\cdot\frac{R^{2}h-h^{3}}{R^{3}}.$$</p>
<p>$$f'(h)=\frac{3}{2}\cdot\frac{R^{2}-3h^{2}}{R^{3}}=0\;\Longrightarrow\;h=\frac{R}{\sqrt{3}}.$$</p>
<p>$f'$ è positivo per $h<\frac{R}{\sqrt{3}}$ e negativo dopo: è il massimo. Il valore massimo del rapporto è</p>
<p>$$f\!\left(\frac{R}{\sqrt{3}}\right)=\frac{3}{2}\cdot\frac{R^{2}\frac{R}{\sqrt{3}}-\frac{R^{3}}{3\sqrt{3}}}{R^{3}}=\frac{3}{2}\cdot\frac{1}{\sqrt{3}}\left(1-\frac{1}{3}\right)=\frac{1}{\sqrt{3}}.$$</p>
<p>Poiché $\frac{1}{\sqrt{3}}\approx 0{,}577<\frac{3}{5}=0{,}6$, la torta occupa sempre meno dei $\frac{3}{5}$ del volume della semisfera.</p>
"""),
    _x("2017-ord-q3", "Ordinaria", "Q3", "Quesito 3",
       "Limiti e parametri", "funzioni", "Funzioni e limiti",
       "Il numeratore deve tendere a $0$ per $x\\to 0$ (altrimenti il limite sarebbe infinito): $2b=36$. Poi razionalizza (o usa De L'Hôpital) per ricavare $a$.",
       r"""
<p>Sapendo che</p>
<p>$$\lim_{x\to 0}\frac{\sqrt{ax+2b}-6}{x}=1$$</p>
<p>determinare i valori di $a$ e $b$.</p>
""",
       r"""
<p>Poiché il denominatore tende a $0$ e il limite è finito, anche il numeratore deve tendere a $0$:</p>
<p>$$\sqrt{2b}-6=0\;\Longrightarrow\;2b=36\;\Longrightarrow\;b=18.$$</p>
<p>Sostituendo $b=18$ e razionalizzando:</p>
<p>$$\lim_{x\to 0}\frac{\sqrt{ax+36}-6}{x}=\lim_{x\to 0}\frac{(\sqrt{ax+36}-6)(\sqrt{ax+36}+6)}{x\left(\sqrt{ax+36}+6\right)}$$</p>
<p>$$=\lim_{x\to 0}\frac{ax}{x\left(\sqrt{ax+36}+6\right)}=\lim_{x\to 0}\frac{a}{\sqrt{ax+36}+6}=\frac{a}{6+6}=\frac{a}{12}.$$</p>
<p>Imponendo $\frac{a}{12}=1$ si ottiene $a=12$.</p>
<p>I valori cercati sono $a=12$ e $b=18$.</p>
"""),
    _x("2017-ord-q6", "Ordinaria", "Q6", "Quesito 6",
       "Limiti e ordini di infinitesimo", "funzioni", "Funzioni e limiti",
       "Sviluppa $\\sin x=x-\\frac{x^{3}}{6}+o(x^{3})$: il numeratore è infinitesimo di ordine 3, quindi $a=3$ e il limite vale $-\\frac{1}{6}$.",
       r"""
<p>Determinare il numero reale $a$ in modo che il valore di</p>
<p>$$\lim_{x\to 0}\frac{\sin x-x}{x^{a}}$$</p>
<p>sia un numero reale non nullo.</p>
""",
       r"""
<p>Usando lo sviluppo (o la formula di Taylor con resto di Peano) $\sin x=x-\frac{x^{3}}{6}+o(x^{3})$:</p>
<p>$$\sin x-x=-\frac{x^{3}}{6}+o(x^{3}),$$</p>
<p>quindi</p>
<p>$$\frac{\sin x-x}{x^{a}}=\frac{-\frac{x^{3}}{6}+o(x^{3})}{x^{a}}.$$</p>
<p>Il limite è finito e non nullo solo per $a=3$, e vale</p>
<p>$$\lim_{x\to 0}\frac{\sin x-x}{x^{3}}=-\frac{1}{6}.$$</p>
<p>Per $a<3$ il limite è $0$; per $a>3$ il limite è $\pm\infty$.</p>
<p>Dunque $a=3$.</p>
"""),
    _x("2017-ord-q8", "Ordinaria", "Q8", "Quesito 8",
       "Probabilità: dado truccato", "probabilita", "Probabilità, combinatorio e statistica",
       "Se ogni faccia diversa da 3 ha probabilità $q$, la faccia 3 ha probabilità $2q$ e $11q+2q=1$, quindi $q=\\frac{1}{13}$, $p=\\frac{2}{13}$. Poi usa il complementare: $1-P(0)-P(1)$ con $X\\sim\\operatorname{Bin}(5,\\frac{2}{13})$.",
       r"""
<p>Un dado ha la forma di un dodecaedro regolare con le facce numerate da $1$ a $12$. Il dado è truccato in modo che la faccia contrassegnata dal numero $3$ si presenti con una probabilità $p$ doppia rispetto a ciascun'altra faccia. Determinare il valore di $p$ in percentuale e calcolare la probabilità che in $5$ lanci del dado la faccia $3$ esca almeno $2$ volte.</p>
""",
       r"""
<p>Indichiamo con $q$ la probabilità di ciascuna delle $11$ facce diverse da $3$. La faccia $3$ ha probabilità $p=2q$. Poiché la somma delle probabilità è $1$:</p>
<p>$$11q+2q=1\;\Longrightarrow\;q=\frac{1}{13},\qquad p=\frac{2}{13}\approx 0{,}1538=15{,}38\%.$$</p>
<p>Sia $X$ il numero di uscite della faccia $3$ in $5$ lanci: $X\sim\operatorname{Bin}\!\left(5,\frac{2}{13}\right)$. Conviene usare il complementare:</p>
<p>$$P(X\ge 2)=1-P(X=0)-P(X=1)=1-\left(\frac{11}{13}\right)^{5}-5\left(\frac{11}{13}\right)^{4}\frac{2}{13}$$</p>
<p>$$\approx 1-0{,}4337-0{,}3944=0{,}1719\approx 17{,}2\%.$$</p>
"""),
    _x("2017-ord-q9", "Ordinaria", "Q9", "Quesito 9",
       "Funzioni e unicità dello zero", "funzioni", "Funzioni e limiti",
       "Studia $f(x)=\\arctan x+x^{3}+e^{x}$: è somma di funzioni strettamente crescenti (continua e iniettiva) e ha limiti $-\\infty$ e $+\\infty$ agli estremi: quindi biettiva.",
       r"""
<p>Dimostrare che l'equazione</p>
<p>$$\arctan x+x^{3}+e^{x}=0$$</p>
<p>ha una e una sola soluzione reale.</p>
""",
       r"""
<p>Consideriamo $f(x)=\arctan x+x^{3}+e^{x}$: è continua su $\mathbb{R}$ e somma di tre funzioni strettamente crescenti, dunque è strettamente crescente (quindi iniettiva).</p>
<p>Ai limiti:</p>
<p>$$\lim_{x\to -\infty}f(x)=-\frac{\pi}{2}-\infty+0=-\infty,\qquad \lim_{x\to +\infty}f(x)=\frac{\pi}{2}+\infty+\infty=+\infty.$$</p>
<p>Per il teorema dei valori intermedi (o degli zeri), essendoci un cambio di segno, esiste almeno una soluzione; la stretta monotonia garantisce che la soluzione è unica.</p>
"""),
    _x("2017-ord-q10", "Ordinaria", "Q10", "Quesito 10",
       "Derivate e teorema di Rolle", "derivate", "Derivate e studio di funzione",
       "Togli il modulo: $|4-x^{2}|=4-x^{2}$ per $|x|\\le 2$, $x^{2}-4$ fuori. In $x=\\pm 2$ ci sono punti angolosi: Rolle non si applica. Trova gli zeri di $f'$ nei tratti.",
       r"""
<p>Data la funzione $f(x)=\left|4-x^{2}\right|$, verificare che essa non soddisfa tutte le ipotesi del teorema di Rolle nell'intervallo $[-3;3]$ e che comunque esiste almeno un punto dell'intervallo $[-3;3]$ in cui la derivata prima di $f(x)$ si annulla. Questo esempio contraddice il teorema di Rolle? Motivare la risposta in maniera esauriente.</p>
""",
       r"""
<p>Togliamo il modulo:</p>
<p>$$f(x)=\begin{cases}4-x^{2} & -2\le x\le 2\\ x^{2}-4 & x<-2\ \text{oppure}\ x>2.\end{cases}$$</p>
<p>La funzione è continua su $[-3;3]$ (i due tratti si raccordano in $x=\pm 2$). Però non è derivabile in $x=\pm 2$: le derivate laterali valgono</p>
<p>$$f'_{-}(2)=\lim_{x\to 2^{-}}(-2x)=-4,\qquad f'_{+}(2)=\lim_{x\to 2^{+}}(2x)=4,$$</p>
<p>diverse tra loro (punti angolosi). L'ipotesi di derivabilità su $]-3;3[$ del teorema di Rolle non è quindi soddisfatta.</p>
<p>Troviamo comunque gli zeri di $f'$: per $-2<x<2$ si ha $f'(x)=-2x$, che si annulla in $x=0$; per $|x|>2$ si ha $f'(x)=2x$, che non si annulla. Inoltre $f(-3)=5=f(3)$.</p>
<p>Dunque esiste $x=0\in(-3;3)$ con $f'(0)=0$, ma ciò <strong>non contraddice</strong> il teorema di Rolle: il teorema afferma che <em>se</em> valgono le ipotesi (continuità su $[a;b]$, derivabilità su $]a;b[$ ed $f(a)=f(b)$) <em>allora</em> esiste un punto a derivata nulla. Qui manca l'ipotesi di derivabilità, quindi non si può concludere nulla; il teorema non è un «se e solo se».</p>
"""),
    # ----------------------------- SUPPLETIVA ----------------------------- #
    _x("2017-sup-q4", "Suppletiva", "Q4", "Quesito 4",
       "Funzione omografica, Lagrange e Rolle", "derivate", "Derivate e studio di funzione",
       "Il grafico è $f(x)=\\left|\\frac{3-2x}{x-3}\\right|$: ha un punto angoloso in $x=\\frac{3}{2}$ e un asintoto in $x=3$. In $[0;2]$ Lagrange non si applica (punto angoloso); in $[4;6]$ sì: risolvi $f'(c)=\\frac{f(6)-f(4)}{6-4}$. Per Rolle, ogni intervallo con $f(a)=f(b)$ contiene il punto angoloso o l'asintoto.",
       r"""
<p>Rappresentare il grafico della funzione</p>
<p>$$f(x)=\left|\frac{3-2x}{x-3}\right|.$$</p>
<p>Verificare se negli intervalli $[0;2]$ e $[4;6]$ valgono le ipotesi del teorema di Lagrange e, in caso affermativo, trovare i punti la cui esistenza è prevista dal teorema di Lagrange. Esiste un intervallo $[a;b]$ in cui si possa applicare il teorema di Rolle? Giustificare la risposta.</p>
""",
       r"""
<p>La funzione si ottiene prendendo il valore assoluto dell'iperbole $h(x)=\frac{3-2x}{x-3}=-2-\frac{3}{x-3}$, con asintoti $x=3$ e $y=-2$ e zero in $x=\frac{3}{2}$. Dove $h<0$ (per $x<\frac{3}{2}$ e $x>3$) il grafico viene ribaltato sopra l'asse $x$; in $x=\frac{3}{2}$ c'è un punto angoloso, in $x=3$ un asintoto verticale.</p>
<p><strong>Intervallo $[0;2]$:</strong> $f$ è continua ma non è derivabile in $x=\frac{3}{2}\in\,]0;2[$ (punto angoloso): il teorema di Lagrange <em>non</em> si applica.</p>
<p><strong>Intervallo $[4;6]$:</strong> qui $x>3$, quindi</p>
<p>$$f(x)=\frac{2x-3}{x-3},\qquad f'(x)=\frac{2(x-3)-(2x-3)}{(x-3)^{2}}=-\frac{3}{(x-3)^{2}}.$$</p>
<p>$f$ è continua su $[4;6]$ e derivabile su $]4;6[$: Lagrange si applica. Deve esistere $c\in\,]4;6[$ con</p>
<p>$$f'(c)=\frac{f(6)-f(4)}{6-4}=\frac{\frac{9}{3}-\frac{5}{1}}{2}=\frac{3-5}{2}=-1.$$</p>
<p>Quindi</p>
<p>$$-\frac{3}{(c-3)^{2}}=-1\;\Longrightarrow\;(c-3)^{2}=3\;\Longrightarrow\;c=3\pm\sqrt{3}.$$</p>
<p>L'unico valore in $]4;6[$ è $c=3+\sqrt{3}\approx 4{,}73$.</p>
<p><strong>Teorema di Rolle:</strong> non esiste alcun intervallo $[a;b]$ in cui valgano tutte le ipotesi. Infatti, perché sia $f(a)=f(b)$, l'intervallo deve contenere il punto angoloso $x=\frac{3}{2}$ (dove $f$ non è derivabile) oppure l'asintoto $x=3$ (dove $f$ non è continua). In entrambi i casi manca una ipotesi.</p>
"""),
    _x("2017-sup-q5", "Suppletiva", "Q5", "Quesito 5",
       "Derivate di ordine superiore", "derivate", "Derivate e studio di funzione",
       "Le derivate di $\\sin x$ e $\\cos x$ si ripetono ogni 4. Dividi $2017$ per $4$: $2017=4\\cdot 504+1$, quindi $f^{(2017)}=f'$.",
       r"""
<p>Sia $f(x)=\sin x+\cos x$. Determinare $f^{(2017)}(x)$, esplicitando, in modo chiaro ed esauriente, il procedimento seguito.</p>
""",
       r"""
<p>Le derivate di $\sin x$ e $\cos x$ si ripetono con periodo $4$:</p>
<p>$$(\sin x)'=\cos x,\quad (\sin x)''=-\sin x,\quad (\sin x)'''=-\cos x,\quad (\sin x)^{(4)}=\sin x,$$</p>
<p>e analogamente per $\cos x$. Quindi per ogni $n$: $f^{(n+4)}(x)=f^{(n)}(x)$.</p>
<p>Poiché $2017=4\cdot 504+1$, si ha</p>
<p>$$f^{(2017)}(x)=f'(x)=\cos x-\sin x.$$</p>
"""),
    _x("2017-sup-q7", "Suppletiva", "Q7", "Quesito 7",
       "Probabilità: dado e punteggi", "probabilita", "Probabilità, combinatorio e statistica",
       "Ogni lancio: Alberto fa 1 punto con probabilità $\\frac{4}{6}=\\frac23$, Barbara ne fa 2 con probabilità $\\frac{2}{6}=\\frac13$. Usa i complementari: Alberto fa 0 punti se Barbara vince 3 lanci di fila, e viceversa. Per il 4-4 servono 6 lanci con 4 vittorie di Alberto: binomiale.",
       r"""
<p>Alberto e Barbara giocano lanciando un dado. Quando esce $1$, $2$, $3$ o $4$ Alberto fa $1$ punto, quando esce $5$ o $6$ Barbara fa $2$ punti. Vince chi arriva per primo a $6$ punti. Qual è la probabilità che entrambi realizzino almeno $1$ punto nel corso della partita? Qual è la probabilità che, in un certo momento della partita, il punteggio sia di $4$ a $4$?</p>
""",
       r"""
<p>In ogni lancio Alberto fa $1$ punto con probabilità $\frac{4}{6}=\frac{2}{3}$; Barbara fa $2$ punti con probabilità $\frac{2}{6}=\frac{1}{3}$.</p>
<p><strong>Entrambi realizzano almeno 1 punto:</strong> passiamo al complementare. Alberto fa $0$ punti solo se Barbara vince $3$ lanci consecutivi ($2+2+2=6$): probabilità $\left(\frac{1}{3}\right)^{3}=\frac{1}{27}$. Barbara fa $0$ punti solo se Alberto vince $6$ lanci consecutivi: probabilità $\left(\frac{2}{3}\right)^{6}=\frac{64}{729}$.</p>
<p>$$P=1-\frac{1}{27}-\frac{64}{729}=1-\frac{27+64}{729}=\frac{638}{729}\approx 0{,}875=87{,}5\%.$$</p>
<p><strong>Punteggio 4 a 4:</strong> ciò avviene quando, dopo $6$ lanci, Alberto ha vinto esattamente $4$ volte (e Barbara $2$). Per la distribuzione binomiale:</p>
<p>$$p=\binom{6}{4}\left(\frac{2}{3}\right)^{4}\left(\frac{1}{3}\right)^{2}=15\cdot\frac{16}{81}\cdot\frac{1}{9}=\frac{240}{729}=\frac{80}{243}\approx 0{,}329\approx 32{,}9\%.$$</p>
"""),
    _x("2017-sup-q8", "Suppletiva", "Q8", "Quesito 8",
       "Tangenti a una cubica", "derivate", "Derivate e studio di funzione",
       "Per ciascuna retta $y=mx+q$ imposta il sistema $f(x)=mx+q$ e $f'(x)=m$: la soluzione comune dà il punto di tangenza. Verifica se esiste un $x$ che soddisfa entrambe le equazioni.",
       r"""
<p>Stabilire se le rette</p>
<p>$$r:\ y=5x-6,\qquad s:\ y=21x+25$$</p>
<p>sono tangenti alla curva $\gamma$ di equazione $y=x^{3}-2x^{2}+x+1$.</p>
""",
       r"""
<p>Una retta $y=mx+q$ è tangente a $\gamma$ in un punto di ascissa $x$ se</p>
<p>$$\begin{cases}x^{3}-2x^{2}+x+1=mx+q\\ 3x^{2}-4x+1=m.\end{cases}$$</p>
<p><strong>Retta $r$ ($m=5$, $q=-6$):</strong> dalla seconda equazione $3x^{2}-4x+1=5\Rightarrow 3x^{2}-4x-4=0\Rightarrow x=2$ oppure $x=-\frac{2}{3}$. Sostituiamo nella prima:</p>
<p>per $x=2$: $8-8+2+1=3\neq 5\cdot 2-6=4$; per $x=-\frac{2}{3}$: $-\frac{8}{27}-\frac{8}{9}-\frac{2}{3}+1=-\frac{11}{27}\neq 5\left(-\frac{2}{3}\right)-6$. </p>
<p>$r$ <strong>non è tangente</strong>.</p>
<p><strong>Retta $s$ ($m=21$, $q=25$):</strong> $3x^{2}-4x+1=21\Rightarrow 3x^{2}-4x-20=0\Rightarrow x=-2$ oppure $x=\frac{10}{3}$. Sostituiamo nella prima:</p>
<p>per $x=-2$: $-8-8-2+1=-17=21(-2)+25=-17$ ✓;</p>
<p>per $x=\frac{10}{3}$: il valore non coincide con $21\cdot\frac{10}{3}+25$.</p>
<p>$s$ <strong>è tangente</strong> nel punto $\left(-2;-17\right)$.</p>
"""),
    _x("2017-sup-q10", "Suppletiva", "Q10", "Quesito 10",
       "Derivate e polinomi", "derivate", "Derivate e studio di funzione",
       "Cerca $g$ tra i polinomi di grado $5$: $g(x)=ax^{5}+bx^{4}+cx^{3}+dx^{2}+ex+f$. Imponi le sei condizioni in $x=0$ e ricava i coefficienti.",
       r"""
<p>Trovare una funzione $g$, il cui insieme di definizione sia un qualsiasi intervallo contenente $0$, tale che:</p>
<p>$$g(0)=0,\quad g'(0)=0,\quad g''(0)=0,\quad g'''(0)=1,\quad g^{(4)}(0)=1,\quad g^{(5)}(0)=1.$$</p>
""",
       r"""
<p>Cerchiamo $g$ tra i polinomi di grado $5$ (il grado della derivata più alta richiesta):</p>
<p>$$g(x)=ax^{5}+bx^{4}+cx^{3}+dx^{2}+ex+f.$$</p>
<p>Derivando successivamente:</p>
<p>$$g'(x)=5ax^{4}+4bx^{3}+3cx^{2}+2dx+e,$$</p>
<p>$$g''(x)=20ax^{3}+12bx^{2}+6cx+2d,$$</p>
<p>$$g'''(x)=60ax^{2}+24bx+6c,$$</p>
<p>$$g^{(4)}(x)=120ax+24b,\qquad g^{(5)}(x)=120a.$$</p>
<p>Imponendo le condizioni in $x=0$:</p>
<p>$$f=0,\quad e=0,\quad 2d=0\Rightarrow d=0,$$</p>
<p>$$6c=1\Rightarrow c=\frac{1}{6},\qquad 24b=1\Rightarrow b=\frac{1}{24},\qquad 120a=1\Rightarrow a=\frac{1}{120}.$$</p>
<p>La funzione è dunque</p>
<p>$$g(x)=\frac{x^{5}}{120}+\frac{x^{4}}{24}+\frac{x^{3}}{6},$$</p>
<p>definita su tutto $\mathbb{R}$ (e quindi su ogni intervallo contenente $0$).</p>
"""),
    # ---------------------------- STRAORDINARIA ---------------------------- #
    _x("2017-str-q1", "Straordinaria", "Q1", "Quesito 1",
       "Derivata di $\\ln x$ dalla definizione", "derivate", "Derivate e studio di funzione",
       "Scrivi $\\frac{\\ln(x+h)-\\ln x}{h}=\\ln\\left(1+\\frac{h}{x}\\right)^{1/h}$, poi usa il limite notevole $\\lim_{t\\to\\infty}\\left(1+\\frac1t\\right)^{t}=e$ con $t=\\frac{x}{h}$.",
       r"""
<p>Calcolare la derivata della funzione $f(x)=\ln x$, adoperando la definizione di derivata.</p>
""",
       r"""
<p>Per $x>0$, per definizione:</p>
<p>$$f'(x)=\lim_{h\to 0}\frac{\ln(x+h)-\ln x}{h}=\lim_{h\to 0}\frac{1}{h}\ln\frac{x+h}{x}=\lim_{h\to 0}\ln\left(1+\frac{h}{x}\right)^{1/h}.$$</p>
<p>Poniamo $t=\frac{x}{h}$: per $h\to 0$ si ha $t\to\pm\infty$ e $\frac{1}{h}=\frac{t}{x}$, quindi</p>
<p>$$f'(x)=\lim_{t\to\infty}\ln\left(1+\frac{1}{t}\right)^{t/x}=\ln\left[\left(\lim_{t\to\infty}\left(1+\frac{1}{t}\right)^{t}\right)^{1/x}\right]=\ln\left(e^{1/x}\right)=\frac{1}{x}.$$</p>
"""),
    _x("2017-str-q2", "Straordinaria", "Q2", "Quesito 2",
       "Continuità e derivabilità con parametro", "derivate", "Derivate e studio di funzione",
       "Imponi la continuità in $x=2$: $4k-3=2k+1$ dà $k=2$. Poi calcola i limiti di $f'$ da sinistra e da destra in $x=2$: non coincidono.",
       r"""
<p>Data la funzione</p>
<p>$$f(x)=\begin{cases}kx^{2}-2x+1 & \text{per } x<2\\[2pt] x^{2}+(k-1)x-1 & \text{per } x\ge 2\end{cases}$$</p>
<p>determinare, se possibile, $k$ in modo che la funzione $f(x)$ e la sua derivata siano continue in tutto l'insieme di definizione.</p>
""",
       r"""
<p>Su $]-\infty;2[$ e su $]2;+\infty[$ la funzione è polinomiale, quindi continua e derivabile con derivata continua.</p>
<p><strong>Continuità in $x=2$:</strong></p>
<p>$$\lim_{x\to 2^{-}}f(x)=4k-4+1=4k-3,\qquad f(2)=4+2(k-1)-1=2k+1.$$</p>
<p>Imponendo $4k-3=2k+1$: $2k=4\Rightarrow k=2$.</p>
<p>Con $k=2$ la funzione diventa</p>
<p>$$f(x)=\begin{cases}2x^{2}-2x+1 & x<2\\ x^{2}+x-1 & x\ge 2\end{cases}$$</p>
<p>e la derivata</p>
<p>$$f'(x)=\begin{cases}4x-2 & x<2\\ 2x+1 & x>2.\end{cases}$$</p>
<p><strong>Continuità della derivata in $x=2$:</strong></p>
<p>$$\lim_{x\to 2^{-}}f'(x)=8-2=6,\qquad \lim_{x\to 2^{+}}f'(x)=4+1=5.$$</p>
<p>I due limiti sono diversi: la derivata non è continua in $x=2$ (e $f$ non è derivabile in $2$).</p>
<p><strong>Conclusione:</strong> non esiste alcun valore di $k$ che renda $f$ e $f'$ continue su tutto $\mathbb{R}$.</p>
"""),
    _x("2017-str-q4", "Straordinaria", "Q4", "Quesito 4",
       "Probabilità: prove ripetute", "probabilita", "Probabilità, combinatorio e statistica",
       "Prove indipendenti con $p=0{,}28$, $q=0{,}72$. Per 4 successi su 10: $\\binom{10}{4}p^{4}q^{6}$. Per «le prime 4» (e poi 6 insuccessi): $p^{4}q^{6}$ senza coefficiente.",
       r"""
<p>Giovanni tira ripetutamente con l'arco a un bersaglio: la probabilità di colpirlo è del $28\%$ per ciascun tiro. Se Giovanni esegue $10$ tiri, calcolare la probabilità che il bersaglio venga colpito:</p>
<ol type="a">
  <li>$4$ volte;</li>
  <li>le prime $4$ volte.</li>
</ol>
""",
       r"""
<p>I tiri sono prove indipendenti con $p=0{,}28$ e $q=1-p=0{,}72$.</p>
<p><strong>a.</strong> Il numero $X$ di centri in $10$ tiri è binomiale: $X\sim\operatorname{Bin}(10;\,0{,}28)$.</p>
<p>$$P(X=4)=\binom{10}{4}p^{4}q^{6}=210\cdot(0{,}28)^{4}(0{,}72)^{6}\approx 0{,}18\approx 18\%.$$</p>
<p><strong>b.</strong> Qui l'ordine è fissato: i primi $4$ tiri a segno e i successivi $6$ no:</p>
<p>$$P=p^{4}q^{6}=(0{,}28)^{4}(0{,}72)^{6}\approx 0{,}00086\approx 0{,}086\%.$$</p>
"""),
    _x("2017-str-q5", "Straordinaria", "Q5", "Quesito 5",
       "Tangenti e derivata di una cubica", "derivate", "Derivate e studio di funzione",
       "Tangente parallela alla bisettrice $y=x$ significa $f'(x)=1$: imponi $3x^{2}+4x+k=1$ e cerca $k$ per cui l'equazione ha una sola soluzione (discriminante nullo). Poi studia $f'(x)=0$.",
       r"""
<p>Stabilire per quale valore del parametro $k$ il grafico della funzione $f(x)=x^{3}+2x^{2}+kx-4$ ha una sola tangente parallela alla bisettrice del primo e terzo quadrante. Quante tangenti orizzontali ha il grafico della funzione per questo valore del parametro $k$?</p>
""",
       r"""
<p>La tangente è parallela alla bisettrice $y=x$ quando ha coefficiente angolare $1$, cioè quando</p>
<p>$$f'(x)=3x^{2}+4x+k=1\;\Longleftrightarrow\;3x^{2}+4x+k-1=0.$$</p>
<p>Perché ci sia una sola tangente, questa equazione di secondo grado deve avere una sola soluzione reale (discriminante nullo):</p>
<p>$$\Delta=16-12(k-1)=0\;\Longrightarrow\;16-12k+12=0\;\Longrightarrow\;k=\frac{28}{12}=\frac{7}{3}.$$</p>
<p>Con $k=\frac{7}{3}$: $f'(x)=3x^{2}+4x+\frac{7}{3}$. Verifichiamo le tangenti orizzontali ($f'(x)=0$):</p>
<p>$$3x^{2}+4x+\frac{7}{3}=0\;\Longrightarrow\;9x^{2}+12x+7=0,\qquad \Delta=144-252=-108<0.$$</p>
<p>Non ci sono soluzioni reali: il grafico <strong>non ha tangenti orizzontali</strong>.</p>
"""),
    _x("2017-str-q7", "Straordinaria", "Q7", "Quesito 7",
       "Tangenti a $\\ln x-(\\ln x)^{2}$", "derivate", "Derivate e studio di funzione",
       "La tangente in $x=a$ passa per $P(0;1)$ se $1-f(a)=-a\\,f'(a)$. Con $f(a)=\\ln a-(\\ln a)^{2}$ e $f'(a)=\\frac{1-2\\ln a}{a}$ ottieni $(\\ln a)^{2}-3\\ln a+2=0$.",
       r"""
<p>Data la funzione $f(x)=\ln x-(\ln x)^{2}$, dimostrare che esistono due rette $r$ e $s$ tangenti al grafico della funzione in punti di ascissa $x>1$, che passano entrambe per il punto $P(0;1)$ e scrivere le rispettive equazioni.</p>
""",
       r"""
<p>La retta tangente in $x=a>1$ è</p>
<p>$$y-f(a)=f'(a)(x-a).$$</p>
<p>Imponendo il passaggio per $P(0;1)$:</p>
<p>$$1-f(a)=-a\,f'(a).$$</p>
<p>Ora $f(a)=(\ln a)-(\ln a)^{2}$ e $f'(a)=\dfrac{1-2\ln a}{a}$, quindi</p>
<p>$$1-\ln a+(\ln a)^{2}=-(1-2\ln a)\;\Longrightarrow\;(\ln a)^{2}-3\ln a+2=0.$$</p>
<p>Ponendo $z=\ln a$: $z^{2}-3z+2=0\Rightarrow z=1$ oppure $z=2$, da cui $a=e$ oppure $a=e^{2}$ (entrambi $>1$ ✓).</p>
<p>Le due tangenti:</p>
<p>per $a=e$: $f(e)=1-1=0$, $f'(e)=\frac{1-2}{e}=-\frac1e$, quindi $y=-\frac1e(x-e)=-\frac{x}{e}+1$;</p>
<p>per $a=e^{2}$: $f(e^{2})=2-4=-2$, $f'(e^{2})=\frac{1-4}{e^{2}}=-\frac{3}{e^{2}}$, quindi $y+2=-\frac{3}{e^{2}}(x-e^{2})\Rightarrow y=-\frac{3x}{e^{2}}+1$.</p>
<p>Le equazioni sono quindi $y=-\dfrac{x}{e}+1$ e $y=-\dfrac{3x}{e^{2}}+1$.</p>
"""),
    _x("2017-str-q9", "Straordinaria", "Q9", "Quesito 9",
       "Probabilità e moneta truccata", "probabilita", "Probabilità, combinatorio e statistica",
       "Imponi $\\binom{4}{2}p^{2}(1-p)^{2}=\\frac{8}{27}$ e risolvi in $p$ con $0\\le p\\le 1$: $(p(1-p))^{2}=\\frac{4}{81}$.",
       r"""
<p>Sapendo che una moneta è truccata e che la probabilità che esca «testa» in un lancio è pari a $p$, determina i possibili valori che può assumere $p$, sapendo che la probabilità che esca testa esattamente $2$ volte lanciando $4$ volte la moneta è $\frac{8}{27}$.</p>
""",
       r"""
<p>Il numero di teste in $4$ lanci è $X\sim\operatorname{Bin}(4,p)$:</p>
<p>$$P(X=2)=\binom{4}{2}p^{2}(1-p)^{2}=\frac{8}{27}.$$</p>
<p>Poiché $\binom{4}{2}=6$:</p>
<p>$$6\,p^{2}(1-p)^{2}=\frac{8}{27}\;\Longrightarrow\;p^{2}(1-p)^{2}=\frac{8}{162}=\frac{4}{81}.$$</p>
<p>Estraendo la radice (con $0\le p\le 1$):</p>
<p>$$p(1-p)=\frac{2}{9}\qquad(\text{scartiamo }p(1-p)=-\frac29\text{ impossibile}).$$</p>
<p>$$p^{2}-p+\frac{2}{9}=0\;\Longrightarrow\;9p^{2}-9p+2=0\;\Longrightarrow\;p=\frac{9\pm\sqrt{81-72}}{18}=\frac{9\pm 3}{18}.$$</p>
<p>Quindi $p=\frac{12}{18}=\frac{2}{3}$ oppure $p=\frac{6}{18}=\frac{1}{3}$.</p>
<p>I possibili valori sono $p=\dfrac{1}{3}$ e $p=\dfrac{2}{3}$.</p>
"""),
]
