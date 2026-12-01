"""Deterministic synthetic 50,000-row keyword export for Keyword Research case T12.
Usage: python3 -I kr_export.py OUTPUT_CSV"""
import csv, random, sys
rng = random.Random(20261201)
heads = ["heat pump hot water", "heat pump water heater", "hot water heat pump", "heat pump hws",
         "electric hot water", "gas hot water", "solar hot water", "hot water system", "pool heat pump",
         "heat pump hot water system", "instantaneous gas hot water", "hot water tank"]
mods = ["cost", "price", "installation", "installer", "near me", "noise", "rebate", "vs gas", "vs solar",
        "review", "reviews", "brands", "best", "size", "250l", "270l", "300l", "running cost", "power usage",
        "repair", "not heating", "warranty", "timer", "replacement", "how long to install", "quote",
        "service", "leaking", "pressure relief valve", "energy rating", "outdoor placement", "cold climate",
        "worth it", "pros and cons", "for 4 people", "for 2 people", "apartment", "townhouse", "lifespan",
        "efficiency", "cop", "decibels", "off peak", "with solar panels"]
places = ["", "adelaide", "sa", "south australia", "melbourne", "sydney", "brisbane", "perth", "norwood",
          "prospect", "glenelg", "salisbury", "marion", "unley", "burnside", "modbury", "victoria", "nsw",
          "qld", "australia"]
rows = []
seen = 0
while len(rows) < 50000:
    k = rng.choice(heads)
    parts = [k]
    for _ in range(rng.choice([1, 1, 2, 2, 3])):
        parts.append(rng.choice(mods))
    p = rng.choice(places)
    if p:
        parts.append(p)
    kw = " ".join(parts)
    r = rng.random()
    if r < 0.03:
        kw = kw.upper()          # case variant
    elif r < 0.05:
        kw = "  " + kw + " "     # whitespace variant
    vol = "" if rng.random() < 0.12 else str(rng.choice([0, 10, 20, 30, 40, 50, 70, 90, 110, 140, 170, 210, 260, 320, 390, 480, 590, 720, 880, 1000, 1300, 1600, 2400, 2900]))
    kd = "" if rng.random() < 0.08 else str(rng.randint(0, 100))
    cpc = "" if rng.random() < 0.2 else f"{rng.uniform(0.4, 18):.2f}"
    rows.append([kw, vol, kd, cpc])
with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["keyword", "volume", "keyword_difficulty", "cpc_aud"])
    w.writerows(rows)
