#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Costruisce esercizi.js a partire dai moduli in tools/dati/.

Uso:  python3 tools/build_esercizi.py

Gli esercizi vengono concatenati NELL'ORDINE dei moduli elencati in MODULI e,
dentro ogni modulo, nell'ordine della lista ESERCIZI: mai riordinare,
perché lo stato salvato nei cookie/localStorage fa riferimento all'indice.
"""

import importlib
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)

# Ordine dei moduli (le nuove annate vanno aggiunte in coda)
MODULI = [
    "dati.esercizi_2015",
    "dati.esercizi_2026",
    "dati.esercizi_2016",
]

CAMPI_OBBLIGATORI = [
    "id", "anno", "sessione", "tipo", "numero", "etichetta",
    "argomento", "argomentoKey", "categoria", "fonte", "fonteBreve",
    "suggerimento", "testoHtml", "soluzioneHtml",
]

CATEGORIE_VALIDE = {
    "Algebra", "Geometria analitica nel piano", "Geometria euclidea",
    "Goniometria e trigonometria", "Funzioni e limiti",
    "Derivate e studio di funzione", "Probabilità, combinatorio e statistica",
}

CHIAVI_ARGOMENTO_VALIDE = {
    "algebra", "geometria", "trigonometria", "funzioni",
    "derivate", "probabilita", "combinatorio",
}


def main() -> int:
    esercizi = []
    for nome in MODULI:
        mod = importlib.import_module(nome)
        esercizi.extend(mod.ESERCIZI)

    # Validazione
    visti = set()
    for i, ex in enumerate(esercizi):
        for campo in CAMPI_OBBLIGATORI:
            assert campo in ex and str(ex[campo]).strip() != "", f"esercizio {i}: manca {campo}"
        assert ex["id"] not in visti, f"id duplicato: {ex['id']}"
        visti.add(ex["id"])
        assert ex["argomentoKey"] in CHIAVI_ARGOMENTO_VALIDE, (
            f"{ex['id']}: argomentoKey non valida: {ex['argomentoKey']}"
        )
        assert ex["categoria"] in CATEGORIE_VALIDE, (
            f"{ex['id']}: categoria non valida: {ex['categoria']}"
        )

    out_path = os.path.join(ROOT, "esercizi.js")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("// File generato da tools/build_esercizi.py — NON modificare a mano.\n")
        f.write("// Per aggiungere esercizi: crea/modifica un modulo in tools/dati/ e rilancia lo script.\n")
        f.write("window.ESERCIZI = ")
        f.write(json.dumps(esercizi, ensure_ascii=False, indent=1))
        f.write(";\n")

    print(f"OK: {len(esercizi)} esercizi scritti in {out_path}")
    for ex in esercizi:
        print(f"  - {ex['id']:16s} {ex['argomento']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
