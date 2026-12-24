import json,sys,os,re
S=sys.argv[1];m=json.load(open(S+"/meetings.json"))
for pat in sys.argv[2:]:
  for r in m:
    for d in r['docs']+[d for i in r['items'] for d in i['docs']]:
      if re.search(pat,d['name'],re.I):
        p=S+"/txt/"+d['id']+".txt"
        t=open(p).read() if os.path.exists(p) else "(geen tekst)"
        t=re.sub(r'\s+',' ',t)
        print("###",r['date'],d['name'][:90]);print(t[:1300]);print()
        break
    else: continue
    break
