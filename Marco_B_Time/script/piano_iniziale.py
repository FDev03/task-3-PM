#!/usr/bin/env python3
"""Piano iniziale per MS Project (K1): scrive ../piano_iniziale.xml (formato XML di MS Project).

In Project: File > Apri > piano_iniziale.xml ("Apri come nuovo progetto"), poi Salva con nome
piano_iniziale.mpp. Contiene:
  - calendario K2: lun-ven, 7,6 h (9:00-13:00 e 14:00-17:36), festivita' nazionali,
    chiusure 2 settimane ad agosto e 24-31/12; inizio lun 1/2/2027;
  - WBS di Francesco con summary task, WP e milestone, codici WBS uguali a wbs.csv;
  - durate di stime.csv (WP a durata fissa, senza risorse: le mette Giorgio);
  - vincoli di dipendenze.csv con tipo e lag in giorni lavorativi;
  - effort e persone nominali nei campi Numero1 e Numero2, la descrizione nelle note;
  - posizionamento B7: ALAP per 2.2.7 e 3.3.7, il resto ASAP.
Stampa anche le date attese di alcune milestone, da confrontare con quelle di Project.
"""
import csv
import datetime as dt
import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
import calendario as cal  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATI = ROOT / "Marco_B_Time" / "dati"
INIZIO = dt.date(2027, 2, 1)
MIN_GIORNO = 456                      # 7,6 h
ALAP = {"2.2.7", "3.3.7"}             # B7
TIPO = {"FF": 0, "FS": 1, "SF": 2, "SS": 3}


def leggi(p):
    with p.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def ore(minuti):
    return f"PT{minuti // 60}H{minuti % 60}M0S"


def eccezioni():
    giorni = set()
    for anno in (2027, 2028, 2029):
        giorni |= {d for d in cal.festivi(anno) if d.weekday() < 5}
        giorni |= {d for d in cal.chiusure(anno) if d.weekday() < 5}
    out = []
    for d in sorted(giorni):
        out.append(f"""<Exception><EnteredByOccurrences>0</EnteredByOccurrences><TimePeriod>
<FromDate>{d}T00:00:00</FromDate><ToDate>{d}T23:59:00</ToDate></TimePeriod><Occurrences>1</Occurrences>
<Name>{'Closure' if d in cal.chiusure(d.year) else 'Public holiday'}</Name><Type>1</Type><DayWorking>0</DayWorking></Exception>""")
    return "\n".join(out)


def main():
    wbs = leggi(ROOT / "Francesco_A_Scope" / "dati" / "wbs.csv")
    stime = {r["wbs_id"]: r for r in leggi(DATI / "stime.csv")}
    dip = leggi(DATI / "dipendenze.csv")
    uid = {r["wbs_id"]: k for k, r in enumerate(wbs, start=1)}
    pred = {}
    for d in dip:
        pred.setdefault(d["a"], []).append(d)

    settimana = []
    for tipo in range(1, 8):          # 1 = domenica ... 7 = sabato
        if tipo in (1, 7):
            settimana.append(f"<WeekDay><DayType>{tipo}</DayType><DayWorking>0</DayWorking></WeekDay>")
        else:
            settimana.append(f"""<WeekDay><DayType>{tipo}</DayType><DayWorking>1</DayWorking><WorkingTimes>
<WorkingTime><FromTime>09:00:00</FromTime><ToTime>13:00:00</ToTime></WorkingTime>
<WorkingTime><FromTime>14:00:00</FromTime><ToTime>17:36:00</ToTime></WorkingTime></WorkingTimes></WeekDay>""")

    task = []
    for r in wbs:
        i = r["wbs_id"]
        liv = int(r["livello"])
        summary = r["tipo"] == "summary"
        milestone = r["tipo"] == "milestone"
        dur = 0 if (summary or milestone) else int(stime[i]["durata_gg"])
        x = [f"<UID>{uid[i]}</UID><ID>{uid[i]}</ID><Name>{escape(r['nome'])}</Name>",
             f"<WBS>{i}</WBS><OutlineNumber>{i}</OutlineNumber><OutlineLevel>{liv}</OutlineLevel>",
             f"<Type>1</Type><Manual>0</Manual><Summary>{int(summary)}</Summary><Milestone>{int(milestone)}</Milestone>",
             f"<ConstraintType>{1 if i in ALAP else 0}</ConstraintType>"]
        if not summary:
            x.append(f"<Duration>{ore(dur * MIN_GIORNO)}</Duration><DurationFormat>7</DurationFormat>")
        if i in stime:
            x.append(f"<ExtendedAttribute><FieldID>188743767</FieldID><Value>{stime[i]['effort_ore']}</Value></ExtendedAttribute>")
            x.append(f"<ExtendedAttribute><FieldID>188743768</FieldID><Value>{stime[i]['persone_nominali']}</Value></ExtendedAttribute>")
        if r["descrizione"]:
            x.append(f"<Notes>{escape(r['descrizione'])}</Notes>")
        for d in pred.get(i, []):
            lag = int(float(d["lag_gg"])) * MIN_GIORNO * 10   # decimi di minuto
            x.append(f"<PredecessorLink><PredecessorUID>{uid[d['da']]}</PredecessorUID><Type>{TIPO[d['tipo']]}</Type>"
                     f"<CrossProject>0</CrossProject><LinkLag>{lag}</LinkLag><LagFormat>7</LagFormat></PredecessorLink>")
        task.append("<Task>" + "".join(x) + "</Task>")

    xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Project xmlns="http://schemas.microsoft.com/project">
<Name>Task 3 - Initial plan (before levelling)</Name><Title>Multi-sport association platform - initial plan</Title>
<ScheduleFromStart>1</ScheduleFromStart><StartDate>{INIZIO}T09:00:00</StartDate>
<CalendarUID>1</CalendarUID><DefaultStartTime>09:00:00</DefaultStartTime><DefaultFinishTime>17:36:00</DefaultFinishTime>
<MinutesPerDay>{MIN_GIORNO}</MinutesPerDay><MinutesPerWeek>{MIN_GIORNO * 5}</MinutesPerWeek><DaysPerMonth>20</DaysPerMonth>
<DurationFormat>7</DurationFormat><WorkFormat>2</WorkFormat><NewTasksAreManual>0</NewTasksAreManual>
<ExtendedAttributes>
<ExtendedAttribute><FieldID>188743767</FieldID><FieldName>Number1</FieldName><Alias>Effort (person-hours)</Alias></ExtendedAttribute>
<ExtendedAttribute><FieldID>188743768</FieldID><FieldName>Number2</FieldName><Alias>Nominal people</Alias></ExtendedAttribute>
</ExtendedAttributes>
<Calendars><Calendar><UID>1</UID><Name>Task 3 calendar (7.6 h)</Name><IsBaseCalendar>1</IsBaseCalendar>
<WeekDays>{''.join(settimana)}</WeekDays>
<Exceptions>{eccezioni()}</Exceptions></Calendar></Calendars>
<Tasks>{chr(10).join(task)}</Tasks>
</Project>
"""
    out = ROOT / "Marco_B_Time" / "piano_iniziale.xml"
    out.write_text(xml, encoding="utf-8")
    print(f"Scritto {out.relative_to(ROOT)}: {len(task)} task")

    # date attese (giorno n del CPM = n-esimo giorno lavorativo dall'inizio)
    cpm = {r["wbs_id"]: r for r in leggi(DATI / "cpm.csv")}
    nomi = {r["wbs_id"]: r["nome"] for r in wbs}
    print("Date attese da confrontare con Project (fine a sera del giorno indicato):")
    for m in [r["wbs_id"] for r in wbs if r["tipo"] == "milestone"]:
        g = int(cpm[m]["EF"])
        print(f"  {m:7s} {nomi[m][:45]:45s} giorno {g:3d}  {cal.aggiungi_giorni_lavorativi(INIZIO, g)}")


if __name__ == "__main__":
    main()
