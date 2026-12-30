"""Scores, uncertainty, reliability, discrimination, correlations -> results.json"""
import json,glob,csv,sys,warnings
import numpy as np
from scipy import stats
warnings.filterwarnings('ignore')
rng=np.random.default_rng(20261229)
KS=['melamed','seridei','igros','shalom_messas','ovadia','tzitz','shternbuch','auerbach','uziel','grodzenski']; NEW=KS[7:]; QS=[f'Q{i}' for i in range(1,16)]
main=[];dbl=[];exc=[]
anch=[]
for p in sorted(glob.glob('evidence/codes/[012]*.json')):
    d=json.load(open(p,encoding='utf8')); n=int(p[-7:-5]); exc+=[dict(e,coder=n) for e in d.get('excluded',[])]
    for it in d['items']:
        it['coder']=n
        # 13, 14, 22 are blind second readings; in 16-21 the teshuvot of the first seven are unmarked repeats (anchors)
        (dbl if n in(13,14,22) else anch if 16<=n<=21 and it['posek'] not in NEW else main).append(it)
seen={}
for it in main: seen.setdefault((it['posek'],it['vol'],it['siman']),[]).append(it)
dup=[k for k,v in seen.items() if len(v)>1]
if dup: print('DUPLICATE',dup)
main=[v[0] for v in seen.values() if not (v[0]['posek']=='shternbuch' and v[0]['n'] in(4,9,23))]
V=lambda it,q:it['codes'][q]['v']
def arr(k,q): return np.array([V(i,q) for i in main if i['posek']==k and V(i,q) is not None],float)
R={'n':{k:sum(i['posek']==k for i in main) for k in KS},'scores':{},'disc':{},'excluded':exc}
for q in QS:
    R['scores'][q]={}
    for k in KS:
        a=arr(k,q)
        if len(a)==0: R['scores'][q][k]=dict(n=0,m=None);continue
        b=rng.choice(a,(4000,len(a))).mean(1)*2.5
        R['scores'][q][k]=dict(n=len(a),m=round(a.mean()*2.5,2),lo=round(np.percentile(b,2.5),2),hi=round(np.percentile(b,97.5),2),dist=[int((a==v).sum()) for v in range(5)])
    g=[arr(k,q) for k in KS]; g=[x for x in g if len(x)>1]; al=np.concatenate(g); gm=al.mean()
    ssb=sum(len(x)*(x.mean()-gm)**2 for x in g); sst=((al-gm)**2).sum(); dfb=len(g)-1; dfw=len(al)-len(g)
    msw=(sst-ssb)/dfw; H=stats.kruskal(*g) if al.std()>0 else None
    R['disc'][q]=dict(N=len(al),eta2=round(ssb/sst,3) if sst else 0,omega2=round(max(0,(ssb-dfb*msw)/(sst+msw)),3) if sst else 0,p=float(H.pvalue) if H else 1.0)
# Holm correction
ps=sorted(QS,key=lambda q:R['disc'][q]['p']); run=0
for i,q in enumerate(ps): run=max(run,min(1,R['disc'][q]['p']*(len(ps)-i))); R['disc'][q]['holm']=run
# reliability
def qwk(x,y,k=5):
    O=np.zeros((k,k))
    for a,b in zip(x,y):O[int(a),int(b)]+=1
    W=np.array([[(i-j)**2 for j in range(k)] for i in range(k)])/16; E=np.outer(O.sum(1),O.sum(0))/O.sum()
    return None if (W*E).sum()==0 else 1-(W*O).sum()/(W*E).sum()
R['rel']={}; M={(i['posek'],i['vol'],i['siman']):i for i in main}; pairs=[(M[(d['posek'],d['vol'],d['siman'])],d) for d in dbl if (d['posek'],d['vol'],d['siman']) in M]
R['npairs']=len(pairs)
for q in QS:
    P=[(V(a,q),V(b,q)) for a,b in pairs]; na=np.mean([(x is None)==(y is None) for x,y in P]) if P else None
    P=[(x,y) for x,y in P if x is not None and y is not None]
    if P:
        x,y=np.array(P,float).T; R['rel'][q]=dict(n=len(P),exact=round(np.mean(x==y),2),within1=round(np.mean(abs(x-y)<=1),2),kappa=None if qwk(x,y) is None else round(qwk(x,y),2),na=round(float(na),2))
# anchors: do the second-round readers score like the first round?
R['anchor']={}; ap=[(M[(d['posek'],d['vol'],d['siman'])],d) for d in anch if (d['posek'],d['vol'],d['siman']) in M]; R['nanchor']=len(ap)
for q in QS:
    P=[(V(a,q),V(b,q)) for a,b in ap]; P=[(x,y) for x,y in P if x is not None and y is not None]
    if len(P)>3:
        x,y=np.array(P,float).T; R['anchor'][q]=dict(n=len(P),exact=round(np.mean(x==y),2),within1=round(np.mean(abs(x-y)<=1),2),kappa=None if qwk(x,y) is None else round(qwk(x,y),2),bias=round(float(np.mean(y-x))*2.5,2))
# Q16, practice against the books: its own cases, two blind scores each on 0-5; posek score = mean x 2
import os
def q16():
    C={c['id']:c for c in json.load(open('evidence/q16/cases.json',encoding='utf8'))}; S={i:{} for i in C}
    for f,slot in(('A1','a'),('A2','a'),('B1','b'),('B2','b'),('lateA','a'),('C','b')):
        if not os.path.exists(f'evidence/q16/{f}.json'): print('Q16 missing',f); continue
        for i in json.load(open(f'evidence/q16/{f}.json',encoding='utf8'))['items']: S[i['id']][slot]=dict(v=i['v'],fit=i.get('fit','yes'),fit_why=i.get('fit_why',''),he=i.get('he',''),why=i.get('why',''),dir=i.get('dir',''),by=f)
    for f in('n1','n2','n3'):
        if not os.path.exists(f'evidence/q16/{f}.json'): continue
        for i in json.load(open(f'evidence/q16/{f}.json',encoding='utf8'))['items']:
            c=next(c for c in C.values() if (c['posek'],c['vol'],c['siman'])==(i['posek'],i['vol'],i['siman'])); S[c['id']]['a']=dict(v=i['v'],fit='yes',fit_why='',he=i['he'],why=i['why'],dir=i['dir'],by=f)
    out=[]
    for i,c in C.items():
        s=S[i]
        if len(s)<2: continue
        fits={s['a']['fit'],s['b']['fit']}; drop='no' in fits and 'yes' not in fits
        out.append(dict(id=i,k=c['posek'],vol=c['vol'],siman=c['siman'],practice=c['practice'],against=c['against'],a=s['a'],b=s['b'],m=(s['a']['v']+s['b']['v'])/2,drop=drop,dir=s['a']['dir'] or s['b']['dir']))
    return out
Q16=q16(); R['q16cases']=Q16; K16=[c for c in Q16 if not c['drop']]
R['scores']['Q16']={}
for k in KS:
    a=np.array([c['m'] for c in K16 if c['k']==k],float)
    if len(a)==0: R['scores']['Q16'][k]=dict(n=0,m=None); continue
    b=rng.choice(a,(4000,len(a))).mean(1)*2
    R['scores']['Q16'][k]=dict(n=len(a),m=round(a.mean()*2,2),lo=round(np.percentile(b,2.5),2),hi=round(np.percentile(b,97.5),2),dist=[int(((a>=v-.25)&(a<v+.75)).sum()) for v in range(6)],
        lenient=None if not any(c['k']==k and c['dir']=='lenient' for c in K16) else round(float(np.mean([c['m'] for c in K16 if c['k']==k and c['dir']=='lenient']))*2,2),nl=sum(c['k']==k and c['dir']=='lenient' for c in K16),
        strict=None if not any(c['k']==k and c['dir']=='strict' for c in K16) else round(float(np.mean([c['m'] for c in K16 if c['k']==k and c['dir']=='strict']))*2,2),ns=sum(c['k']==k and c['dir']=='strict' for c in K16))
g=[np.array([c['m'] for c in K16 if c['k']==k]) for k in KS]; g=[x for x in g if len(x)>=8]
if len(g)>1:
    al=np.concatenate(g); gm=al.mean(); ssb=sum(len(x)*(x.mean()-gm)**2 for x in g); sst=((al-gm)**2).sum(); H=stats.kruskal(*g)
    R['disc']['Q16']=dict(N=len(al),eta2=round(ssb/sst,3),omega2=0,p=float(H.pvalue),holm=float(H.pvalue),groups=len(g))
P16=[(c['a']['v'],c['b']['v']) for c in Q16]
if P16:
    x,y=np.array(P16,float).T; O=np.zeros((6,6))
    for a,b in P16:O[int(a),int(b)]+=1
    W=np.array([[(i-j)**2 for j in range(6)] for i in range(6)])/25; E=np.outer(O.sum(1),O.sum(0))/O.sum()
    R['rel']['Q16']=dict(n=len(P16),exact=round(np.mean(x==y),2),within1=round(np.mean(abs(x-y)<=1),2),kappa=round(1-(W*O).sum()/(W*E).sum(),2),na=1.0)
# correlations: across poskim (means) and within posek (teshuvah level, posek-centred)
QA=QS+['Q16']
X=np.array([[R['scores'][q][k]['m'] if R['scores'][q][k]['n']>=5 else np.nan for q in QA] for k in KS],float)
T=np.array([[np.nan if V(i,q) is None else V(i,q) for q in QS] for i in main],float)
C=T.copy()
for k in KS:
    ix=[j for j,i in enumerate(main) if i['posek']==k]; C[ix]-=np.nanmean(C[ix],0)
def cm(Z,f,mn):
    n=Z.shape[1];r=[[None]*n for _ in range(n)];p=[[None]*n for _ in range(n)];N=[[0]*n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            o=~np.isnan(Z[:,a])&~np.isnan(Z[:,b]);N[a][b]=int(o.sum())
            if a!=b and o.sum()>=mn and Z[o,a].std()>1e-9 and Z[o,b].std()>1e-9:
                s=f(Z[o,a],Z[o,b]);r[a][b]=round(float(s[0]),3);p[a][b]=float(s[1])
    return dict(r=r,p=p,n=N)
R['between']=cm(X,stats.pearsonr,6); R['between_s']=cm(X,stats.spearmanr,6); R['within']=cm(C,stats.spearmanr,20)
# posek-by-posek distance on standardized means
CORE=['Q1','Q3','Q4','Q5','Q6','Q7','Q11','Q12','Q13','Q14']
use=[j for j in range(len(QS)) if QS[j] in CORE]; sd=X[:,use].std(0,ddof=1); Z=(X[:,use]-X[:,use].mean(0))/sd
R['dist']=[[round(float(np.sqrt(((a-b)**2).mean())),2) for b in Z] for a in Z]; R['dist_q']=[QS[j] for j in use]
U,S,Vt=np.linalg.svd(Z,full_matrices=False); R['pca']=dict(xy=(U*S)[:,:2].round(3).tolist(),load=Vt[:2].round(3).tolist(),var=(S**2/(S**2).sum())[:3].round(3).tolist(),q=R['dist_q'])
# machine counts
cnt=[r for r in csv.DictReader(open('evidence/counts/counts.csv',encoding='utf-8-sig')) if r['ok']=='1']; R['counts']={}
for k in KS:
    c=[r for r in cnt if r['posek']==k]; g=lambda f:np.array([float(r[f]) for r in c]); W=g('w'); L=np.array([g(f) for f in('tal','rish','code','early','late')]); 
    d=dict(n=len(c),med_words=float(np.median(W)),med_distinct=float(np.median(g('distinct'))),per1k=round(1000*L.sum()/W.sum(),1),share=[round(float(x),3) for x in L.sum(1)/L.sum()])
    for f in('own','tzeruf','hard','min','rej','resp'): d[f]=round(1000*g(f).sum()/W.sum(),2)
    R['counts'][k]=d
B={(r['posek'],r['vol'],r['siman']):r for r in cnt}; conv=[]
for q,f in(('Q3',lambda r:float(r['distinct'])),('Q3',lambda r:sum(float(r[x]) for x in('tal','rish','code','early','late'))/float(r['w'])),('Q1',lambda r:(float(r['tal'])+float(r['rish']))/max(1,sum(float(r[x]) for x in('tal','rish','code','early','late')))),('Q9',lambda r:float(r['min'])/float(r['w'])),('Q11',lambda r:float(r['rej'])),('Q12',lambda r:float(r['tzeruf'])),('Q8',lambda r:float(r['hard']))):
    P=[(V(i,q),f(B[(i['posek'],i['vol'],i['siman'])])) for i in main if V(i,q) is not None and (i['posek'],i['vol'],i['siman']) in B]
    if len(P)>10: s=stats.spearmanr(*zip(*P)); conv.append([q,len(P),round(float(s[0]),2),float(s[1])])
R['conv']=conv

# --- stress tests on correlations
QI={q:i for i,q in enumerate(QS)}
def fdr(ps):
    ps=np.array(ps);o=np.argsort(ps);r=np.empty(len(ps));m=1
    for rank,j in list(enumerate(o,1))[::-1]: m=min(m,ps[j]*len(ps)/rank); r[j]=m
    return r
W=np.array([np.log(float(B[(i['posek'],i['vol'],i['siman'])]['w'])) if (i['posek'],i['vol'],i['siman']) in B else np.nan for i in main])
WC=W.copy()
for k in KS:
    ix=[j for j,i in enumerate(main) if i['posek']==k]; WC[ix]-=np.nanmean(WC[ix])
def partial(a,b):
    o=~np.isnan(a)&~np.isnan(b)&~np.isnan(WC); a,b,c=[stats.rankdata(x[o]) for x in(a,b,WC)]
    ra=a-np.polyval(np.polyfit(c,a,1),c); rb=b-np.polyval(np.polyfit(c,b,1),c); return float(stats.pearsonr(ra,rb)[0])
prs=[]
for a in range(15):
    for b in range(a+1,15):
        r=R['within']['r'][a][b]
        if r is None or R['within']['n'][a][b]<60: continue
        qa,qb=QS[a],QS[b]; X1=[];Y1=[]
        for p1,p2 in pairs:
            for u,v in((p1,p2),(p2,p1)):
                if V(u,qa) is not None and V(v,qb) is not None: X1.append(V(u,qa));Y1.append(V(v,qb))
        same=[(V(u,qa),V(u,qb)) for p in pairs for u in p if V(u,qa) is not None and V(u,qb) is not None]
        rb=R['between']['r'][a][b]; loo=[]
        if rb is not None:
            for d in range(len(KS)):
                z=np.delete(X[:,[a,b]],d,0); z=z[~np.isnan(z).any(1)]; loo.append(round(float(np.corrcoef(z.T)[0,1]),2))
        prs.append(dict(a=qa,b=qb,within=r,n=R['within']['n'][a][b],p=R['within']['p'][a][b],partial=round(partial(C[:,a],C[:,b]),3),between=rb,bp=R['between']['p'][a][b],spear=R['between_s']['r'][a][b],loo=[min(loo),max(loo)] if loo else None,cross=round(float(stats.spearmanr(X1,Y1)[0]),2) if len(X1)>20 else None,same=round(float(stats.spearmanr(*zip(*same))[0]),2) if len(same)>20 else None))
for d,q in zip(prs,fdr([d['p'] for d in prs])): d['fdr']=float(q)
bf=[d for d in prs if d['bp'] is not None]
for d,q in zip(bf,fdr([d['bp'] for d in bf])): d['bfdr']=float(q)
R['pairs']=prs
R['q16cor']=[]
for a,q in enumerate(QS):
    o=~np.isnan(X[:,a])&~np.isnan(X[:,15])
    if o.sum()>=6:
        rr=stats.pearsonr(X[o,a],X[o,15]); sp=stats.spearmanr(X[o,a],X[o,15]); loo=[]
        for d in np.where(o)[0]:
            oo=o.copy(); oo[d]=False; loo.append(round(float(np.corrcoef(X[oo,a],X[oo,15])[0,1]),2))
        R['q16cor'].append(dict(q=q,n=int(o.sum()),r=round(float(rr[0]),2),p=float(rr[1]),spear=round(float(sp[0]),2),loo=[min(loo),max(loo)]))
# coder effects: mean residual by coder after removing posek means
R['coder']={}
for q in QS:
    j=QI[q]; R['coder'][q]={int(c):round(float(np.nanmean([C[m,j] for m,i in enumerate(main) if i['coder']==c]))*2.5,2) for c in sorted({i['coder'] for i in main}) if np.isfinite([C[m,j] for m,i in enumerate(main) if i['coder']==c]).any()}
R['adj']={}
for q in QS:
    j=QI[q]; R['adj'][q]={k:round(float(np.nanmean([T[m,j]*2.5-R['coder'][q].get(i['coder'],0) for m,i in enumerate(main) if i['posek']==k])),2) if R['scores'][q][k]['n'] else None for k in KS}
# spread: how much one posek's own teshuvot differ from each other on each core question (1 = as much as the average posek)
SPQ=[q for q in CORE if q not in('Q5','Q6','Q7')]  # asked of every teshuvah, so the spreads are comparable
sd={q:{k:float(np.std(arr(k,q),ddof=1))*2.5 for k in KS} for q in CORE}
pool={q:float(np.sqrt(np.mean([sd[q][k]**2 for k in KS]))) for q in CORE}
R['spread']={k:dict(index=round(float(np.mean([sd[q][k]/pool[q] for q in CORE])),2),by={q:round(sd[q][k],2) for q in CORE}) for k in KS}
bs={k:[] for k in KS}
for _ in range(1000):
    for k in KS:
        v=[]
        for q in CORE:
            a=arr(k,q); a=rng.choice(a,len(a)); v.append(np.std(a,ddof=1)*2.5/pool[q])
        bs[k].append(np.mean(v))
for k in KS: R['spread'][k].update(lo=round(float(np.percentile(bs[k],2.5)),2),hi=round(float(np.percentile(bs[k],97.5)),2))
R['spread_pool']={q:round(pool[q],2) for q in CORE}
R['levene']={q:float(stats.levene(*[arr(k,q) for k in KS],center='median').pvalue) for q in CORE}
if 'Q16' in R['scores']:
    for k in KS:
        a=np.array([c['m'] for c in K16 if c['k']==k],float)
        R['spread'][k]['q16sd']=None if len(a)<5 else round(float(np.std(a,ddof=1))*2,2)
json.dump(R,open('results.json','w',encoding='utf8'),ensure_ascii=False,default=float)
if __name__=='__main__':
    print(R['n'],'pairs',len(pairs),'anchors',len(ap),'excluded',len(exc)); print('anchor',R['anchor']); print('Q16 vs others',[(d['q'],d['r'],d['loo']) for d in sorted(R['q16cor'],key=lambda d:-abs(d['r']))]); print('     '+' '.join(k[:9].rjust(9) for k in KS)+'   omega2  holm   kappa')
    for q in QA: print(q.ljust(4),' '.join((f"{s['m']:.1f}({s['n']})" if s['n'] else '-').rjust(9) for s in (R['scores'][q][k] for k in KS)),f"  {R['disc'][q]['omega2']:.2f}  {R['disc'][q]['holm']:.3f}",R['rel'].get(q))
    print('conv',conv)

    print('PAIRS'); 
    for d in sorted(prs,key=lambda d:-abs(d['within']))[:22]: print(d['a'],d['b'],'within',d['within'],'fdr %.4f'%d['fdr'],'partial(len)',d['partial'],'cross-coder',d['cross'],'same-coder',d['same'],'| between',d['between'],'bfdr %.3f'%(d.get('bfdr') or 9),'loo',d['loo'])
    print('BETWEEN TOP')
    for d in sorted(bf,key=lambda d:-abs(d['between']))[:14]: print(d['a'],d['b'],d['between'],'bfdr %.3f'%d['bfdr'],'loo',d['loo'],'within',d['within'])
    print('SPREAD',{k:(v['index'],v['lo'],v['hi'],v.get('q16sd')) for k,v in R['spread'].items()}); print('levene',{q:round(p,3) for q,p in R['levene'].items()})
    print('max coder shift',{q:max(abs(v) for v in c.values()) for q,c in R['coder'].items()}); print('max adj change',{q:round(max(abs((R['adj'][q][k] or 0)-(R['scores'][q][k]['m'] or 0)) for k in KS),2) for q in QS})
