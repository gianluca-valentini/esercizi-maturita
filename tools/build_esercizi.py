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
    "dati.esercizi_2017",
    "dati.esercizi_2018",
    "dati.esercizi_2019",
    "dati.esercizi_2023",
    "dati.esercizi_2024",
    "dati.esercizi_2025",
]

# PDF originali (Zanichelli) di testo + svolgimento per (anno, sessione)
SESSION_PDF_URLS = {
    (2015, "Ordinaria"): "https://assets-zebra.zanichelli.it/f697f7a0-c8e1-4a81-89ee-f33d353c730e-ord-osa-2015.pdf",
    (2015, "Suppletiva"): "https://assets-zebra.zanichelli.it/eceee46e-cdbb-4d61-869c-8ee221525815-sup-2015.pdf",
    (2015, "Straordinaria"): "https://assets-zebra.zanichelli.it/b5be962c-3f2b-405e-b1c8-558420f174aa-str-2015.pdf",
    (2016, "Ordinaria"): "https://assets-zebra.zanichelli.it/3fcea732-e7aa-4f6d-b43e-b49df0d15c2c-ord-osa-2016.pdf",
    (2016, "Suppletiva"): "https://assets-zebra.zanichelli.it/cb6e1ee2-6fba-40a1-b46a-494f5794e75f-sup-2016.pdf",
    (2016, "Straordinaria"): "https://assets-zebra.zanichelli.it/461d2ffb-cae2-47da-bbda-08b6b836a412-str-2016.pdf",
    (2017, "Ordinaria"): "https://assets-zebra.zanichelli.it/2885cef7-b145-400b-8c51-db2632396da4-ord-osa-2017.pdf",
    (2017, "Suppletiva"): "https://assets-zebra.zanichelli.it/0365ed07-855e-48bd-bd0d-729990f517d6-sup-2017.pdf",
    (2017, "Straordinaria"): "https://assets-zebra.zanichelli.it/1838d53e-944b-4153-abc6-3c57fa4be245-str-2017.pdf",
    (2018, "Ordinaria"): "https://assets-zebra.zanichelli.it/c5ed45d5-fdf6-4282-a7e6-767b5f4d792b-ord-osa-2018-casio.pdf",
    (2018, "Suppletiva"): "https://assets-zebra.zanichelli.it/911fcedd-81f6-4eb5-84fb-e2464a71071f-sup-2018.pdf",
    (2018, "Straordinaria"): "https://assets-zebra.zanichelli.it/34db1fe2-8b2b-4408-9099-febadd322b0b-str-2018.pdf",
    (2019, "Ordinaria"): "https://assets-zebra.zanichelli.it/07e84d4c-6b01-4875-b5ff-3ad82ba983db-2019-2provamat-sessione-ordinaria.pdf",
    (2019, "Suppletiva"): "https://assets-zebra.zanichelli.it/37adcc36-2675-47de-b107-1c5b2fb3ca11-2019-2provamat-supple.pdf",
    (2019, "Straordinaria"): "https://assets-zebra.zanichelli.it/91461149-1ac0-4caa-9abf-bbd0da2766da-2019-2provamat-straordinaria.pdf",
    (2023, "Ordinaria"): "https://assets-zebra.zanichelli.it/fb2867ad-0527-4657-a92d-1748dddaa4a8-provamat-sessione-ordinaria-2023-casio.pdf",
    (2023, "Suppletiva"): "https://assets-zebra.zanichelli.it/7ede4989-672d-4290-922f-be8599f2a64c-prova-di-matematica-suppletiva-2023.pdf",
    (2023, "Straordinaria"): "https://assets-zebra.zanichelli.it/6d55c41f-e5d3-4266-9410-36f429f3ef5c-prova-di-matematica-straordinaria-2023.pdf",
    (2024, "Ordinaria"): "https://assets-zebra.zanichelli.it/0cab0ff6-60bc-451f-bdb1-18f0f22547fa-prova-di-matematica-ordinaria-2024-casio.pdf",
    (2024, "Suppletiva"): "https://assets-zebra.zanichelli.it/e27733bd-2d83-49f5-a2f1-fe9aa2c04c78-prova-di-matematica-suppletiva2024.pdf",
    (2024, "Straordinaria"): "https://assets-zebra.zanichelli.it/909721aa-9144-457e-90f7-ec25da5dcb9e-prova-di-matematica-straordinaria-2024.pdf",
    (2025, "Ordinaria"): "https://assets-zebra.zanichelli.it/5cbb925b-51c4-4d14-b7ca-48b0e6fd576c-prova-ordinaria-2025-casio.pdf",
    (2025, "Suppletiva"): "https://assets-zebra.zanichelli.it/e04c5f89-99dc-4dee-9980-8dc7e2003b19-prova-suppletiva-2025.pdf",
    (2025, "Straordinaria"): "https://assets-zebra.zanichelli.it/ff6599c9-dca7-487d-9a3e-b610d644c0e3-prova-straordinaria-2025.pdf",
    (2026, "Ordinaria"): "https://assets-zebra.zanichelli.it/7a93d617-5446-4119-a5ff-fb39f2619c8f-prova-di-matematica-2026-ordinaria.zip",
}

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

    # Arricchisce ogni esercizio con il link al PDF originale (se disponibile)
    for ex in esercizi:
        url = SESSION_PDF_URLS.get((ex["anno"], ex["sessione"]))
        if url:
            ex["pdfUrl"] = url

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
