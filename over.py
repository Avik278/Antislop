"""Zkontroluje balicky/*.json. Bez chyb skonci kodem 0."""
import glob, json, re, sys
TEMATA = "auta it fyzika vesmir priroda sport telo jidlo historie zeme veci mysl".split()
chyby, idcka, tituly = [], set(), {r.split("\t")[-1].strip().lower() for r in open("tituly.txt", encoding="utf-8") if r.startswith("app\t")}
for f in sorted(glob.glob("balicky/*.json")):
    if not re.fullmatch(r"balicky/\d{4}\.json", f): chyby.append(f"{f}: název"); continue
    ks = json.load(open(f, encoding="utf-8"))["karticky"]
    if len(ks) != 10: chyby.append(f"{f}: {len(ks)} kartiček místo 10")
    for k in ks:
        kde = f"{f} {k.get('id')}"
        if not re.fullmatch(r"\d{4}-\d{2}", k.get("id", "")) or k["id"] in idcka: chyby.append(kde + ": id")
        idcka.add(k.get("id"))
        if k.get("k") not in TEMATA: chyby.append(kde + ": téma")
        if not 3 <= len(k.get("t", "")) <= 60: chyby.append(kde + ": nadpis")
        if not 40 <= len(k.get("x", "")) <= 320: chyby.append(f"{kde}: text má {len(k.get('x', ''))} znaků")
        if not k.get("s", "").startswith("https://"): chyby.append(kde + ": zdroj")
        t = k.get("t", "").lower()
        if t in tituly: chyby.append(kde + ": nadpis už byl")
        tituly.add(t)
print("\n".join(chyby) or f"v pořádku, {len(idcka)} kartiček")
sys.exit(bool(chyby))
