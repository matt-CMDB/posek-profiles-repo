import json,glob,random
book={'melamed':'מלמד להועיל','seridei':'שרידי אש','igros':'אגרות משה','shalom_messas':'תבואות שמ"ש','ovadia':'יביע אומר','tzitz':'ציץ אליעזר','shternbuch':'תשובות והנהגות'}
I=[i for p in ('01','02','03','04','05','06') for i in json.load(open(f'evidence/codes/{p}.json',encoding='utf8'))['items']]
random.seed(7); A=[];B=[]
for k,b in book.items():
    c=sorted((i for i in I if i['posek']==k and i['read']=='all'),key=lambda i:i['n']); s=random.sample(c,4)
    L=[f"{k} | {i['n']} | {b} | {i['vol']} | {i['siman']}\n    code this question: {i['issue']}" for i in s]; A+=L[:2];B+=L[2:]
for n,L in((13,A),(14,B)):
    random.shuffle(L); open(f'assignments/{n}.txt','w',encoding='utf8').write('key | sample no. | book | volume | siman\nMAIN (use the question given, copy it into `issue`)\n'+'\n'.join(L)+'\nRESERVE\nnone\n')
