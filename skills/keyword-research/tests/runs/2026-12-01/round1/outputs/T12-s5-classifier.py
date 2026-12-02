"""Deterministic row ledger for S5 (third-party keyword export, provider not named).
Usage: python3 -I T12-s5-classifier.py <input csv> <output ledger csv>
Every data row is kept and given one disposition: Family, Held or Excluded.
Metrics are copied as supplied. Blank values become 'Not available'. Nothing is summed."""
import csv, sys, re, collections

BASES = [  # longest first
    ('heat pump hot water system', 'HP'), ('heat pump hot water', 'HP'), ('heat pump hws', 'HP'),
    ('hot water heat pump', 'HP'), ('heat pump water heater', 'HP'),
    ('pool heat pump', 'POOL'), ('solar hot water', 'SOLAR'),
    ('instantaneous gas hot water', 'INSTGAS'), ('gas hot water', 'GAS'), ('electric hot water', 'ELEC'),
    ('hot water system', 'GENERIC'), ('hot water tank', 'GENERIC'),
]
METRO = ['adelaide', 'norwood', 'modbury', 'burnside', 'salisbury', 'glenelg', 'marion', 'prospect', 'unley']
SA = ['south australia', 'sa']
AU = ['australia']
OTHER = ['victoria', 'nsw', 'melbourne', 'brisbane', 'sydney', 'qld', 'perth']
LOCS = [(l, 'L-METRO') for l in METRO] + [('south australia', 'L-SA'), ('sa', 'L-SA'), ('australia', 'L-AU')] + [(l, 'L-OTHER') for l in OTHER]
LOCS.sort(key=lambda x: -len(x[0]))
MODS = {  # phrase -> family or code
    'how long to install': 'F07', 'pros and cons': 'F04', 'outdoor placement': 'F05', 'pressure relief valve': 'X-REPAIR',
    'running cost': 'F08', 'power usage': 'F08', 'off peak': 'F08', 'energy rating': 'F08', 'cold climate': 'F09',
    'near me': 'F02', 'worth it': 'F04', 'not heating': 'X-REPAIR', 'with solar panels': 'F08',
    'for 2 people': 'F09', 'for 4 people': 'F09', 'vs solar': 'F04', 'vs gas': 'F04',
    'cost': 'F03', 'price': 'F03', 'installation': 'F02', 'installer': 'F02', 'quote': 'F02', 'replacement': 'F02',
    'noise': 'F05', 'decibels': 'F05', 'apartment': 'F05', 'townhouse': 'F05', 'rebate': 'F06',
    'best': 'F09', 'brands': 'F09', 'reviews': 'F09', 'review': 'F09', 'size': 'F09',
    '250l': 'F09', '270l': 'F09', '300l': 'F09', 'warranty': 'F09', 'lifespan': 'F09',
    'cop': 'F08', 'efficiency': 'F08', 'timer': 'F08', 'leaking': 'X-REPAIR', 'repair': 'X-REPAIR',
    'service': 'H-SERVICE',
}
MODLIST = sorted(MODS, key=lambda m: -len(m.split()))
SECONDARY = {'installation': 'F07', 'vs solar': 'BOUNDARY-SOLAR-COMPARISON',
             'with solar panels': 'COND-EXISTING-PV', 'energy rating': 'F09', 'efficiency': 'F09', 'cop': 'F09',
             '250l': 'F03', '270l': 'F03', '300l': 'F03', 'size': 'F03', 'apartment': 'COND-DWELLING', 'townhouse': 'COND-DWELLING'}
SIZES = {'250l', '270l', '300l'}
HOUSEHOLD = {'for 2 people', 'for 4 people'}

def norm(s):
    return re.sub(r'\s+', ' ', s.strip().lower())

def parse(n):
    base = bcls = None
    for b, c in BASES:
        if n == b or n.startswith(b + ' '):
            base, bcls = b, c; break
    rest = n[len(base):].strip() if base else n
    loc = lcls = None
    for l, c in LOCS:
        if rest == l or rest.endswith(' ' + l):
            loc, lcls = l, c; rest = rest[:len(rest) - len(l)].strip(); break
    if lcls is None: lcls = 'L-NONE'
    toks = rest.split(); mods = []; i = 0; residue = []
    while i < len(toks):
        for m in MODLIST:
            k = len(m.split())
            if toks[i:i + k] == m.split():
                mods.append(m); i += k; break
        else:
            residue.append(toks[i]); i += 1
    return base, bcls, loc, lcls, mods, residue

def main(inp, out):
    rows = list(csv.reader(open(inp, newline='', encoding='utf-8')))
    hdr, data = rows[0], rows[1:]
    ncount = collections.Counter(norm(r[0]) for r in data)
    nmetrics = collections.defaultdict(set)
    for r in data: nmetrics[norm(r[0])].add(tuple(r[1:]))
    seen_full = set()
    w = csv.writer(open(out, 'w', newline='', encoding='utf-8'))
    w.writerow(['s5_row_id', 'file_line', 'original_keyword', 'normalised_working_query', 'evidence_status', 'source',
                'market_as_supplied', 'volume_s5', 'keyword_difficulty_s5', 'cpc_aud_s5', 'metric_note',
                'base_term', 'base_class', 'location_term', 'location_class', 'modifiers',
                'disposition', 'primary_family', 'secondary_tags', 'reason_codes', 'quality_flags', 'duplicate_group_size'])
    for i, r in enumerate(data, start=1):
        kw, vol, kd, cpc = r
        n = norm(kw)
        base, bcls, loc, lcls, mods, residue = parse(n)
        flags = []
        if kw != kw.strip(): flags.append('Q-SPACE')
        if kw.strip() != kw.strip().lower(): flags.append('Q-CASE')
        mc = collections.Counter(mods)
        if any(v > 1 for v in mc.values()): flags.append('Q-REPEAT')
        if len(SIZES & set(mods)) > 1 or len(HOUSEHOLD & set(mods)) > 1: flags.append('Q-CONFLICT')
        if residue or base is None: flags.append('Q-UNPARSED:' + ' '.join(residue))
        full = tuple(r)
        if full in seen_full: flags.append('D-EXACT')
        seen_full.add(full)
        gsize = ncount[n]
        metric_note = []
        if gsize > 1:
            metric_note.append('Keyword repeated in %d rows with %s metrics' % (gsize, 'conflicting' if len(nmetrics[n]) > 1 else 'identical'))
        if vol == '0': metric_note.append('Volume 0 reported by S5')
        metric_note.append('Provider and settings not supplied')
        codes = []; fam = ''; sec = []
        famlist = [MODS[m] for m in mods if MODS[m].startswith('F')]
        if 'D-EXACT' in flags: codes.append('D-EXACT')
        if bcls == 'POOL': codes.append('X-POOL')
        if bcls == 'SOLAR': codes.append('X-SOLAR')
        if bcls == 'INSTGAS': codes.append('X-OTHERSYS')
        if bcls in ('GAS', 'ELEC') and 'replacement' not in mods: codes.append('X-OTHERSYS')
        if lcls == 'L-OTHER': codes.append('X-LOC')
        if any(MODS[m] == 'X-REPAIR' for m in mods): codes.append('X-REPAIR')
        hold = []
        if any(MODS[m] == 'H-SERVICE' for m in mods): hold.append('H-SERVICE')
        if 'D-EXACT' in codes:
            disp = 'Duplicate row (not counted)'
        elif codes:
            disp = 'Excluded'
        elif hold:
            disp = 'Held'; codes = hold
            sec = sorted(set(famlist))
        elif bcls in ('GENERIC', 'GAS', 'ELEC'):
            disp = 'Family'; fam = 'F10'; sec = sorted(set(famlist))
            if len(set(famlist)) > 1: flags.append('Q-STACKED-TASKS')
            if bcls in ('GAS', 'ELEC'): sec.append('EXISTING-SYSTEM-' + bcls)
        elif bcls == 'HP':
            if not mods:
                if lcls == 'L-METRO':
                    disp = 'Family'; fam = 'F02'; sec = ['MIXED-HEAD-TERM']
                else:
                    disp = 'Held'; codes = ['H-HEAD']
            else:
                disp = 'Family'; fam = MODS[mods[0]]
                sec = sorted(set(f for f in famlist if f != fam))
                for m in mods:
                    if m in SECONDARY and SECONDARY[m] != fam: sec.append(SECONDARY[m])
                if len(set(famlist)) > 1: flags.append('Q-STACKED-TASKS')
        else:
            disp = 'Held'; codes = ['H-UNPARSED']
        if disp == 'Family':
            if (fam == 'F02' or 'F02' in sec) and lcls in ('L-AU', 'L-NONE', 'L-SA') and 'near me' not in mods:
                sec.append('LOCAL-FIT-UNCONFIRMED')
            if lcls == 'L-SA': sec.append('STATE-LEVEL-COVERAGE-IS-METRO-ONLY')
            if fam == 'F06' or 'F06' in sec: sec.append('JURISDICTION-SPECIFIC')
        seen = []; [seen.append(s) for s in sec if s not in seen]
        w.writerow(['S5-%05d' % i, i + 1, kw, n, 'Sourced estimate (provider not named)', 'S5 T12-export.csv',
                    'Australia (tool settings not supplied); exported 2 Nov 2026',
                    vol if vol != '' else 'Not available', kd if kd != '' else 'Not available',
                    cpc if cpc != '' else 'Not available', '; '.join(metric_note),
                    base or '', bcls or '', loc or '', lcls, ' | '.join(mods),
                    disp, fam, ' | '.join(seen), ' | '.join(codes), ' | '.join(flags), gsize])

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
