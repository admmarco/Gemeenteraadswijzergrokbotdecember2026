# Leest de exploitatietabellen en de toelichting op verschillen uit de jaarstukken (pdftotext -layout).
import re, json, sys
P = sys.argv[1]
src = sys.argv[2] if len(sys.argv) > 2 else P + "/raw/jaarstukken/jaarstukken2025.txt"
lines = open(src, encoding="utf8").read().split("\n")
NOISE = re.compile(r"^\s*(KSG Audit|Behorende bij onze verklaring|\d{1,3}\s*$)")
lines = [l for l in lines if not NOISE.match(l)]
NUM = r"-?\d{1,3}(?:\.\d{3})*|-"
ROW = re.compile(rf"^\s*(\d{{1,2}}\.\d{{1,3}}[a-z]?)\s*(.*?)\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s*$")
TOT = re.compile(rf"^\s*(Totaal Lasten|Totaal Baten|Gerealiseerd)\b.*?\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s*$")
def n(s): return 0 if s == "-" else int(s.replace(".", ""))
heads = [i for i, l in enumerate(lines) if l.startswith("Exploitatie") and "Realisatie 2024" in l]
tables = []
for h_i, h in enumerate(heads):
    end = heads[h_i + 1] if h_i + 1 < len(heads) else len(lines)
    rows, side, cur, totals = [], None, None, {}
    i = h + 1
    while i < end:
        l = lines[i]; s = l.strip()
        if s.startswith("Toelichting"): break
        if s == "Lasten": side = "lasten"; cur = None
        elif s == "Baten": side = "baten"; cur = None
        m = ROW.match(l); t = TOT.match(l)
        if m and side:
            cur = {"code": m.group(1), "naam": m.group(2).strip(), "kant": side, "r2024": n(m.group(3)), "begr_oorspr": n(m.group(4)), "begr_gewijzigd": n(m.group(5)), "r2025": n(m.group(6)), "verschil": n(m.group(7))}
            rows.append(cur)
        elif t:
            totals[t.group(1)] = [n(t.group(k)) for k in range(2, 7)]; cur = None
        elif cur and s and not re.search(r"\d{2,}", s) and s not in ("Lasten", "Baten") and len(s) < 60:
            cur["naam"] = (cur["naam"] + " " + s).strip()
        i += 1
    # toelichting tot volgende tabel of BBV-indicatoren
    tl_start = i; tl_end = end
    for k in range(tl_start, end):
        if re.match(r"^\s*BBV indicatoren|^\s*Wat heeft het gekost|^\s*Beleidsindicatoren", lines[k]): tl_end = k; break
    toel = {}; key = None; kant = None; pending = ""
    for l in lines[tl_start:tl_end]:
        s = l.strip()
        # kop over twee regels: codes aan het begin, "(voordeel/nadeel ...)" op de volgende regel
        if pending:
            s = pending + " " + s; pending = ""
        elif re.match(r"^\d{1,2}\.\d{1,3}[a-z]? t/m ", s) and not re.search(r"\((voordeel|nadeel|neutraal)", s):
            pending = s; continue
        if re.match(r"Toelichting verschillen lasten", s): kant = "lasten"; key = None; continue
        if re.match(r"Toelichting verschillen baten", s): kant = "baten"; key = None; continue
        C = r"\d{1,2}\.\d{1,3}[a-z]?"
        m = re.match(rf"^((?:{C})(?:\s+t/m\s+{C})?(?:\s+en\s+{C}(?:\s+t/m\s+{C})?)*)\s+(.+?)\s*\(([^)]*(?:voordeel|nadeel|neutraal)[^)]*)\)\s*$", s, re.I)
        if not m and kant and re.match(rf"^{C}\s+Grondexploitatie\b", s):
            code = s.split()[0]
            entry = {"kop": s, "tekst": []}
            toel[(kant, code, code)] = entry
            key = True; cur_entry = entry; continue
        if m and kant:
            entry = {"kop": s, "tekst": []}
            for part in re.split(r"\s+en\s+", m.group(1)):
                ab = re.split(r"\s+t/m\s+", part); toel[(kant, ab[0], ab[-1])] = entry
            key = True; cur_entry = entry; continue
        if key and s: cur_entry["tekst"].append(s)
    for r in rows:
        def num(c): a, b = c.split("."); return (int(a), float("0." + re.sub(r"[a-z]", "", b)))
        tt = next((v for (k, a, b), v in toel.items() if k == r["kant"] and (r["code"] == a or (a != b and num(a) <= num(r["code"]) <= num(b)) or (len(a.split(".")[1]) == 2 and r["code"].startswith(a) and len(r["code"].split(".")[1]) == 3 and (k, r["code"], r["code"]) not in toel))), None)
        if tt:
            txt = " ".join(tt["tekst"])
            txt = re.sub(r"\s*\bo\s+", " ", txt); txt = re.sub(r"\s+", " ", txt).strip()
            r["toelichting_kop"] = tt["kop"]; r["toelichting"] = txt
    tables.append({"regel": h, "rijen": rows, "totalen": totals})
json.dump(tables, open(P + "/raw/jaarstukken/jaarrekening2025.json", "w"), ensure_ascii=False, indent=1)
for t in tables:
    tl = t["totalen"].get("Totaal Lasten"); som = sum(r["r2025"] for r in t["rijen"] if r["kant"] == "lasten")
    print(t["regel"], "rijen", len(t["rijen"]), "toel", sum(1 for r in t["rijen"] if r.get("toelichting")), "lasten r2025 som", som, "totaal", tl and tl[3], "OK" if tl and abs(som - tl[3]) <= 3 else "CHECK",
          [r["code"] for r in t["rijen"] if r["kant"] == "lasten"])
