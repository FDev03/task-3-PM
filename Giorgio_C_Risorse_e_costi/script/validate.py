"""Independent checks of persisted schedule, cost and XML. Does not certify native MS Project import."""
from schedule import *
import re,xml.etree.ElementTree as ET,hashlib
from decimal import Decimal as D
checks=[]
def check(label,condition):
 checks.append((label,'PASS' if condition else 'FAIL'));assert condition,label
cal=dates('2027-02-01'); rows=read('piano_livellato.csv',O); iv={a['wbs_id']:(int(a['start_boundary']),int(a['finish_boundary'])) for a in rows}; n=max(f for s,f in iv.values()); daily=read('daily_assignments.csv',O); m=json.loads((O/'metrics.json').read_text()); role=Counter();primary=Counter();bywp=Counter();load=Counter();wpday=Counter();lead=Counter();rd=Counter();date_ok=True;skill_ok=True;interval_ok=True
for a in daily:
 w,k,r,d,z=a['wbs_id'],a['id_ruolo'],a['id_risorsa'],int(a['workday']),int(a['seconds']);role[w,k]+=z;bywp[w]+=z;load[r,d]+=z;wpday[w,d]+=z;rd[w,r,a['date']]+=z;date_ok &= a['date']==str(cal[d]) and lavorativo(cal[d]);skill_ok &= allowed(w,k,r);interval_ok &= iv[w][0]<d<=iv[w][1] and z>0
 if rs[r]==k:primary[w,k]+=z;lead[w,k,d]+=z
check('55 WPs / 8 milestones / all WBS IDs preserved',len(wp)==55 and len(ms)==8 and set(iv)==set(nodes))
check('Effort by WP and total exact in seconds',bywp==Counter(effort) and sum(bywp.values())==45363960)
check('Role stream exact effort',role==Counter(rolework));check('Original WBS role compatibility and individual skills',skill_ok and all(k in wp[w]['ruoli'].split('+') for w,k in role))
check('Primary quotas, no rounding breach',all(primary[j]+1e-7>=z*min_primary(*j) for j,z in role.items()))
check('Daily capacity and WP parallel FTE limits',all(z<=cap[r] for (r,d),z in load.items()) and all(z<=limits[w]*27360 for (w,d),z in wpday.items()))
check('Calendar, dates, and interval inclusion',date_ok and interval_ok and all(str(cal[f])==a['finish_date'] and str(cal[s+1] if w in wp else cal[f])==a['start_date'] for a in rows for w in [a['wbs_id']] for s,f in [iv[w]]))
check('Positive WP work on every active day',all(wpday[w,d]>=3595 for w,(s,f) in iv.items() if w in wp for d in range(s+1,f+1)))
check('110 original FS/SS/FF dependencies',len(links)==110 and all({'FS':iv[b][0]-iv[a][1],'SS':iv[b][0]-iv[a][0],'FF':iv[b][1]-iv[a][1]}[t]>=l for a,b,t,l in links))
check('Acyclic WBS dependency graph',nx.is_directed_acyclic_graph(nx.DiGraph([(a,b) for a,b,t,l in links])))
check('Milestones zero duration and no work',all(iv[w][0]==iv[w][1] and bywp[w]==0 for w in ms) and iv['4.2.5'][1]==n)
check('Seven LOE intervals synchronized',len(starts)==7 and all(iv[w]==(iv[starts[w]][1],iv[ends[w]][1]) for w in starts))
check('ASAP/ALAP anchors B7',all(iv[w][0]==iv[a][1] for w,a in [('2.1.12','1.1.9'),('2.1.11','2.1.10'),('2.1.15','2.1.2'),('3.2.3','3.1.5')]) and iv['2.1.14'][0]==max(iv['2.1.2'][1],iv['2.1.13'][1]) and iv['2.2.7'][1]==iv['2.2.8'][0] and iv['3.3.7'][1]==iv['3.3.9'][1])
check('Substantive SS first increment progress proxy',all(sum(wpday[a,d] for d in range(iv[a][0]+1,iv[b][0]+1))+60>=effort[a]*(.2 if l>=10 else .1) for a,b,t,l in links if t=='SS' and l>0 and a in wp))
check('Independent TST primary daily verification and sole PRR assessment',all(lead[w,'TST',d]>=1800 for w in ['2.1.18','2.2.5','3.1.4','3.2.4','3.3.6','4.1.3','4.2.3'] for d in range(iv[w][0]+1,iv[w][1]+1)) and all(r=='TST01' for w,r,d in rd if w=='4.2.3'))
check('Primary architect daily presence on key architecture tasks',all(lead[w,'ARC',d]>=1800 for w in ['1.1.3','2.1.16','2.1.17','2.2.3','2.2.7'] for d in range(iv[w][0]+1,iv[w][1]+1)))
check('Scenario A and calendar thresholds',n==m['days'] and str(cal[n])==m['finish'] and str(cal[354])=='2028-07-13' and str(cal[379])<'2028-09-01' and str(cal[380])=='2028-09-01' and str(dates('2026-10-20')[445])=='2028-09-01')
# Strict alternative separately checked.
si={r['wbs_id']:(int(r['start_boundary']),int(r['finish_boundary'])) for r in read('sensitivity_strict.csv',O)};sd=read('sensitivity_strict_daily.csv',O);sc=Counter();sl=Counter();sp=Counter();sw=Counter();sk=True
for a in sd:
 w,k,r,d,z=a['wbs_id'],a['id_ruolo'],a['id_risorsa'],int(a['workday']),int(a['seconds']);sc[w,k]+=z;sl[r,d]+=z;sw[w,d]+=z;sk &= allowed(w,k,r) and si[w][0]<d<=si[w][1]
 if rs[r]==k:sp[w,k]+=z
check('Strict sensitivity: effort / skills / capacity / dependencies',sc==Counter(rolework) and sk and all(z<=cap[r] for (r,d),z in sl.items()) and all(z<=limits[w]*27360 for (w,d),z in sw.items()) and all(sp[j]+1e-7>=z*min_primary(*j,True) for j,z in sc.items()) and all({'FS':si[b][0]-si[a][1],'SS':si[b][0]-si[a][0],'FF':si[b][1]-si[a][1]}[t]>=l for a,b,t,l in links))
# Cost crosscheck.
monthly=read('budget_mensile.csv',O);costs=read('cost_breakdown.csv',O);non=read('non_human_assignments.csv',O);pc=(D(sum(effort.values()))/3600*D(5000)/152).quantize(D('.01'));nc=sum(D(a['estimated_cost_eur']) for a in non if a['estimated_cost_eur']);
check('Monthly personnel and other costs reconcile',sum(D(a['personale_eur']) for a in monthly)==pc and sum(D(a['altri_costi_eur']) for a in monthly)==nc and D(monthly[-1]['cumulato_eur'])==pc+nc and D(str(m['total']))==pc+nc)
check('Cost groupings reconcile unrounded',all(abs(sum(D(a['cost_eur_unrounded']) for a in costs if a['category']==c)-D(sum(effort.values()))/3600*D(5000)/152)<D('.0000001') for c in ['resource','WP','phase','module','macroarea','role']))
check('Unknown API fee explicitly excluded',any(a['resource_id']=='NH14' and a['estimated_cost_eur']=='' for a in non))
# XML parse and cross-check, independent of XML exporter.
ns={'p':'http://schemas.microsoft.com/project'}; x=ET.parse(P/'piano_baseline.xml');get=lambda e,k:e.findtext('p:'+k,namespaces=ns)
def sec(v):
 a=re.fullmatch(r'PT(\d+)H(\d+)M(\d+)S',v);return int(a[1])*3600+int(a[2])*60+int(a[3])
xt=x.findall('./p:Tasks/p:Task',ns);xr=x.findall('./p:Resources/p:Resource',ns);xa=x.findall('./p:Assignments/p:Assignment',ns);tu={get(t,'UID'):get(t,'WBS') for t in xt};ru={get(t,'UID'):get(t,'Name') for t in xr};
check('XML WBS hierarchy, unique IDs and seven resources',len(tu)==len(wbs)==len(xt) and set(tu.values())=={r['wbs_id'] for r in wbs} and len(ru)==7 and set(ru.values())==set(rs) and all(int(get(t,'OutlineLevel'))==len(get(t,'WBS').split('.')) for t in xt))
xl=[]
for t in xt:
 w=get(t,'WBS')
 for p in t.findall('p:PredecessorLink',ns):xl.append((tu[get(p,'PredecessorUID')],w,{'0':'FF','1':'FS','3':'SS'}[get(p,'Type')],int(get(p,'LinkLag'))//4560))
check('XML 110 predecessors and lags',Counter(xl)==Counter(links))
check('XML task dates, work, durations and milestones',all(get(t,'Finish')[:10]==str(cal[iv[w][1]]) and get(t,'Start')[:10]==str(cal[iv[w][0]+1] if w in wp else cal[iv[w][1]]) and sec(get(t,'Work'))==effort.get(w,0) and sec(get(t,'Duration'))==(iv[w][1]-iv[w][0])*27360 and int(get(t,'Milestone'))==int(w in ms) for t in xt for w in [get(t,'WBS')] if w in nodes))
check('XML availability, hourly rate and calendar',all(abs(float(get(t,'MaxUnits'))-cap[ru[get(t,'UID')]]/27360)<1e-9 and abs(float(get(t,'StandardRate'))-rate)<1e-9 for t in xr) and get(x.getroot(),'MinutesPerDay')=='456')
xd=Counter();aw=0;ac=D(0)
for a in xa:
 w,r=tu[get(a,'TaskUID')],ru[get(a,'ResourceUID')];z=sec(get(a,'Work'));aw+=z;ac+=D(get(a,'Cost'));tp=a.findall('p:TimephasedData',ns);assert sum(sec(get(t,'Value')) for t in tp)==z
 for t in tp:xd[w,r,get(t,'Start')[:10]]+=sec(get(t,'Value'))
check('XML daily timephased work matches CSV exactly',xd==rd and aw==sum(effort.values()) and len({get(a,'UID') for a in xa})==len(xa))
check('XML labor costs and task fixed non-personnel costs',ac.quantize(D('.01'))==pc and sum(D(get(t,'FixedCost')) for t in xt if get(t,'WBS') in wp)==nc)
check('XML project dates',get(x.getroot(),'StartDate')[:10]==m['start'] and get(x.getroot(),'FinishDate')[:10]==m['finish'])
# Calendar exceptions from original XML must cover all non-working weekdays through finish.
exceptions=set()
for e in x.findall('.//p:Exception',ns):
 f=e.find('p:TimePeriod',ns);s=dt.date.fromisoformat(get(f,'FromDate')[:10]);end=dt.date.fromisoformat(get(f,'ToDate')[:10]);exceptions.update(s+dt.timedelta(days=i) for i in range((end-s).days+1))
check('XML calendar exceptions cover all agreed nonworking weekdays',all((d in exceptions)==(not lavorativo(d)) for d in (cal[1]+dt.timedelta(days=i) for i in range((cal[n]-cal[1]).days+1)) if d.weekday()<5))
check('Initial Part B CPM replay',cpm(nominal|{w:0 for w in ms},links)[1]==m['initial_days']==314)
check('All final resource IDs use original K3, not historical specialist identifiers',set(a['id_risorsa'] for a in daily)==set(rs) and set(a['id_ruolo'] for a in daily)==set(rs.values()))
check('Figures present',all((P/'figures'/f).stat().st_size>1000 for f in ['aggregate_histograms.png','individual_histograms.png','overallocations.png','iteration_gantt.png','gantt_full.png','cost_curve.png','duration_comparison.png']))
# Input snapshot provenance; archive inventory checks were run independently.
output='\n'.join(f'{status} | {name}' for name,status in checks)+'\nPENDING | native Microsoft Project import, screenshot, XSD validation against complete vendor schema, real supplier and staffing confirmation\n'
(P/'evidence'/'validation.txt').write_text(output);print(output)
