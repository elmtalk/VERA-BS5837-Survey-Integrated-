"""Build the aggregate Integrate+ v1.26 reference; no individual tree records exported."""
import collections as C
import csv, io, json, sys, zipfile
from pathlib import Path

def rows(z, name):
    return csv.DictReader(io.TextIOWrapper(z.open(name), encoding="utf-8"), delimiter="\t")

with zipfile.ZipFile(sys.argv[1]) as z:
    trees = {r["id"]: r["scientificName"].strip().lower() for r in rows(z, "occurrence.txt")}
    codes = C.defaultdict(set)
    abund = C.Counter()
    for r in rows(z, "measurementorfact.txt"):
        if r["measurementType"] != "Tree related micro-habitat":
            continue
        key = r["id"]
        if key not in trees:
            raise ValueError("Unmatched occurrence")
        code = r["measurementRemarks"].strip().upper()
        if not code:
            raise ValueError("Missing TreM code")
        codes[key].add(code)
        if r["measurementValue"].strip():
            abund[key] += int(float(r["measurementValue"]))
    global_pairs = C.Counter()
    species_pairs = C.defaultdict(C.Counter)
    combinations = C.Counter()
    for key, species in trees.items():
        c = codes[key]
        pair = (len(c), max(len(c), abund[key]))
        global_pairs[pair] += 1
        species_pairs[species][pair] += 1
        combinations[tuple(sorted(c))] += 1

def hist(c):
    return {"n":sum(c.values()),"pairs":[[*k,v] for k,v in sorted(c.items())]}

assert len(trees) == 42078 and sum(v for (t,a),v in global_pairs.items() if t>0) == 16404
data = {"version":"Integrate+ v1.26","doi":"10.15468/ocof3v","global":hist(global_pairs),
        "species":{k:hist(v) for k,v in sorted(species_pairs.items())},
        "combinations":[[list(k),v] for k,v in sorted(combinations.items())]}
Path(sys.argv[2]).write_text("// Generated from Integrate+ v1.26 (DOI 10.15468/ocof3v). Aggregate counts only.\nconst VERA_GLOBAL_TREM_DATA = "+json.dumps(data,separators=(",",":"),ensure_ascii=True)+";\n",encoding="utf-8")
