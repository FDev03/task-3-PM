"""Generate Delivery 6 CSVs, charts and XML from the validated schedule."""
from schedule import *
from decimal import Decimal as D, ROUND_HALF_UP
import xml.etree.ElementTree as ET
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import MaxNLocator
F=P/'figures'; F.mkdir(exist_ok=True); cal=dates('2027-02-01'); calearly=dates('2026-10-20'); plan=read('daily_assignments.csv',O); tasks=read('piano_livellato.csv',O); iv={r['wbs_id']:(int(r['start_boundary']),int(r['finish_boundary'])) for r in tasks}; n=max(f for s,f in iv.values()); initial={w:(int(r['ES'])-1,int(r['EF'])) for w,r in base.items()}; initial_n=max(f for s,f in initial.values()); dur={w:f-s for w,(s,f) in iv.items()}; crit,logical_finish,_=cpm(dur,links)
q=lambda x:D(x).quantize(D('.01'),rounding=ROUND_HALF_UP)
R=D(5000)/D(152); money=lambda z:q(D(z)/3600*R)
loads=Counter(); wpwork=Counter(); wpr=Counter(); rk=Counter(); wpdays=defaultdict(set); per=defaultdict(Counter); prim=Counter(); phase=Counter(); mod=Counter(); monthlabor=Counter(); monthres=Counter(); byrole=Counter()
for a in plan:
 w,k,r,d,z=a['wbs_id'],a['id_ruolo'],a['id_risorsa'],int(a['workday']),int(a['seconds']);loads[r,d]+=z;wpwork[w]+=z;wpr[w,r,k]+=z;rk[r,k]+=z;wpdays[w].add(d);per[w,r][d]+=z;phase[wp[w]['fase']]+=z;mod[wp[w]['modulo']]+=z;monthlabor[a['date'][:7]]+=z;monthres[a['date'][:7],r]+=z;byrole[k]+=z
 if rs[r]==k:prim[w,k]+=z
# Initial: source CPM (unmodified), uniform work, fixed primary resources balanced within each pool.
initial_plan=[]; initload=Counter(); initrole=Counter()
for (w,k),z in rolework.items():
 s,f=initial[w]; eligible=[r for r in rs if rs[r]==k]; h=z/len(eligible)/(f-s)/3600
 for r in eligible:
  for d in range(s+1,f+1):
   initial_plan.append(dict(wbs_id=w,id_ruolo=k,id_risorsa=r,workday=d,date=cal[d],hours=h));initload[r,d]+=h;initrole[k,d]+=h
write('piano_iniziale.csv',[dict(wbs_id=w,name=nodes[w]['nome'],type=nodes[w]['tipo'],start_workday=s+1 if w in wp else f,finish_workday=f,start_date=cal[s+1] if w in wp else cal[f],finish_date=cal[f],duration_days=f-s,effort_hours=effort.get(w,0)/3600,slack_total=base[w]['slack_totale']) for w,(s,f) in initial.items()]);write('initial_daily_assignments.csv',initial_plan)
write('initial_daily_resource_load.csv',[dict(workday=d,date=cal[d],id_risorsa=r,hours=initload[r,d],capacity=cap[r]/3600,excess_hours=max(0,initload[r,d]-cap[r]/3600)) for d in range(1,initial_n+1) for r in rs]);write('daily_resource_load.csv',[dict(workday=d,date=cal[d],id_risorsa=r,hours=loads[r,d]/3600,capacity=cap[r]/3600,excess_hours=max(0,(loads[r,d]-cap[r])/3600)) for d in range(1,n+1) for r in rs]);
# Exact seconds retained in daily source; group interface provides one row per daily assignment.
write('assegnazioni.csv',[dict(wbs_id=a['wbs_id'],id_risorsa=a['id_risorsa'],id_ruolo=a['id_ruolo'],unita_pct=float(a['hours'])/7.6*100,ore=a['hours'],inizio=a['date'],fine=a['date'],livellato='reallocation; non-uniform; role stream',seconds=a['seconds']) for a in plan]);
write('logical_cpm.csv',[dict(wbs_id=w,**crit[w],scheduled_start=s+1,scheduled_finish=f,actual_start_minus_ES=s+1-int(crit[w]['ES'])) for w,(s,f) in iv.items()]);write('critical_links.csv',[dict(da=a,a=b,tipo=t,lag_gg=l) for a,b,t,l in links if crit[a]['critico']=='si' and crit[b]['critico']=='si' and {'FS':int(crit[b]['ES'])-int(crit[a]['EF'])-1,'SS':int(crit[b]['ES'])-int(crit[a]['ES']),'FF':int(crit[b]['EF'])-int(crit[a]['EF'])}[t]==l]);
write('milestones.csv',[dict(wbs_id=w,name=ms[w]['nome'],initial_workday=initial[w][1],initial_date=cal[initial[w][1]],leveled_workday=iv[w][1],leveled_date=cal[iv[w][1]],difference_days=iv[w][1]-initial[w][1]) for w in ms]);
write('wp_resource_summary.csv',[dict(wbs_id=w,id_risorsa=r,id_ruolo=k,hours=z/3600,cost_eur_unrounded=D(z)/3600*R,skill='primary' if rs[r]==k else 'secondary') for (w,r,k),z in sorted(wpr.items())]);
write('role_streams.csv',[dict(wbs_id=w,stream_id=w+'-'+k,role=k,effort_hours=z/3600,primary_hours=prim[w,k]/3600,secondary_hours=(z-prim[w,k])/3600,primary_pct=prim[w,k]/z*100,deliverable=wp[w]['deliverable'],completion_criterion=wp[w]['criterio_completamento'],responsible_role=k) for (w,k),z in rolework.items()]);
write('task_descriptions.csv',[dict(wbs_id=w,name=x['nome'],phase=x['fase'],module=x['modulo'],deliverable=x['deliverable'],completion_criterion=x['criterio_completamento'],effort_hours=effort.get(w,0)/3600,duration_days=dur[w],start_date=cal[iv[w][0]+1] if w in wp else cal[iv[w][1]],finish_date=cal[iv[w][1]],resources='; '.join(f'{r}/{k}: {z/3600:.2f}h' for (ww,r,k),z in sorted(wpr.items()) if ww==w),predecessors='; '.join(f'{a} {t}+{l}d' for a,b,t,l in links if b==w),logical_critical=crit[w]['critico'],slack=crit[w]['slack_totale']) for w,x in nodes.items()]);
# Progress checkpoints for the unchanged WBS; no extra effort or invented deliverable.
write('reporting_checkpoints.csv',[dict(wbs_id=w,workday=d,date=cal[d],planned_cumulative_hours=sum(int(a['seconds']) for a in plan if a['wbs_id']==w and int(a['workday'])<=d)/3600,checkpoint='review progress, actual deliverable evidence at completion') for w,(s,f) in iv.items() if w in wp for d in list(range(s+10,f,10))+[f]]);
# Cost inventory: previous approved-source estimates, recalculate only date-sensitive quantities.
nh=read('non_human_assignments.csv'); inv={r['resource_id']:r for r in read('non_human_resources.csv')}; nhmonthly=Counter(); details=[]; nhout=[]
def months(a,b):
 y,m=map(int,a[:7].split('-'));out=[]
 while True:
  x=f'{y:04}-{m:02}';out.append(x)
  if x==b[:7]:return out
  y,m=(y+1,1) if m==12 else (y,m+1)
def anch(v):
 mode,w=v.split(':');s,f=iv[w];return str(cal[s+1 if mode=='start' and w in wp else f])
for a in nh:
 a=a.copy();a['start_date']=anch(a['start_anchor']);a['finish_date']=anch(a['finish_anchor']);m=months(a['start_date'],a['finish_date']);amount=a['estimated_cost_eur']; mode=a['allocation_mode']; r=inv[a['resource_id']]
 # Replace historical person IDs with coordination role (owner to be named at walkthrough).
 a['operational_contact']={'NH01':'DEV','NH02':'DEV','NH03':'DEV','NH04':'DEV','NH05':'DEV','NH06':'DEV','NH07':'DEV','NH08':'DEV','NH09':'DEV','NH10':'PM','NH11':'ARC','NH12':'PM','NH13':'ARC','NH14':'ARC'}[a['resource_id']]
 if mode=='calendar_months':
  a['quantity']=str(len(m));amount=str(q(D(a['unit_cost_eur'])*len(m)));a['estimated_cost_eur']=amount
 if not amount:alloc=[('', '', 'TBD; excluded, not zero')]
 elif mode=='calendar_months':alloc=[(x,q(D(a['unit_cost_eur'])*(i+1))-q(D(a['unit_cost_eur'])*i),'Full calendar month') for i,x in enumerate(m)]
 else:alloc=[(m[0],D(amount),'First month of event window; provisional')]
 for x,val,rule in alloc:
  if val!='':nhmonthly[x]+=val
  details.append(dict(month=x,assignment_id=a['assignment_id'],resource_id=a['resource_id'],item=r['name'],amount_eur=val,rule=rule,source=r['source'],source_date=r['source_date']))
 nhout.append(a)
write('non_human_assignments.csv',nhout);write('non_personnel_monthly_detail.csv',details);other=sum(nhmonthly.values());person=money(sum(effort.values()));total=person+other
monthly=[];prev=D(0);running=0;cum=D(0)
for m in months(str(cal[1]),str(cal[n])):
 running+=monthlabor[m];lab=money(running)-prev;prev=money(running);v=lab+nhmonthly[m];cum+=v;monthly.append(dict(mese=m,personale_eur=lab,altri_costi_eur=nhmonthly[m],totale_eur=v,cumulato_eur=cum))
write('budget_mensile.csv',monthly);write('monthly_labor_detail.csv',[dict(month=m,resource_id=r,hours=z/3600,cost_eur_unrounded=D(z)/3600*R) for (m,r),z in sorted(monthres.items())]);
# Cost categories. Unrounded costs allow exact reconciliation; displayed cents may differ by a cent.
write('cost_breakdown.csv',[dict(category=cat,item=x,hours=z/3600,cost_eur=money(z),cost_eur_unrounded=D(z)/3600*R) for cat,group in [('resource',Counter({r:sum(z for (rr,d),z in loads.items() if rr==r) for r in rs})),('WP',wpwork),('phase',phase),('module',mod),('macroarea',Counter({'Administrative (B,E)':mod['B']+mod['E'],'Sports and facilities (C,D)':mod['C']+mod['D'],'Platform and communication (A,F)':mod['A']+mod['F'],'Cross-cutting':mod['-']})),('role',byrole)] for x,z in group.items()]);
write('cost_reconciliation.csv',[dict(item='Task 2 personnel',amount_eur=D('414500.00')),dict(item='WBS 0.3-hour rounding',amount_eur=person-D('414500.00')),dict(item='D6 personnel',amount_eur=person),dict(item='Known non-personnel',amount_eur=other),dict(item='Known planned total (provisional BAC)',amount_eur=total)]);
# Candidate metrics and lower bounds.
initex=sum(max(0,h-cap[r]/3600) for (r,d),h in initload.items());initdays=len({d for (r,d),h in initload.items() if h>cap[r]/3600+1e-8});initrd=sum(h>cap[r]/3600+1e-8 for (r,d),h in initload.items());initpeople=len({r for (r,d),h in initload.items() if h>cap[r]/3600+1e-8});peak=max(sum(loads[r,d] for r in rs)/27360 for d in range(1,n+1));initpeak=max(sum(initload[r,d] for r in rs)/7.6 for d in range(1,initial_n+1));lbteam=math.ceil(sum(effort.values())/sum(cap.values()));lbpm=math.ceil(byrole['PM']/cap['PM01']);mind={w:max(1,math.ceil(effort[w]/(limits[w]*27360)),max(math.ceil(rolework[w,k]*min_primary(w,k)/sum(cap[r] for r in rs if rs[r]==k)) for k in wp[w]['ruoli'].split('+'))) for w in wp}|{w:0 for w in ms};lbcp=cpm(mind,links)[1];
write('lower_bounds.csv',[dict(bound='Aggregate labor capacity',days=lbteam,formula='ceil(total hours / (6.7*7.6))'),dict(bound='PM exclusive capacity',days=lbpm,formula='ceil(PM effort / 5.32)'),dict(bound='Relaxed logical CPM',days=lbcp,formula='CPM with minimum WP durations from parallelism and primary skill quotas'),dict(bound='Combined lower bound',days=max(lbteam,lbpm,lbcp),formula='max of valid bounds')]);
strict=json.loads((O/'solver_summary.json').read_text())['strict_duration']; deadline=dt.date(2028,9,1);thresh=sum(lavorativo(dt.date(2027,2,1)+dt.timedelta(days=i)) for i in range((deadline-dt.date(2027,2,1)).days));earlythresh=sum(lavorativo(dt.date(2026,10,20)+dt.timedelta(days=i)) for i in range((deadline-dt.date(2026,10,20)).days));
write('scenario_comparison.csv',[dict(scenario='Task 2 nominal',days=354,months=17.7,start=cal[1],finish=cal[354],overload_h='',status='estimation'),dict(scenario='Part B / uniform K3 initial',days=initial_n,months=initial_n/20,start=cal[1],finish=cal[initial_n],overload_h=round(initex,2),status='not feasible'),dict(scenario='D5.3 Base (historical)',days=471,months=23.55,start=cal[1],finish='2029-01-18',overload_h=0,status='misses season'),dict(scenario='D6 flexible selected',days=n,months=n/20,start=cal[1],finish=cal[n],overload_h=0,status='A' if n<=354 else 'B' if n<=thresh else 'C/D'),dict(scenario='D6 stricter primary shares',days=strict,months=strict/20,start=cal[1],finish=cal[strict],overload_h=0,status='sensitivity, not selected'),dict(scenario='D6 early start (not proposed for approval)',days=n,months=n/20,start=calearly[1],finish=calearly[n],overload_h=0,status='calendar-only counterfactual')]);
metrics=dict(days=n,months=n/20,finish=str(cal[n]),start=str(cal[1]),nominal_finish=str(cal[354]),season_limit=thresh,early_limit=earlythresh,season_margin=thresh-n,initial_days=initial_n,initial_finish=str(cal[initial_n]),initial_overload=round(initex,2),initial_resource_days=initrd,initial_people=initpeople,initial_project_days=initdays,initial_peak_fte=round(initpeak,3),peak_fte=round(peak,3),utilization=sum(effort.values())/(sum(cap.values())*n),personnel=float(person),other=float(other),total=float(total),strict_days=strict,strict_finish=str(cal[strict]),lower_bound=max(lbteam,lbpm,lbcp),team_bound=lbteam,pm_bound=lbpm,logical_bound=lbcp,logical_finish=logical_finish,critical_wp=sum(crit[w]['critico']=='si' for w in wp),secondary_hours=sum(z for (r,k),z in rk.items() if rs[r]!=k)/3600,role_stream_count=len(rolework),historical_days=471,early_finish=str(calearly[n]))
(O/'metrics.json').write_text(json.dumps(metrics,indent=2));print(metrics)
# Figures (data-derived; no imitation of MS Project)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'});colors={'I':'#567B99','E':'#407F78','C':'#7C6B97','T':'#9A7551'}
def save(fig,name):fig.tight_layout();fig.savefig(F/(name+'.png'),dpi=185,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(11,4));x=np.arange(1,max(n,initial_n)+1);a=[sum(initload[r,d] for r in rs)/7.6 for d in x];b=[sum(loads[r,d] for r in rs)/27360 for d in x];ax.plot(x,a,color='#a44b43',lw=1,label='Initial demand');ax.plot(x,b,color='#28634e',lw=1.2,label='Levelled demand');ax.axhline(6.7,color='#3d4040',ls='--',label='6.7 FTE capacity');ax.set(xlabel='Working day',ylabel='FTE',title='Initial versus levelled resource demand');ax.legend(ncol=3,frameon=False);save(fig,'aggregate_histograms')
fig,axs=plt.subplots(4,2,figsize=(12,9),sharex=True);axs=axs.flat
for i,r in enumerate(rs):
 ax=axs[i];ax.plot(x,[initload[r,d] for d in x],lw=.8,color='#a44b43',label='Initial');ax.plot(x,[loads[r,d]/3600 for d in x],lw=.8,color='#28634e',label='Final');ax.axhline(cap[r]/3600,ls='--',color='#555555',lw=.8);ax.set_title(r);ax.set_ylabel('h/day');ax.grid(axis='y',alpha=.15)
axs[7].axis('off');axs[0].legend(frameon=False);save(fig,'individual_histograms')
fig,ax=plt.subplots(figsize=(10,3.6));ex=[sum(max(0,initload[r,d]-cap[r]/3600) for r in rs) for d in x];ax.bar(x,ex,color='#a44b43',width=1,label='Initial overload');ax.plot(x,[0]*len(x),color='#28634e',lw=2,label='Levelled: zero');ax.set(xlabel='Working day',ylabel='Excess hours/day');ax.legend(frameon=False);save(fig,'overallocations')
fig,ax=plt.subplots(figsize=(10,4));its=['1.1','2.1','2.2','3.1','3.2','3.3','4.1','4.2'];labels=['I1','E1','E2','C1','C2','C3','T1','T2']
for i,it in enumerate(its):
 for j,ivv in enumerate([initial,iv]):
  s=min(v[0] for w,v in ivv.items() if w.startswith(it+'.'));f=max(v[1] for w,v in ivv.items() if w.startswith(it+'.'));ax.barh(i+(-.16 if j==0 else .16),f-s,left=s,height=.29,color='#cbd2cf' if j==0 else colors[nodes[next(w for w in nodes if w.startswith(it+'.'))]['fase']]);
ax.set_yticks(range(8),labels);ax.invert_yaxis();ax.axvline(354,ls='--',color='#96743b',label='Task 2: 354d');ax.axvline(thresh,ls=':',color='#a44b43',label='Season: 379d');ax.set(xlabel='Working days from start (gray = initial; colored = leveled)',xlim=(0,390));ax.legend(frameon=False,loc='upper right');save(fig,'iteration_gantt')
fig,ax=plt.subplots(figsize=(16,20));keys=sorted(nodes,key=lambda w:tuple(map(int,w.split('.'))))
for i,w in enumerate(keys):
 for j,ivv in enumerate([initial,iv]):
  s,f=ivv[w];color='#cbd2cf' if j==0 else '#a44b43' if crit[w]['critico']=='si' else colors[nodes[w]['fase']];yy=i+(-.15 if j==0 else .15)
  if w in ms:ax.scatter(f,yy,marker='D',color=color,s=18)
  else:ax.barh(yy,f-s,left=s,color=color,height=.28)
ax.set_yticks(range(len(keys)),[w+'  '+nodes[w]['nome'] for w in keys],fontsize=8);ax.invert_yaxis();ax.axvline(354,color='#96743b',ls='--');ax.axvline(thresh,color='#a44b43',ls=':');ax.set(xlabel='Working days (gray initial; red logical critical; diamonds milestones)',title='Detailed Gantt | Delivery 6');ax.grid(axis='x',alpha=.15);fig.tight_layout();fig.savefig(F/'gantt_full.pdf');save(fig,'gantt_full')
fig,ax=plt.subplots(figsize=(9,3.7));xx=list(range(len(monthly)));yy=[float(r['cumulato_eur'])/1000 for r in monthly];ax.plot(xx,yy,marker='o',lw=2,color='#28634e');ax.fill_between(xx,yy,alpha=.1,color='#28634e');ax.set_xticks(xx[::2],[monthly[i]['mese'] for i in xx[::2]],rotation=30);ax.set(ylabel='Cumulative known cost (kEUR)',xlabel='Calendar month');ax.grid(axis='y',alpha=.2);ax.annotate(f'{float(total)/1000:.2f} kEUR',(xx[-1],yy[-1]),xytext=(-85,-25),textcoords='offset points');save(fig,'cost_curve')
fig,ax=plt.subplots(figsize=(9,3.7));v=[471,n,strict,354];ax.barh(['D5.3 Base','D6 flexible','D6 stricter','Task 2 target'],v,color=['#a44b43','#28634e','#8e9c92','#b9a16d']);ax.invert_yaxis();ax.axvline(thresh,color='#a44b43',ls=':');ax.set(xlabel='Working days',xlim=(0,520));[ax.text(a+5,i,str(a),va='center') for i,a in enumerate(v)];save(fig,'duration_comparison')
# XML snapshot. Retain original WBS and dependencies, encode daily work at exact second precision.
ns='http://schemas.microsoft.com/project';ET.register_namespace('',ns);tag=lambda k:f'{{{ns}}}{k}'
def add(e,k,v):a=ET.SubElement(e,tag(k));a.text=str(v);return a
def duration(z):z=int(z);return f'PT{z//3600}H{z%3600//60}M{z%60}S'
root=ET.Element(tag('Project'))
for k,v in [('SaveVersion',14),('Name','Task3 Delivery6'),('Title','Part C - leveled candidate'),('ScheduleFromStart',1),('StartDate',str(cal[1])+'T09:00:00'),('FinishDate',str(cal[n])+'T17:36:00'),('CalendarUID',1),('DefaultStartTime','09:00:00'),('DefaultFinishTime','17:36:00'),('MinutesPerDay',456),('MinutesPerWeek',2280),('DaysPerMonth',20),('DurationFormat',7),('WorkFormat',2),('NewTasksAreManual',1)]:add(root,k,v)
# Calendar from the exact source XML, including collective closures and holidays.
orig=ET.parse(I/'piano_iniziale.xml').getroot();root.append(orig.find(tag('Calendars')))
fixed=Counter()
for a in nhout:
 if a['estimated_cost_eur']:fixed[a['cost_anchor_wp']]+=D(a['estimated_cost_eur'])
taskel=ET.SubElement(root,tag('Tasks'));uid={r['wbs_id']:i for i,r in enumerate(wbs,1)}
for row in wbs:
 w=row['wbs_id'];e=ET.SubElement(taskel,tag('Task'));summary=row['tipo']=='summary';mil=w in ms;ss,ff=iv[w] if w in iv else (min(s for k,(s,f) in iv.items() if k.startswith(w+'.')),max(f for k,(s,f) in iv.items() if k.startswith(w+'.')));work=effort.get(w,0) if not summary else sum(z for k,z in effort.items() if k.startswith(w+'.'));st=str(cal[ff] if mil else cal[ss+1])+('T17:36:00' if mil else 'T09:00:00');fn=str(cal[ff])+'T17:36:00';fc=sum(v for k,v in fixed.items() if k.startswith(w+'.')) if summary else fixed[w];cost=money(work)+fc
 for k,v in [('UID',uid[w]),('ID',uid[w]),('Name',row['nome']),('Type',1),('WBS',w),('OutlineNumber',w),('OutlineLevel',row['livello']),('Start',st),('Finish',fn),('Duration',duration((ff-ss)*27360)),('DurationFormat',7),('Work',duration(work)),('Milestone',int(mil)),('Summary',int(summary)),('Critical',int(not summary and crit[w]['critico']=='si')),('FixedCost',fc if not summary else 0),('Cost',cost),('RemainingWork',duration(work)),('ConstraintType',0),('CalendarUID',1),('Notes',row['descrizione']+' | Delivery 6; CSV authoritative')]:add(e,k,v)
 for a,b,t,l in links:
  if b==w:
   pred=ET.SubElement(e,tag('PredecessorLink'))
   for k,v in [('PredecessorUID',uid[a]),('Type',{'FF':0,'FS':1,'SS':3}[t]),('CrossProject',0),('LinkLag',l*4560),('LagFormat',7)]:add(pred,k,v)
 # Modern MSPDI manual scheduling preserves external dates; native import pending.
 if not summary:
  for k,v in [('Manual',1),('ManualStart',st),('ManualFinish',fn),('ManualDuration',duration((ff-ss)*27360))]:add(e,k,v)
resel=ET.SubElement(root,tag('Resources'));ruid={r:i for i,r in enumerate(rs,1)}
for r,i in ruid.items():
 e=ET.SubElement(resel,tag('Resource'))
 for k,v in [('UID',i),('ID',i),('Name',r),('Type',1),('MaxUnits',cap[r]/27360),('StandardRate',str(R)),('StandardRateFormat',2),('CalendarUID',1)]:add(e,k,v)
asel=ET.SubElement(root,tag('Assignments'))
for i,((w,r),dd) in enumerate(sorted(per.items()),1):
 e=ET.SubElement(asel,tag('Assignment'));z=sum(dd.values());s,f=min(dd),max(dd)
 for k,v in [('UID',i),('TaskUID',uid[w]),('ResourceUID',ruid[r]),('Cost',str(D(z)/3600*R)),('Finish',str(cal[f])+'T17:36:00'),('RemainingWork',duration(z)),('Start',str(cal[s])+'T09:00:00'),('Units',z/((f-s+1)*27360)),('Work',duration(z)),('WorkContour',8)]:add(e,k,v)
 for d,h in sorted(dd.items()):
  t=ET.SubElement(e,tag('TimephasedData'))
  for k,v in [('Type',1),('UID',i),('Start',str(cal[d])+'T09:00:00'),('Finish',str(cal[d])+'T17:36:00'),('Unit',2),('Value',duration(h))]:add(t,k,v)
ET.indent(root);ET.ElementTree(root).write(P/'piano_baseline.xml',encoding='utf-8',xml_declaration=True)
