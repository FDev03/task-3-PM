"""Aggrega le assegnazioni giornaliere di Giorgio in una riga per WP e ruolo (formato di comune/INTERFACCE.md)."""
import csv, collections, sys
G, R = sys.argv[1], sys.argv[2]
ORE_GIORNO = 7.6
piano = {r['wbs_id']: r for r in csv.DictReader(open(f'{G}/dati/piano_livellato.csv', encoding='utf-8'))}
lcpm = {r['wbs_id']: r for r in csv.DictReader(open(f'{G}/dati/logical_cpm.csv', encoding='utf-8'))}
stime = {r['wbs_id']: r for r in csv.DictReader(open(f'{R}/Marco_B_Time/dati/stime.csv', encoding='utf-8'))}
casa = {r['id_risorsa']: r['id_ruolo'] for r in csv.DictReader(open(f'{G}/dati/risorse_individuali.csv', encoding='utf-8'))}
gg = collections.defaultdict(list)
for r in csv.DictReader(open(f'{G}/dati/daily_assignments.csv', encoding='utf-8')):
    gg[(r['wbs_id'], r['id_ruolo'])].append(r)
righe = []
for (w, ruolo), rr in gg.items():
    ore = sum(float(r['hours']) for r in rr)
    dur = int(piano[w]['duration_days'])
    persone = sorted({r['id_risorsa'] for r in rr})
    giorni = collections.defaultdict(float)
    for r in rr: giorni[r['workday']] += float(r['hours'])
    metodi = []
    if int(lcpm[w]['actual_start_minus_ES']) > 0: metodi.append('ritardo')
    d0 = int(float(stime[w]['durata_gg']))
    if dur > d0: metodi.append('durata estesa')
    if dur < d0: metodi.append('durata ridotta')
    if len(persone) > 1: metodi.append('divisione')
    if any(casa[p] != ruolo for p in persone): metodi.append('riassegnazione')
    if max(giorni.values()) - min(giorni.values()) > 0.01 or len(giorni) < dur: metodi.append('non uniforme')
    righe.append({
        'wbs_id': w, 'id_ruolo': ruolo,
        'unita_pct': round(ore / (ORE_GIORNO * dur) * 100),
        'ore': f'{ore:.1f}',
        'inizio': min(r['date'] for r in rr), 'fine': max(r['date'] for r in rr),
        'livellato': '; '.join(metodi) or 'nessuno',
        'persone': '+'.join(persone),
    })
ordine = {w: i for i, w in enumerate(piano)}
righe.sort(key=lambda r: (ordine[r['wbs_id']], ['PM', 'ARC', 'DEV', 'TST'].index(r['id_ruolo'])))
with open(f'{R}/Giorgio_C_Risorse_e_costi/dati/assegnazioni.csv', 'w', encoding='utf-8', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(righe[0])); wr.writeheader(); wr.writerows(righe)
print(len(righe), 'righe', round(sum(float(r['ore']) for r in righe), 1), 'ore')
