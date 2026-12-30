import json,glob,sys
k=sys.argv[1]; seen=set()
for p in sorted(glob.glob('evidence/codes/*.json')):
    n=int(p[-7:-5])
    if n in(13,14): continue
    for i in json.load(open(p,encoding='utf8'))['items']:
        if i['posek']!=k or (k=='shternbuch' and i['n'] in(4,9,23)): continue
        c=i['codes']; print(f"{i['vol']} {i['siman']} [{''.join('-' if c[f'Q{q}']['v'] is None else str(c[f'Q{q}']['v']) for q in range(1,16))}] {i['ruling']}")
        for q in('Q4','Q5','Q11'):
            if (c[q]['v'] or 0)>=(4 if q!='Q11' else 3): print('   ',q,c[q]['v'],c[q]['why'])
