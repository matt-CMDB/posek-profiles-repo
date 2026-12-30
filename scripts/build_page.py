"""Builds How-seven-poskim-reason.html from page.template.html, results.json and evidence/."""
import json,glob,re,os,sys
sys.stdout.reconfigure(encoding='utf-8')
R=json.load(open('results.json',encoding='utf-8'))
KS=['melamed','grodzenski','uziel','seridei','igros','shalom_messas','auerbach','tzitz','ovadia','shternbuch']  # by year of birth
NAMES={
'melamed':dict(s='R. David Zvi Hoffmann',c='Hoffmann',b='Melamed LeHo’il',y='1843–1921, Berlin'),
'seridei':dict(s='R. Yechiel Yaakov Weinberg',c='Weinberg',b='Seridei Esh',y='1884–1966, Berlin and Montreux'),
'igros':dict(s='R. Moshe Feinstein',c='Feinstein',b='Igrot Moshe',y='1895–1986, New York'),
'shalom_messas':dict(s='R. Shalom Messas',c='Messas',b='Tevuot Shemesh',y='1909–2003, Casablanca and Jerusalem'),
'ovadia':dict(s='R. Ovadia Yosef',c='Yosef',b='Yabia Omer',y='1920–2013, Cairo, Tel Aviv and Jerusalem'),
'tzitz':dict(s='R. Eliezer Waldenberg',c='Waldenberg',b='Tzitz Eliezer',y='1915–2006, Jerusalem'),
'shternbuch':dict(s='R. Moshe Shternbuch',c='Shternbuch',b='Teshuvot VeHanhagot',y='born 1926, Johannesburg and Jerusalem'),
'grodzenski':dict(s='R. Chaim Ozer Grodzenski',c='Grodzenski',b='Achiezer',y='1863–1940, Vilna'),
'uziel':dict(s='R. Ben-Zion Meir Hai Uziel',c='Uziel',b='Mishpetei Uziel',y='1880–1953, Jaffa, Salonica and Jerusalem'),
'auerbach':dict(s='R. Shlomo Zalman Auerbach',c='Auerbach',b='Minchat Shlomo',y='1910–1995, Jerusalem')}
HEB={'melamed': 'מלמד להועיל', 'seridei': 'שרידי אש', 'igros': 'אגרות משה', 'shalom_messas': 'תבואות שמש', 'ovadia': 'יביע אומר', 'tzitz': 'ציץ אליעזר', 'shternbuch': 'תשובות והנהגות', 'grodzenski': 'אחיעזר', 'uziel': 'משפטי עוזיאל', 'auerbach': 'מנחת שלמה'}
for k,v in NAMES.items(): v['f']=v['s'];v['h']=HEB[k]
def q(t,a,lo,hi,d): return dict(t=t,a=a,lo=lo,hi=hi,d=d)
Q={
'Q1':q('Ground of the ruling','Ground','recent poskim','his own argument from the Gemara','The layer without which the ruling would fall. In between: Shulchan Aruch and its commentaries, the codes with the Rishonim, the Rishonim alone.'),
'Q2':q('Earlier or later authorities','Earlier/later','follows the later','follows the earlier','Asked only when the two sides of a dispute come from different eras.'),
'Q3':q('How many opinions he collects','Survey','only what the argument needs','a near-complete catalogue','Counts supporting names beyond those the argument uses.'),
'Q4':q('New readings of his own','Own reading','none','a new principle carries the teshuvah','A new distinction within later sources is 2, a new reading of a Gemara or Rishon is 3.'),
'Q5':q('Weight he gives his own reading','Weight of own','theory only','decides alone, or against others','Asked only when he offers a distinction or reading of his own.'),
'Q6':q('Trying to satisfy several opinions','Several views','picks one, refutes the other','requires satisfying all','Asked only when he reports a dispute.'),
'Q7':q('Stricter or more lenient','Leniency','strictest view on the table','most lenient, or beyond','Measured against the views he himself lays out.'),
'Q8':q('Hardship and public effect','Hardship','not mentioned','drives the ruling','Need, loss, dignity, peace, policy and what the public will make of the ruling.'),
'Q9':q('Standing of custom','Custom','overridden by the texts','prevails over the texts','Asked only when a religious or court practice bears on the case.'),
'Q10':q('Knowledge from outside halakhic literature','Outside knowledge','none','decides the case','Science, medicine, history, philology, manuscripts, secular law.'),
'Q11':q('Open disagreement','Dissent','names no one he rejects','rejects a Rishon, the Shulchan Aruch, or several acharonim','Rejecting a contemporary is 2, one acharon is 3.'),
'Q12':q('Stacking grounds','Stacking','one ground','several, none enough alone','The test is whether the ruling would stand without its strongest ground.'),
'Q13':q('Certainty of tone','Certainty','declines or defers','“beyond doubt”','The tone of the ruling itself, not of the discussion.'),
'Q14':q('Precedent or reasoning first','Reasoning first','precedent first','his own reasoning first','The order in which authority and argument appear.'),
'Q15':q('How narrowly he rules','Narrowness','a rule for everyone','this case only','Whether he confines the ruling to a class of cases or to these facts.'),
'Q16':q('Common practice against the books','Practice','condemns the practice','the practice outweighs the text','Asked of its own set of cases: a practice observant people commonly keep seems to run against a Gemara, a Rishon, the Shulchan Aruch or the accepted acharonim, and he deals with the conflict. 1 = sides with the books; 2 = defends those who do it and still prefers the books; 3 = permits it on the sources; 4 = the practice drives the defence.')}
Q['Q16']['max']=5
CORE=['Q3','Q14','Q1','Q4','Q5','Q11','Q12','Q6','Q13','Q7']
GROUPS=[dict(t='Sources and precedent',q=['Q3','Q14','Q1','Q2']),dict(t='His own reading',q=['Q4','Q5','Q11']),
 dict(t='From argument to ruling',q=['Q12','Q6','Q13','Q7','Q15']),dict(t='Practice and the world outside the texts',q=['Q16','Q9','Q8','Q10'])]
def heb(n):
    if not str(n).isdigit(): return str(n)
    n=int(n);o=''
    for v,l in[(400,'ת'),(300,'ש'),(200,'ר'),(100,'ק')]:
        while n>=v:o+=l;n-=v
    if n in(15,16): return o+('טו' if n==15 else 'טז')
    for v,l in zip([90,80,70,60,50,40,30,20,10,9,8,7,6,5,4,3,2,1],'צפעסנמלכיטחזוהדגבא'):
        if n>=v:o+=l;n-=v
    return o
def ct(v,s): return f"{v} סימן {heb(s)}"
def tidy(s):
    s=re.sub(r'^\((Largest|Larger|Coded)[^)]*\)\s*','',s or '')
    s=re.sub(r'^(Largest of [a-z]+ (questions|topics|rulings)\.|Largest part:|Coded ruling \(longest part\):)\s*','',s)
    s=re.sub(r'\s*(Largest of [a-z]+ questions\.|\(Coded first of two questions\.\))','',s).strip()
    s=re.sub(r'\s*Reserve[^.;]*(used|drawn|taken)?[.;]?\s*$','',s)
    return s[:1].upper()+s[1:]
DROP=lambda i:i['posek']=='shternbuch' and i['n'] in(4,9,23)
items=[];second={}
NEW=('auerbach','uziel','grodzenski')
for p in sorted(glob.glob('evidence/codes/*.json')):
    n=int(p[-7:-5])
    for i in json.load(open(p,encoding='utf8'))['items']:
        if DROP(i): continue
        if 16<=n<=21 and i['posek'] not in NEW: continue  # unmarked repeats, used only to compare the two rounds
        key=(i['posek'],i['vol'],i['siman'])
        if n in(13,14,22): second[key]={a:b['v'] for a,b in i['codes'].items() if b['v'] is not None}; continue
        items.append(dict(key=key,k=i['posek'],ct=ct(i['vol'],i['siman']),issue=tidy(i['issue']),ruling=tidy(i['ruling']),
          c={a:[b['v'],b.get('he') or '',b.get('why') or ''] for a,b in i['codes'].items() if b['v'] is not None}))
for i in items: i['r']=second.get(i.pop('key'))
nd=sum(1 for i in items if i['r'])
cnt={k:sum(i['k']==k for i in items) for k in KS}
assert cnt==R['n'],(cnt,R['n']); assert nd==40,nd
said={k:[] for k in KS}
for k in KS:
    f=f'evidence/targeted/{k}.json'
    if not os.path.exists(f): print('MISSING',f); continue
    for i in json.load(open(f,encoding='utf-8'))['items']:
        said[k].append(dict(q=i['q'],v=i['v'],ct=ct(i['vol'],i['siman']),he=i['he'],why=i['why'],a=bool(i['against'])))
out=[dict(k=e['posek'],ct=ct(e['vol'],e['siman']),why=tidy(e['reason'])) for e in R['excluded']]
def ct2(v,s): return f"{v} סימן {s}" if not str(s).isdigit() else ct(v,s)
q16=[]
for c in R['q16cases']:
    q16.append(dict(k=c['k'],ct=ct2(c['vol'],c['siman']),p=c['practice'],ag=c['against'],m=c['m'],a=c['a']['v'],b=c['b']['v'],he=c['a']['he'] or c['b']['he'],why=c['a']['why'] or c['b']['why'],dir=c['dir'],
        drop=(c['a']['fit_why'] or c['b']['fit_why'] or 'judged not to fit the question') if c['drop'] else ''))
band=lambda m:0 if m<1.75 else 1 if m<2.75 else 2 if m<3.75 else 3
bands={k:[sum(1 for c in q16 if c['k']==k and not c['drop'] and band(c['m'])==b) for b in range(4)] for k in KS}
dossier={}
for k in KS:
    f=f'evidence/dossier/{k}.json'
    if not os.path.exists(f): print('MISSING',f); dossier[k]=dict(intros='',items=[]); continue
    d=json.load(open(f,encoding='utf-8'))
    dossier[k]=dict(items=[dict(q=i['topic'],ct=(f"{i['vol']}, {i['siman']}" if i['where']=='intro' else ct2(i['vol'],i['siman'])),he=i['he'],en=i['en'],note=i['note'],a=bool(i['against'])) for i in d['items']])
from page_text import PROF,TEXT,INTROS,CONSIST
for k in KS: dossier[k]['intros']=INTROS.get(k,'')
allq={re.sub(r'\s+',' ',x) for i in items for x in[c[1] for c in i['c'].values()]}|{s['he'] for v in said.values() for s in v}|{i['he'] for d in dossier.values() for i in d['items']}|{c['he'] for c in q16}
for k in KS:
    for e in PROF[k]['ex']:
        if not any(e['he'] in a or a in e['he'] for a in allq if a): print('check by hand:',k,e['ct'],e['he'][:50])
AK=['melamed','seridei','igros','shalom_messas','ovadia','tzitz','shternbuch','auerbach','uziel','grodzenski']  # order used in results.json and phrases.json
ph=json.load(open('evidence/counts/phrases.json',encoding='utf-8'))
keep=['קבלנו הוראות מרן','במדינה זו','בכתב יד','לא ראו דברי','הלכה כבתראי','לחלוק על הראשונים','לא נהירא','להוציא לעז','אין לשנות המנהג','מנהג טעות','כבוד הבריות']
rows={r[0]:r for r in ph['rows']}
rows['הלכה כבתראי'][1]='the law follows the later authority';rows['לא נהירא'][1]='not acceptable (rejecting a view)';rows['לא ראו דברי'][1]='they did not see the words of…'
phr=[[rows[x][0],rows[x][1],[rows[x][2][AK.index(k)] for k in KS]] for x in keep]+[['סימנים','simanim in the volumes searched',[ph['frame'][k] for k in KS]]]
D=dict(q16=q16,bands=bands,dossier=dossier,consist=CONSIST,spread={k:dict(i=R['spread'][k]['index'],p=R['spread'][k].get('q16sd')) for k in KS},q16cor=R['q16cor'],ks=KS,names=NAMES,q=Q,core=CORE,rows=CORE+['Q16'],all=[q for g in GROUPS for q in g['q']],groups=GROUPS,scores=R['scores'],prof=PROF,items=items,said=said,out=out,
  pairs=[p for p in R['pairs']],dist=[[R['dist'][AK.index(a)][AK.index(b)] for b in KS] for a in KS],counts={k:dict(share=R['counts'][k]['share'],med_distinct=R['counts'][k]['med_distinct']) for k in KS},phr=phr)
STATUS={'Q2':('Asked from the start','Comes up too rarely in a random sample. His own statements carry it.'),'Q9':('Asked from the start; steps rewritten after the pilot','Asks two things at once (following a practice nobody opposes, and defending one the books oppose), and the ten do not differ on it. Replaced for comparison by the practice question.'),
'Q8':('Asked from the start','Reliable, but the ten do not differ.'),'Q10':('Asked from the start; ordinary facts of the case excluded after the pilot','Reliable, but rarely above zero for anyone.'),
'Q15':('Added after the pilot, at the coders’ suggestion','The ten differ and readers now agree adequately (.71 over 40 pairs). Kept out of the ten so that the comparison stays the one first reported.'),'Q12':('Counting grounds failed in the pilot (agreement .36). Replaced by the removal test','Core'),
'Q6':('Asked from the start','Core, borderline (p = .054)'),'Q13':('Added after reading seven teshuvot','Core'),'Q14':('Added after reading seven teshuvot','Core'),'Q1':('Asked from the start; rules added for undisputed Gemara law','Core'),
'Q16':('Added after the first report, at a reader’s suggestion. One step swallowed most cases in the first round and was split in two','Reliable. The averages do not separate the poskim; the spread of each one’s cases does.')}
f2=lambda x:('%.2f'%x).replace('0.','.',1) if x<1 else '1'
def row(k):
    h=R['disc'][k]['holm'];st=STATUS.get(k,('Asked from the start','Core'))
    c=[('',f'<b>{Q[k]["t"]}</b>'),('History:',st[0]),('Second reader:',f2(R['rel'][k]['kappa'])),('p:','&lt;.001' if h<.001 else ('%.3f'%h)[1:] if h<.1 else f2(h)),('Use:',st[1])]
    return '<tr>'+''.join(f'<td data-l="{l}">{v}</td>' for l,v in c)+'</tr>'
TEXT['METHOD']=TEXT['METHOD'].replace('@@TABLE@@','<table class="stack"><thead><tr><th>Question</th><th>History</th><th>Agreement of second coder</th><th>Do the seven differ? (p)</th><th>Use</th></tr></thead><tbody>'+''.join(row(k) for k in CORE+['Q16','Q2','Q9','Q8','Q10','Q15'])+'</tbody></table>')
t=open('page.template.html',encoding='utf-8').read()
TEXT.update(NMIN=str(min(cnt.values())),NMAX=str(max(cnt.values())),NTOT=str(len(items)))
for a,b in TEXT.items(): t=t.replace(f'__{a}__',b)
left=re.findall(r'__[A-Z_]+__',t); assert not left,left
t=t.replace('/*DATA*/',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
open('How-ten-poskim-reason.html','w',encoding='utf-8').write(t)
print(len(t),'chars;',cnt,'said',{k:len(v) for k,v in said.items()})
