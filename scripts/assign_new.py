"""Assignments 16-21 (main) and 22 (blind second reading) for the three added poskim. Each main reader also gets three teshuvot from the first seven poskim, unmarked, to check that the new readers score like the old ones."""
import csv,json,glob,random
R=list(csv.DictReader(open('evidence/counts/counts.csv',encoding='utf-8-sig')))
book={'melamed':'מלמד להועיל','seridei':'שרידי אש','igros':'אגרות משה','shalom_messas':'תבואות שמ"ש','ovadia':'יביע אומר','tzitz':'ציץ אליעזר','shternbuch':'תשובות והנהגות','auerbach':'מנחת שלמה','uziel':'משפטי עוזיאל','grodzenski':'אחיעזר'}
P={k:[r for r in R if r['posek']==k] for k in book}
line=lambda k,i,r:f"{k} | {i} | {book[k]} | {r['vol']} | {r['siman']} | {r['chars']} chars"
item=lambda k,i:line(k,i,P[k][i-1])
new=['auerbach','uziel','grodzenski']
coded=[]
for p in sorted(glob.glob('evidence/codes/*.json')):
    n=int(p[-7:-5])
    if n in(13,14) or n>15: continue
    for i in json.load(open(p,encoding='utf8'))['items']:
        if int(i.get('chars',0) or 0)<=16000 or True: coded.append((i['posek'],i['vol'],i['siman']))
random.seed(20261230);old7=[k for k in book if k not in new];anch=[]
for k in old7:
    c=sorted({x for x in coded if x[0]==k});random.shuffle(c)
    c=[x for x in c if any(r['vol']==x[1] and r['siman']==x[2] and int(r['chars'])<14000 for r in P[k])]
    anch+=c[:3 if k in('igros','ovadia','shalom_messas','tzitz') else 2]
random.shuffle(anch);print(len(anch),'anchors')
def aline(x):
    k=x[0];i,r=next((j+1,r) for j,r in enumerate(P[k]) if r['vol']==x[1] and r['siman']==x[2]);return line(k,i,r)
H='key | sample no. | book | volume | siman | length\nMAIN\n'
for j in range(1,7):
    o=new[j%3:]+new[:j%3];L=[]
    for t in range(4):
        L+=[item(k,j+6*t) for k in (o if t%2==0 else o[::-1])]
        if t<3 and (j-1)*3+t<len(anch): L.append(aline(anch[(j-1)*3+t]))
    res=[item(k,24+j) for k in o]+[item(k,30+j) for k in o]
    open(f'assignments/{15+j}.txt','w',encoding='utf8').write(H+'\n'.join(L)+'\nRESERVE (use only to replace a screened-out siman of the same posek, in this order)\n'+'\n'.join(res)+'\n')
L=[item(k,i) for i in(3,9,15,21) for k in new]
open('assignments/22.txt','w',encoding='utf8').write(H+'\n'.join(L)+'\nRESERVE\nnone: if a siman fails the screen, record it as excluded and move on\n')
json.dump([list(a) for a in anch],open('assignments/anchors.json','w',encoding='utf8'),ensure_ascii=False)
