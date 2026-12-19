# Maturità Quest – Seconda Prova

Sito per allenarsi sulla **seconda prova di Matematica del Liceo Scientifico** con gli esercizi degli Esami di Stato **dal 2015 a oggi**.

🌐 **Sito online:** <https://gianluca-valentini.github.io/esercizi-maturita/>

## Cosa fa

- due modalità: **Tutto l'archivio** (estrazione casuale) oppure **allenamento mirato** scegliendo un singolo argomento;
- estrae **a caso** un esercizio tra quelli non ancora affrontati, dopo una breve "roulette" con frasi ironiche;
- mostra **argomento**, **perle di teoria** e **testo dell'esercizio** scritto in LaTeX (MathJax);
- la fonte (anno, sessione, numero) è **nascosta** dietro uno spoiler: cliccandoci sopra compare una frase scherzosa e poi la provenienza;
- un bottone **«Fammi vedere la soluzione»** svela lo svolgimento completo (con una frase ironica: «Che fai, sbirci?») e il link per **scaricare il PDF originale** (testo + svolgimento) da cui è tratto l'esercizio;
- dopo aver visto la soluzione si può **validare** il proprio lavoro (**«Ok, mi è uscito!»** / **«Non mi è uscito, c'è qualche errore»**) e darsi un **voto 0–10**;
- chi salta l'esercizio riceve una **frase motivazionale** e un **suggerimento**; gli esercizi **saltati non contano** nella media né nell'obiettivo dei 7 esercizi;
- durante l'allenamento ruotano **messaggi «spot» simulati** (attività finta e scherzosa: «3 studenti stanno guardando questo esercizio…», «Non sei l'unico ad avere problemi qui…»): sono solo frasi di compagnia, nessun dato reale condiviso;
- il **progresso** (esercizi già visti, esiti, voti, media) è salvato in **cookie** (con fallback su `localStorage`): lo studente ritrova il suo punto quando torna;
- l'obiettivo è affrontare **almeno 7 esercizi** (barra di avanzamento);
- quando finisce tutti gli esercizi — o in qualsiasi momento — si può scaricare il **PDF dei risultati** (jsPDF) con l'eventuale nome dello studente.

## Argomenti

**Inclusi:** algebra; geometria analitica nel piano (retta, parabola, circonferenza, iperbole, trasformazioni); geometria euclidea nel piano e nello spazio; goniometria e trigonometria; funzioni, limiti, continuità, zeri, successioni, esponenziali e logaritmi; derivate, massimi/minimi/flessi, studio di funzione; calcolo combinatorio, probabilità e statistica.

**Esclusi (per ora):** calcolo integrale (integrali, aree, volumi, equazioni differenziali) e geometria analitica nello spazio.

**Sessioni:** Ordinaria, Suppletiva e Straordinaria dell'Esame di Stato, solo Liceo Scientifico (escluse le varianti "scuole italiane all'estero" e "opzione sportiva").

## Stato dell'archivio

- **2015** – 18 esercizi (Ordinaria, Suppletiva, Straordinaria)
- **2016** – 16 esercizi (Ordinaria 4, Suppletiva 5, Straordinaria 7)
- **2017** – 17 esercizi (Ordinaria 6, Suppletiva 5, Straordinaria 6)
- **2018** – 15 esercizi (Ordinaria 6, Suppletiva 3, Straordinaria 6)
- **2019** – 10 esercizi (Ordinaria 4, Suppletiva 3, Straordinaria 3) — solo quesiti di Matematica
- **2020, 2021, 2022** – nessuna seconda prova (esami in regime di pandemia: solo colloquio orale)
- **2023** – 17 esercizi (Ordinaria 7, Suppletiva 5, Straordinaria 5)
- **2024** – 16 esercizi (Ordinaria 6, Suppletiva 5, Straordinaria 5)
- **2025** – 19 esercizi (Ordinaria 6, Suppletiva 6, Straordinaria 7)
- **2026** – 6 esercizi (Ordinaria: Q1, Q3, Q5, Q6, Q7, Q8)

Totale: **134 esercizi** — archivio completo dal 2015 al 2026 (negli anni 2020–2022 la seconda prova non si è svolta).

## Come funziona il progetto

Sito statico purissimo (nessun backend, nessuna build obbligatoria):

| File | Ruolo |
| --- | --- |
| `index.html` | l'applicazione (stile gaming, CSS+JS inline) |
| `esercizi.js` | l'archivio degli esercizi (generato) |
| `tools/dati/esercizi_YYYY.py` | sorgenti degli esercizi in LaTeX (un modulo per anno) |
| `tools/build_esercizi.py` | genera `esercizi.js` dai moduli in `tools/dati/` |
| `prototipo/` | il prototipo HTML originale e il testo dei requisiti |
| `.github/workflows/pages.yml` | deploy automatico su GitHub Pages ad ogni push su `main` |

### Aggiungere esercizi

1. Aggiungi o modifica un modulo in `tools/dati/` (nuove annate **in coda**, mai riordinare: lo stato nei cookie usa l'indice dell'array).
2. Genera il file dati:

   ```bash
   python3 tools/build_esercizi.py
   ```

3. Fai commit e push su `main`: GitHub Actions pubblica il sito aggiornato.

## Fonti

- Testi degli esercizi: **Esami di Stato** (Ministero dell'Istruzione e del Merito) — Liceo Scientifico, seconda prova di Matematica.
- Svolgimenti: rielaborati e riscritti in LaTeX per questo progetto.

## Licenza

Codice e contenuti sono distribuiti sotto licenza **MIT** (vedi `LICENSE`).
