"""D6: event order MILP, adapted from D5.3. Block lengths integer days, work continuous; exact seconds via rounding flow."""
import csv,json,math,random,datetime as dt,sys
from pathlib import Path
from collections import defaultdict,Counter
import numpy as np, networkx as nx
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import coo_matrix
from calendario import lavorativo
from cpm import cpm
P=Path(__file__).resolve().parents[1]; I=P/'input'; O=P/'dati'
def read(name,folder=I):
 with (folder/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(name,rows):
 rows=list(rows)
 if rows:
  with (O/name).open('w',newline='',encoding='utf-8') as f:
   wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
wbs=read('wbs.csv');wp={r['wbs_id']:r for r in wbs if r['tipo']=='wp'};ms={r['wbs_id']:r for r in wbs if r['tipo']=='milestone'};nodes={**wp,**ms};effort={r['wbs_id']:round(float(r['effort_ore'])*3600) for r in read('stime.csv')};deps=read('dipendenze.csv');links=[(r['da'],r['a'],r['tipo'],int(r['lag_gg'])) for r in deps];base={r['wbs_id']:r for r in read('cpm.csv')};nominal={r['wbs_id']:int(r['durata_gg']) for r in read('stime.csv')}
rs={'PM01':'PM','ARC01':'ARC','ARC02':'ARC','DEV01':'DEV','DEV02':'DEV','DEV03':'DEV','TST01':'TST'};cap={r:19152 if r=='PM01' else 27360 for r in rs};skills={'PM':{'PM'},'ARC':{'ARC','DEV'},'DEV':{'ARC','DEV','TST'},'TST':{'TST'}};rate=5000/152
starts={r['a']:r['da'] for r in deps if r['motivo']=='Management of the iteration starts with the iteration'};ends={r['a']:r['da'] for r in deps if r['motivo']=='Management of the iteration ends with its last work package (level of effort)'}
old=defaultdict(Counter);rolemap={'ANA':'ARC','ARC':'ARC','BED':'DEV','FED':'DEV','DBA':'DEV','OPS':'DEV','PM':'PM','TST':'TST'}
for a in read('assegnazioni_D53.csv'):old[a['wbs_id']][rolemap[a['id_ruolo']]]+=round(float(a['ore'])*3600)
rolework={};modules={'3.1.2','3.1.3','3.2.2','3.2.3','3.3.2','3.3.4','3.3.5'}
for w in wp:
 roles=wp[w]['ruoli'].split('+');v=old[w].copy()
 if w in modules:v=Counter(ARC=round(effort[w]*.2),DEV=effort[w]-round(effort[w]*.2))
 assert set(v)==set(roles) and sum(v.values())==effort[w],(w,v,roles)
 for k,h in v.items():rolework[w,k]=h
limits={w:(4 if w in modules or w in {'3.1.4','3.2.4','3.3.6'} else 3 if w in {'2.2.3','2.2.4','4.1.2','4.2.1','3.3.7'} else 1 if len(wp[w]['ruoli'].split('+'))==1 else 2) for w in wp}
for w in ['2.1.2','1.1.2']:limits[w]=2
for w in ['1.1.7','3.3.8','4.2.3']:limits[w]=1
def min_primary(w,k,strict=False):
 if k=='PM' or (w=='4.2.3' and k=='TST') or (w=='2.1.12' and k=='ARC'):return 1
 if k=='ARC':return .80 if strict else (.75 if w in {'1.1.3','2.1.16','2.1.17','2.2.3','2.1.18','2.2.7'} else .60)
 if k=='TST':return .75 if strict else (.70 if w in {'2.1.18','2.2.5','4.1.3'} else .40)
 return .85 if strict else .65
def allowed(w,k,r):return k in skills[rs[r]] and not (min_primary(w,k)==1 and rs[r]!=k)
parent={(w,t):(w,t) for w in nodes for t in ('S','F')}
def root(x):
 while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
 return x
def union(a,b):parent[root(b)]=root(a)
for w in ms:union((w,'S'),(w,'F'))
for w in starts:union((w,'S'),(starts[w],'F'));union((w,'F'),(ends[w],'F'))
for w,pre in [('2.1.12','1.1.9'),('2.1.11','2.1.10'),('2.1.15','2.1.2'),('3.2.3','3.1.5')]:union((w,'S'),(pre,'F'))
union(('2.2.7','F'),('2.2.8','S'));union(('3.3.7','F'),('3.3.9','F'))
E=[((w,'S'),(w,'F'),max(1,math.ceil(effort[w]/(limits[w]*27360)))) for w in wp]+[((a,'S' if t=='SS' else 'F'),(b,'F' if t=='FF' else 'S'),l) for a,b,t,l in links]
while True:
 g=nx.DiGraph();g.add_nodes_from({root(x) for x in parent});g.add_edges_from((root(a),root(b)) for a,b,l in E if root(a)!=root(b));cc=[z for z in nx.strongly_connected_components(g) if len(z)>1]
 if not cc:break
 for z in cc:
  assert not any(l>0 and root(a) in z and root(b) in z for a,b,l in E)
  q=sorted(z)
  for x in q[1:]:union(q[0],x)
roots=sorted({root(x) for x in parent});edges=[(root(a),root(b),l) for a,b,l in E if root(a)!=root(b)];g=nx.DiGraph();g.add_nodes_from(roots);g.add_edges_from((a,b) for a,b,l in edges);first=root(('1.1.1','S'))
for x in roots:
 if x!=first:g.add_edge(first,x)
assert nx.is_directed_acyclic_graph(g)
ref=defaultdict(list)
for w,t in parent:ref[root((w,t))].append(int(base[w]['ES'])-1 if t=='S' else int(base[w]['EF']))
ref={x:sum(v)/len(v) for x,v in ref.items()}
def solve(order,strict=False,limit=2):
 pos={x:i for i,x in enumerate(order)};nb=len(order)-1;rows=[];cols=[];vals=[];lo=[];hi=[];pairs=[];byjob=defaultdict(list);byrb=defaultdict(list);bywb=defaultdict(list);primary=defaultdict(list)
 def con(c,l,h):
  i=len(lo);lo.append(l);hi.append(h)
  for j,v in c.items():rows.append(i);cols.append(j);vals.append(v)
 def block(a,b):return {i:1 for i in range(pos[a],pos[b])}
 for a,b,l in edges:
  if l:con(block(a,b),l,np.inf)
 sp=root(('2.1.14','S'));later=max([root(('2.1.2','F')),root(('2.1.13','F'))],key=lambda x:pos[x]);con(block(later,sp),0,0)
 for (w,k),h in rolework.items():
  for b in range(pos[root((w,'S'))],pos[root((w,'F'))]):
   for r in rs:
    if not allowed(w,k,r):continue
    ix=nb+len(pairs);pairs.append((w,k,r,b));byjob[w,k].append(ix);byrb[r,b].append(ix);bywb[w,b].append(ix)
    if rs[r]==k:primary[w,k].append(ix)
 for j,h in rolework.items():
  con({i:1 for i in byjob[j]},h/3600,h/3600);con({i:1 for i in primary[j]},h/3600*min_primary(*j,strict)+(.025 if min_primary(*j,strict)<1 else 0),np.inf)
 for (r,b),ids in byrb.items():con({**{i:1 for i in ids},b:-cap[r]/3600},-np.inf,0)
 for (w,b),ids in bywb.items():
  con({**{i:1 for i in ids},b:-limits[w]*7.6},-np.inf,0);con({**{i:1 for i in ids},b:-1},0,np.inf)
 for (w,b),ids in bywb.items():
  lead='TST' if w in {'2.1.18','2.2.5','3.1.4','3.2.4','3.3.6','4.1.3','4.2.3'} else 'ARC' if w in {'1.1.3','2.1.16','2.1.17','2.2.3','2.2.7'} else None
  if lead:
   con({**{i:1 for i in ids if pairs[i-nb][1]==lead and rs[pairs[i-nb][2]]==lead},b:-.51},0,np.inf)
 for a,b,t,l in links:
  if t=='SS' and l>0 and a in wp:
   ix=[i for i in range(nb,len(pairs)+nb) if pairs[i-nb][0]==a and pairs[i-nb][3]<pos[root((b,'S'))]];con({i:1 for i in ix},effort[a]/3600*(.20 if l>=10 else .10),np.inf)
 m=nb+len(pairs);mat=coo_matrix((vals,(rows,cols)),shape=(len(lo),m)).tocsc();res=milp(np.r_[np.ones(nb),np.zeros(m-nb)],integrality=np.r_[np.ones(nb),np.zeros(m-nb)],bounds=Bounds(np.zeros(m),np.r_[np.full(nb,500),np.full(m-nb,np.inf)]),constraints=LinearConstraint(mat,lo,hi),options={'time_limit':limit,'mip_rel_gap':.003})
 if res.x is None:return None
 lens=np.rint(res.x[:nb]).astype(int);bd=np.r_[0,np.cumsum(lens)];iv={w:(int(bd[pos[root((w,'S'))]]),int(bd[pos[root((w,'F'))]])) for w in nodes}
 return int(bd[-1]),iv,[(w,k,r,b,max(0,h)*3600) for (w,k,r,b),h in zip(pairs,res.x[nb:]) if h>1e-8],bd,str(res.message),getattr(res,'mip_gap',None)
def search(strict=False,trials=24):
 best=None;log=[];seen=set()
 for q in range(trials):
  rng=random.Random(20261130+q);noise=[0,3,6,12,20,35][q%6] if q else 0;priority={x:ref[x]+rng.uniform(-noise,noise) for x in roots};order=tuple(nx.lexicographical_topological_sort(g,key=lambda x:(priority[x],x)))
  if order in seen:continue
  seen.add(order);res=solve(order,strict,1.5);log.append(dict(strict=strict,trial=q,noise=noise,duration=res[0] if res else '',status=res[4] if res else 'no incumbent',gap=res[5] if res else ''))
  if res and (best is None or res[0]<best[0]):best=res;print('incumbent',strict,q,best[0],flush=True)
 return best,log
def daily(res):
 n,iv,alloc,bd,*_=res;f=nx.DiGraph();flo=Counter();raw={};rem=Counter(rolework);avail=Counter({(r,d):cap[r] for r in rs for d in range(1,n+1)})
 for w,k,r,b,h in alloc:
  length=bd[b+1]-bd[b]
  if not length:continue
  for d in range(bd[b]+1,bd[b+1]+1):
   key=w,k,r,int(d);v=h/length;raw[key]=v;z=math.floor(v+1e-7);flo[key]=z;rem[w,k]-=z;avail[r,int(d)]-=z
 assert min(rem.values())>=0 and min(avail.values())>=0
 # Binary rounding preserves role effort, individual capacity and WP/day caps simultaneously.
 keys=[key for key,v in raw.items() if v-flo[key]>1e-6];groups=defaultdict(list);used=Counter()
 for (w,k,r,d),z in flo.items():used[w,d]+=z
 for i,(w,k,r,d) in enumerate(keys):
  groups['j',w,k].append(i);groups['r',r,d].append(i);groups['w',w,d].append(i)
 rr=[];cc=[];lo=[];hi=[]
 for group,ids in groups.items():
  typ,a,b=group;ix=len(lo);rr.extend([ix]*len(ids));cc.extend(ids)
  if typ=='j':lo.append(rem[a,b]);hi.append(rem[a,b])
  elif typ=='r':lo.append(0);hi.append(avail[a,b])
  else:lo.append(0);hi.append(limits[a]*27360-used[a,b])
 for j,h in rem.items():assert not h or ('j',*j) in groups
 if keys:
  mat=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(lo),len(keys))).tocsc()
  sol=milp(np.array([1-(raw[k]-flo[k]) for k in keys]),integrality=np.ones(len(keys)),bounds=Bounds(0,1),constraints=LinearConstraint(mat,lo,hi),options={'time_limit':15})
  assert sol.x is not None,sol.message
  for k,z in zip(keys,np.rint(sol.x).astype(int)):flo[k]+=int(z)
 return [(w,k,r,d,z) for (w,k,r,d),z in flo.items() if z>0]

def dates(start,n=700):
 d=dt.date.fromisoformat(start);out=[d-dt.timedelta(days=1)]
 while len(out)<=n:
  if lavorativo(d):out.append(d)
  d+=dt.timedelta(days=1)
 return out
if __name__=='__main__':
 best,log=search(False,int(sys.argv[1]) if len(sys.argv)>1 else 24);assert best
 strict,log2=search(True,6);write('optimization_trials.csv',log+log2)
 n,iv,_,_,status,gap=best;plan=daily(best);cal=dates('2027-02-01')
 write('risorse.csv',[dict(id_ruolo=k,ruolo={'PM':'Project Manager','ARC':'Architect / Analyst','DEV':'Developer','TST':'Tester'}[k],tipo='limitata',quantita=list(rs.values()).count(k),disponibilita_pct=70 if k=='PM' else 100,costo_ora=rate) for k in ['PM','ARC','DEV','TST']]);write('risorse_individuali.csv',[dict(id_risorsa=r,id_ruolo=k,disponibilita_pct=70 if k=='PM' else 100,ore_giorno=cap[r]/3600,costo_ora=rate) for r,k in rs.items()]);write('competenze.csv',[dict(id_risorsa=r,id_ruolo=k,livello='primary' if k==v else 'secondary') for r,v in rs.items() for k in sorted(skills[v])]);write('role_effort.csv',[dict(wbs_id=w,role=k,hours=h/3600,min_primary=min_primary(w,k),parallel_fte_limit=limits[w]) for (w,k),h in rolework.items()]);write('piano_livellato.csv',[dict(wbs_id=w,name=nodes[w]['nome'],type=nodes[w]['tipo'],start_boundary=s,finish_boundary=f,start_workday=s+1 if w in wp else f,finish_workday=f,start_date=cal[s+1] if w in wp else cal[f],finish_date=cal[f],duration_days=f-s,effort_hours=effort.get(w,0)/3600) for w,(s,f) in sorted(iv.items())]);write('daily_assignments.csv',[dict(wbs_id=w,id_ruolo=k,id_risorsa=r,workday=d,date=cal[d],seconds=z,hours=z/3600) for w,k,r,d,z in sorted(plan)])
 if strict:
  sn,siv,*_=strict;sp=daily(strict);write('sensitivity_strict.csv',[dict(wbs_id=w,start_boundary=s,finish_boundary=f,effort_hours=effort.get(w,0)/3600) for w,(s,f) in sorted(siv.items())]);write('sensitivity_strict_daily.csv',[dict(wbs_id=w,id_ruolo=k,id_risorsa=r,workday=d,seconds=z) for w,k,r,d,z in sorted(sp)])
 (O/'solver_summary.json').write_text(json.dumps(dict(duration=n,status=status,gap_within_order=gap,strict_duration=strict[0] if strict else None,number_of_orders=len(log),capacity_fte=6.7),indent=2))
