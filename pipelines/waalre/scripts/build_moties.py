# Maakt site/moties.json uit scripts/moties.py, aangevuld met gegevens van het besluit.
import json, sys
P = sys.argv[1]
sys.path.insert(0, P + "/scripts")
from moties import MOTIES
D = json.load(open(P + "/site/data.json", encoding="utf8"))
B = {b["id"]: b for b in D["besluiten"]}
out = []
for m in MOTIES:
    b = B[m.get("besluit", m["id"])]
    out.append(dict(m, besluit=b["id"], titel=m.get("titel", b["titel"]), date=b["date"], indieners=b["indieners"], uitkomst=b["uitkomst"], voor=b["voor"], tegen=b["tegen"], stemwijze=b["stemwijze"]))
missing = [b["id"] for b in D["besluiten"] if b["type"] == "motie" and b["uitkomst"] == "aangenomen" and b["id"] not in {m["id"] for m in MOTIES}]
json.dump({"bijgewerkt": "2026-12-05", "moties": out}, open(P + "/site/moties.json", "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
import collections
print("moties:", len(out), "ontbrekend:", missing, collections.Counter(m["status"] for m in out))
