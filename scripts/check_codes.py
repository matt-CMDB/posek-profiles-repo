import json,sys,re
bad=0
for p in sys.argv[1:]:
    d=json.load(open(p,encoding='utf8'))
    for it in d['items']:
        t=f"{p} {it.get('posek')} {it.get('n')}"
        for q in range(1,16):  # Q16 is scored separately
            c=it['codes'].get(f'Q{q}')
            if c is None or not isinstance(c,dict) or 'v' not in c: print(t,f'Q{q} missing');bad+=1;continue
            v=c['v']
            if v is not None and v not in(0,1,2,3,4): print(t,f'Q{q} bad value',v);bad+=1
            if v:
                n=len(re.sub(r'\s+',' ',c.get('he') or '').split())
                if not 3<=n<=20: print(t,f'Q{q} quotation has {n} words');bad+=1
            if v is not None and len(c.get('why') or '')<15: print(t,f'Q{q} why too short');bad+=1
        q4,q5=it['codes'].get('Q4',{}).get('v'),it['codes'].get('Q5',{}).get('v')
        if q5 is not None and (q4 or 0)<2: print(t,'Q5 coded though Q4<2');bad+=1
    print(p,len(d['items']),'items',len(d.get('excluded',[])),'excluded')
print('problems:',bad)
