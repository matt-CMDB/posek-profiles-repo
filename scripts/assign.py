import csv,json
R=list(csv.DictReader(open('evidence/counts/counts.csv',encoding='utf-8-sig')))
book={'melamed':'מלמד להועיל','seridei':'שרידי אש','igros':'אגרות משה','shalom_messas':'תבואות שמ"ש','ovadia':'יביע אומר','tzitz':'ציץ אליעזר','shternbuch':'תשובות והנהגות'}
P={k:[r for r in R if r['posek']==k] for k in book}
def item(k,i): r=P[k][i-1]; return f"{k} | {i} | {book[k]} | {r['vol']} | {r['siman']} | {r['chars']} chars"
# Teshuvot ve-Hanhagot nos. 4, 9, 23 fell below the 1,200-char floor once the page header was removed: replaced by 40, 37, 39
SUB={9:37,23:39}
def item(k,i):
    if k=='shternbuch': i=SUB.get(i,i)
    r=P[k][i-1]; return f"{k} | {i} | {book[k]} | {r['vol']} | {r['siman']} | {r['chars']} chars"
ks=list(book)
for j in range(1,13):
    o=ks[j%7:]+ks[:j%7]
    L=[item(k,j) for k in o]+[item(k,j+12) for k in reversed(o)]
    if j==5: L.append(item('shternbuch',40))
    open(f'assignments/{j:02}.txt','w',encoding='utf8').write('key | sample no. | book | volume | siman | length\nMAIN\n'+'\n'.join(L)+'\nRESERVE (use only to replace a screened-out siman of the same posek)\n'+'\n'.join(item(k,j+24) for k in o)+'\n')
for n,idx in((13,(5,15)),(14,(10,20))):
    L=[item(k,i) for i in idx for k in (ks if i%2 else ks[::-1])]
    open(f'assignments/{n:02}.txt','w',encoding='utf8').write('key | sample no. | book | volume | siman | length\nMAIN\n'+'\n'.join(L)+'\nRESERVE\nnone: if a siman fails the screen, record it as excluded and move on\n')
top=[('melamed',28),('seridei',27),('igros',37),('melamed',30),('seridei',36),('melamed',37),('seridei',37),('shternbuch',27),('melamed',38),('seridei',38),('melamed',39),('seridei',39)]
open('assignments/15.txt','w',encoding='utf8').write('key | sample no. | book | volume | siman | length\nMAIN\n'+'\n'.join(item(*t) for t in top)+'\nRESERVE\n'+item('melamed',40)+'\n'+item('seridei',40)+'\n'+item('melamed',32)+'\n'+item('seridei',28)+'\n')
