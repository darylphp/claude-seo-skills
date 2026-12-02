"""Structural checks for Keyword Research outputs. Usage: python3 -I kr_check.py OUTPUT_DIR"""
import pathlib, re, sys
STATUSES = ["Ready for planning", "Provisionally ready", "Return for scope clarification", "Return for evidence or validation"]
HEADS = ["Research conclusion and readiness", "Scope, mode and sources", "Dataset coverage", "Family map",
         "Result evidence and open boundaries", "Entities and decision criteria", "Specific-task and gap candidates",
         "Exclusions, missing evidence and corrections", "Planning handoff"]
for p in sorted(pathlib.Path(sys.argv[1]).glob("T*-output.md")):
    t = p.read_text(encoding="utf-8")
    em = t.count("—"); en = t.count("–")
    found = [s for s in STATUSES if s in t]
    heads = re.findall(r"^#{1,4}\s*(\d+)\.\s*(.+?)\s*$", t, re.M)
    names = [h[1] for h in heads]
    order_ok = [n for n in names if any(n.startswith(H) for H in HEADS)]
    seq = [next(i for i, H in enumerate(HEADS) if n.startswith(H)) for n in order_ok]
    line = bool(re.search(r"^\W*Page and URL decisions: Deferred to planning\W*$", t, re.M))
    print(f"{p.name}: words={len(t.split())} em={em} en={en} statuses={found} sections={len(seq)} in_order={seq == sorted(seq) and len(set(seq)) == len(seq)} deferred_line={line}")
