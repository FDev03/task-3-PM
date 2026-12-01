"""Prepara piano_baseline.xml per ProjectLibre: nome del progetto, note pulite, vincoli SNET sui WP ritardati dal livellamento."""
import csv, re, sys
src, lcpm_path, dst = sys.argv[1:4]
x = open(src, encoding='utf-8').read()
ritardati = {r['wbs_id'] for r in csv.DictReader(open(lcpm_path, encoding='utf-8')) if int(r['actual_start_minus_ES']) > 0}
x = x.replace('<Name>Task3 Delivery6</Name>', '<Name>Task 3 - Baseline plan (after levelling)</Name>', 1)
x = x.replace('<Title>Part C - leveled candidate</Title>', '<Title>Multi-sport association platform - baseline plan</Title>', 1)
x = re.sub(r' \| Delivery 6; CSV authoritative', '', x)
fatti = []
def fix(m):
    t = m.group(0)
    w = re.search(r'<WBS>([^<]+)</WBS>', t).group(1)
    if w not in ritardati:
        return t
    start = re.search(r'<Start>([^<]+)</Start>', t).group(1)
    t = t.replace('<ConstraintType>0</ConstraintType>', '<ConstraintType>4</ConstraintType>', 1)
    t = re.sub(r'(<ConstraintType>4</ConstraintType>\s*<CalendarUID>1</CalendarUID>)',
               r'\1\n      <ConstraintDate>' + start + '</ConstraintDate>', t, count=1)
    fatti.append((w, start[:10]))
    return t
x = re.sub(r'<Task>.*?</Task>', fix, x, flags=re.S)
open(dst, 'w', encoding='utf-8').write(x)
print(len(ritardati), 'ritardati,', len(fatti), 'vincoli SNET'); print(fatti)
for k in ['Delivery', 'D5.3', 'D6', 'MILP', 'candidate']:
    print(k, x.count(k))
