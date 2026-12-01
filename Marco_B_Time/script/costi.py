#!/usr/bin/env python3
"""Costi non di personale (decisione B10) -> ../dati/costi_non_personale.csv

Mesi = mesi di calendario dall'inizio del progetto, contati da 1 (mese 1 = febbraio 2027).
Periodi allineati alla baseline livellata di Giorgio (PRR 23/6/2028, mese 17): i costi ricorrenti
si pagano per mese di calendario intero. Prima versione (23/11) sui mesi medi del Task 2: 4.345 EUR;
con le date della baseline il test e staging si paga 16 mesi invece di 17: 4.260 EUR.
Tutti i prezzi IVA esclusa (l'IVA si recupera: l'azienda e' un soggetto IVA).
"""
import csv
from pathlib import Path

USD_EUR = 1.1193      # cambio di riferimento BCE del 9/11/2026 (1 EUR = 1,1193 USD)
DATA = "2026-11-23"
KM_AR, EUR_KM = 60, 0.48

voci = [
    # voce, tipo, quantita, unita, costo_unitario, mese_inizio, mese_fine, fonte, note
    ("Cloud hosting - test and staging server (OVHcloud b3-8, 2 vCPU 8 GB)", "illimitata", 16, "mese", 31.77, 2, 17,
     "https://www.ovhcloud.com/it/public-cloud/prices/",
     "Ambiente di test e staging dall'inizio dell'Elaboration (prototipo architetturale) fino al PRR. Regione UE per i dati sanitari (GDPR)"),
    ("Cloud hosting - managed PostgreSQL for test and staging (OVHcloud Essential, 1 node)", "illimitata", 16, "mese", 54.458, 2, 17,
     "https://www.ovhcloud.com/it/public-cloud/prices/",
     "Database gestito piu' piccolo (2 vCPU, 4 GB), stesso periodo del server di test"),
    ("Cloud hosting - production server (OVHcloud b3-8)", "illimitata", 3, "mese", 31.77, 15, 17,
     "https://www.ovhcloud.com/it/public-cloud/prices/",
     "Produzione dalla release beta (IOC) al PRR: pilota con l'associazione, migrazione dati e avvio"),
    ("Cloud hosting - managed PostgreSQL for production (OVHcloud Business, 2 nodes)", "illimitata", 3, "mese", 138.554, 15, 17,
     "https://www.ovhcloud.com/it/public-cloud/prices/",
     "Due nodi per l'alta disponibilita': in produzione ci sono certificati medici e pagamenti"),
    ("Cloud object storage for documents (100 GiB, Standard Multi-Zone)", "illimitata", 12, "mese", 100 * 0.0140, 6, 17,
     "https://www.ovhcloud.com/it/public-cloud/prices/",
     "Ipotesi: 100 GiB per certificati medici e allegati, dalla fine dell'Elaboration (luglio 2027). Prezzo circa 0,0140 EUR per GiB al mese"),
    ("Transactional email service (Brevo Free plan)", "illimitata", 16, "mese", 0.0, 2, 17,
     "https://help.brevo.com/hc/en-us/articles/208589409",
     "Il piano gratuito (300 email al giorno) basta per test e pilota. In esercizio il cliente puo' servire il piano Starter: costo di esercizio, fuori dal BAC"),
    ("Payment provider fees - live acceptance tests (Stripe)", "economica", 20, "transazione", 0.015 * 10 + 0.25, 16, 16,
     "https://www.stripe.com/it/pricing/",
     "Sandbox gratuita in sviluppo. In Transition 20 pagamenti reali di prova da 10 EUR con carte standard SEE: 1,5% + 0,25 EUR. Nessun canone mensile o costo di attivazione"),
    ("Domain name .it (renewal price)", "economica", 1, "anno", 11.90, 15, 15,
     "https://hosting.aruba.it/en/domains/domain-registration/",
     "Prezzo di rinnovo annuale (il primo anno in promozione costa meno). Zero se l'associazione ha gia' un dominio"),
    ("Development tool licences (IDE, CI, repository)", "economica", 0, "licenza", 0.0, 2, 17,
     "Task 2, DEC-13 (5.000 EUR per PM = costo aziendale x 1,7)",
     "Gli strumenti che l'azienda ha gia' (TOOL High nel Task 2) sono costi generali, gia' nel fattore 1,7 del costo per PM: contarli qui sarebbe un doppio conteggio"),
    ("Team training on the chosen front-end framework (Udemy Business Team plan)", "economica", 6, "utente-anno", 360 / USD_EUR, 3, 3,
     "https://business.udemy.com/?p=17114 ; cambio BCE https://www.bancaditalia.it/compiti/operazioni-cambi/cambio/cambi_rif_20261109",
     "360 USD per utente all'anno, al cambio 1,1193. 6 posti, il picco della Construction. Si compra dopo la scelta del framework (Elaboration, iterazione E1)"),
    ("Travel to the association - Elaboration workshops", "economica", 3, "trasferta", KM_AR * EUR_KM, 2, 6,
     "https://www.rentago.it/blog/guide-e-consigli-utili/tabelle-aci-2026/ (costo chilometrico ACI 2026, auto media circa 0,48 EUR/km)",
     "Ipotesi: sede dell'associazione a 30 km (60 km andata e ritorno). Workshop su requisiti e interfaccia utente"),
    ("Travel to the association - end-of-iteration demos", "economica", 3, "trasferta", KM_AR * EUR_KM, 9, 15,
     "https://www.rentago.it/blog/guide-e-consigli-utili/tabelle-aci-2026/",
     "Una demo alla fine di ogni iterazione della Construction (C1, C2, C3)"),
    ("Travel to the association - installation, data migration and training", "economica", 8, "trasferta", KM_AR * EUR_KM, 15, 17,
     "https://www.rentago.it/blog/guide-e-consigli-utili/tabelle-aci-2026/",
     "Installazione, verifica della migrazione dei dati, 4 sessioni di formazione di segreteria e volontari, supporto al pilota. Le ore delle persone sono nell'effort (Deployment)"),
]

out = Path(__file__).resolve().parent.parent / "dati" / "costi_non_personale.csv"
tot = 0.0
with out.open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["voce", "tipo", "quantita", "unita", "costo_unitario_eur", "mese_inizio", "mese_fine",
                "totale_eur", "fonte", "data_fonte", "note"])
    for v, t, q, u, c, mi, mf, f, n in voci:
        totale = q * c
        tot += totale
        w.writerow([v, t, q, u, f"{c:.4f}", mi, mf, f"{totale:.2f}", f, DATA, n])
        print(f"{totale:9.2f}  {v}")
print(f"{tot:9.2f}  TOTALE ({tot / 414511.046841051:.2%} del costo del personale)")
