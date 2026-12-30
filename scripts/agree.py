"""Agreement between coders. Usage: agree.py a.json b.json [c.json]. Weighted (quadratic) kappa, exact and within-1 rates, NA agreement."""
import json,sys,itertools
import numpy as np
D=[json.load(open(p,encoding='utf8'))['codes'] for p in sys.argv[1:]]
qs=sorted({q for d in D for c in d.values() for q in c if q[0]=='Q'},key=lambda q:(int(''.join(ch for ch in q if ch.isdigit())),q))
def qwk(x,y,k=5):
    x=np.array(x);y=np.array(y);O=np.zeros((k,k))
    for a,b in zip(x,y):O[a,b]+=1
    W=np.array([[(i-j)**2 for j in range(k)] for i in range(k)])/(k-1)**2
    E=np.outer(O.sum(1),O.sum(0))/O.sum()
    return float('nan') if (W*E).sum()==0 else 1-(W*O).sum()/(W*E).sum()
print('q    pair  n  exact  within1  meandiff  qwk  NAagree')
for q in qs:
    ax=[];ay=[];na=[0,0]
    for a,b in itertools.combinations(range(len(D)),2):
        for k in set(D[a])&set(D[b]):
            u,v=D[a][k].get(q),D[b][k].get(q)
            na[1]+=1; na[0]+=(u is None)==(v is None)
            if u is not None and v is not None: ax.append(int(round(u)));ay.append(int(round(v)))
    if ax:
        x,y=np.array(ax),np.array(ay)
        print(f"{q:5}{'all':5}{len(x):3}  {np.mean(x==y):.2f}   {np.mean(abs(x-y)<=1):.2f}     {np.mean(abs(x-y)):.2f}    {qwk(x,y):5.2f}  {na[0]/na[1]:.2f}")
