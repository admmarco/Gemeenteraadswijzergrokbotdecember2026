# Maakt toets.json voor de besloten pagina 'Voorstel SMART-toets': elk oordeel met klikbare bron(nen) en paginanummer.
import json,re,sys
sys.path.insert(0,'scripts')
import smart2027 as N
from smart import A_DOEL
U="https://api1.ibabs.eu/publicdownload.aspx?site=Waalre&id="
JU,BU=U+"cce47c4e-ea01-4e8e-9c75-640fa58d082d",U+"8c58d97c-4f00-4d3a-a3b2-9e83371c72e4"
J=open('raw/jaarstukken/jaarstukken2025.txt',encoding='utf8').read().split('\f');B=open('txt/8c58d97c-4f00-4d3a-a3b2-9e83371c72e4.txt',encoding='utf8').read().split('\f')
k_=lambda s:re.sub(r"\W",'',s.replace('KSG Audit','')).lower()
def pag(D,q):
    q=k_(q); K=[k_(p) for p in D]
    for i,p in enumerate(K,1):
        if q in p: return i
    for i in range(len(K)-1):            # over een paginagrens: begin van het citaat telt
        if q[:22] and q[:22] in K[i] and q[-14:] in K[i+1]: return i+1
    return None
j=lambda p:["jaarstukken 2025, p. %d"%p, JU+"#page=%d"%p]
b=lambda p:["begroting 2027, p. %d"%p, BU+"#page=%d"%p]
bes={x['id']:x for x in json.load(open('site/data.json',encoding='utf8'))['besluiten']}
RP=next((x['u'] for x in json.load(open('site/docs.json',encoding='utf8')) if x['n'].startswith('2026 37 WE Bijlage Raadsprogramma')),None)
bl=[]
w=lambda s:set(re.findall(r'[a-zéëï]{4,}',s.lower()))
for i,p in enumerate(B,1):
    q=p+(B[i] if i<len(B) else '')
    for m in re.finditer(r'Wat willen we bereiken\?',p): bl.append((i,q[m.end():m.end()+500]))
line=lambda s:next(i for i,p in enumerate(B,1) if s in p and i>9)
HAND={"11.0":39,"35.0":94,"26.0":line("6.3.1 Minimabeleid"),"30.0":line("Vanaf 1-1-2027 valt"),"31.0":line("Een gezond Waalre"),"36.0":line("We maken één omgevingsplan"),"44.0":137,"50.0":141,"27.0":68}
IND_J={"4.0":26,"10.0":43,"25.0":88,"26.0":87,"27.0":88,"28.0":88,"29.0":88,"40.0":117}
for k,s in(("17.0","Absoluut verzuim"),("18.0","sporters")):
    IND_J[k]=next((i for i,p in enumerate(J,1) if s.lower() in p.lower() and 'Amigo' in p),None)
d=json.load(open('site/doelen.json',encoding='utf8')); out=[];err=[]
for ti,t in enumerate(d['themas']):
  for gi,g in enumerate(t['doelen']):
    k=f"{ti}.{gi}"; key=k_(g['kop'])[:40]
    pj=next((i for i,p in enumerate(J,1) if i>=t['pagina'] and key in k_(p)),t['pagina'])
    s=max((len(w(g['kop'])&w(x))/max(1,len(w(g['kop']))),-pg) for pg,x in bl); pb=HAND.get(k) or (-s[1] if s[0]>.45 else None)
    if k in("37.0","39.0"): pb=None
    A=N.A_EXTRA.get(k) or A_DOEL[k]
    n={'S':N.S[k],'M':N.M.get(k,('nee','Geen getal, norm of meetcijfer.','')),'A':(A[0],re.sub(r'\[([^\]]+)\]\(#[^)]*\)',r'\1',A[1]),''),'R':N.R.get(k,('nb',N.NB,'')),'T':N.T.get(k,('nee','Geen termijn.','')),'C':N.CONS.get(k,('ja',N.G,''))}
    o={}
    for l,v in n.items():
        src=[]
        if v[2]:
            p=pag(J,v[2]); q=None if p else pag(B,v[2])
            if not p and not q: err.append(('geen pagina',k,l,v[2]))
            src.append(j(p) if p else b(q) if q else None)
        if l in 'MR' and k in IND_J and k in(N.M if l=='M' else N.R): src.append(j(IND_J[k]))
        if l=='R' and k in("29.0",): src.append(b(81))
        if l=='R' and k=="44.0": src=[b(6),b(119)]
        if l=='R' and k=="33.0": src=[j(94)]
        if l=='R' and k=="7.0": src.append(j(145))
        if l=='R' and k=="6.0": src+=[j(138)]
        if l=='A':
            ids=list(dict.fromkeys(re.findall(r'#b:([\w-]+)',(A_DOEL[k][1]))))
            src=[["raadsprogramma 2026-2030",RP] if x=='raadsprog' else [bes[x]['titel'],bes[x]['doc']['url']] for x in ids]
            if 'aadsprogramma' in A[1] and 'raadsprog' not in ids: src.append(["raadsprogramma 2026-2030",RP])
            if not src: src=[j(pj)]
        if l=='C':
            src=[j(pj)]+([b(pb)] if pb else [["begroting 2027",BU]])
            if k in("27.0","28.0","29.0"): src=[j(88),b(82 if k=="28.0" else 81)]
            if k=="7.0": src=[j(30),j(144),b(33),b(pag(B,"ongeveer 60% van haar OVL-areaal"))]
            if k=="36.0": src=[j(103),b(HAND[k])]
        if not src: src=[j(pj)]
        u=[]; [u.append(x) for x in src if x and x not in u]
        o[l]=[v[0],v[1],v[2],u]
    x={'k':k,'prog':t['programma'],'kop':g['kop'],'tekst':g['tekst'],'br':[j(pj)],'n':o,'res':{'o':g['R']['oordeel'],'u':re.sub(r'\[([^\]]+)\]\(#[^)]*\)',r'\1',g['R']['uitleg']),'br':[j(t['pagina'])]}}
    tp={l:v for (kk,l),v in N.TIP.items() if kk==k}
    if tp:
        x['tip']=json.loads(json.dumps(tp))
        if k=="7.0": x['tip']['C']['links']=[z[1] for z in o['C'][3]]
    if not pb and k not in("37.0","39.0"): err.append(('geen begroting',k))
    out.append(x)
print('fouten',err,'| zonder bron',sum(1 for x in out for l in x['n'].values() if not l[3]),'| RP',bool(RP),IND_J)
for x in out:
    if x['k'] in('7.0','42.0','26.0','31.0','36.0','30.0','28.0','4.0'): print(x['k'],x['br'][0][0],{l:[s[0] for s in v[3]] for l,v in x['n'].items()})
open(sys.argv[1],'w',encoding='utf8').write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in out)+'\n]')
