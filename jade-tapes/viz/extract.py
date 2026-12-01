import sqlite3, json, collections, statistics, sys

db = sqlite3.connect(sys.argv[1])
out = sys.argv[2]
B = 100  # run bin width
tapes = {
    t: dict(kind=k, sel=s, med=m, ev=e, nr=n, rmin=a, rmax=b, y0=y0, y1=y1)
    for t, k, s, m, e, n, a, b, y0, y1 in db.execute(
        "select tape,kind,selection,median_events_per_run,nevents,nruns,run_min,run_max,year_min,year_max from tapes"
    )
}
# per tape, per run: events, ecm, date (merge files on same tape)
tr = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0, 0]))
for t, r, ev, ecm, d in db.execute(
    "select tape,run,events,ecm,dmin from runs where run>0"
):
    x = tr[t][r]
    x[0] += ev
    if ecm > 5:
        x[1] = ecm
    if 19780000 < d < 19900000:
        x[2] = d
# heat: tape -> {bin: events}
heat = {t: collections.Counter() for t in tr}
for t, rs in tr.items():
    for r, (ev, _, _) in rs.items():
        heat[t][r // B] += ev
# per run best: max events over tapes
best = {}
ntapes = collections.Counter()
for t, rs in tr.items():
    for r, (ev, ecm, d) in rs.items():
        ntapes[r] += 1
        b = best.get(r)
        if ecm and (b is None or ev > b[0]):
            best[r] = [ev, ecm, d or (b[2] if b else 0)]
        elif b and d and not b[2]:
            b[2] = d
runs = sorted([r, round(v[1], 3), v[0], v[2], ntapes[r]] for r, v in best.items())
# year boundaries from dates
yr = collections.defaultdict(list)
for r, e, ev, d, n in runs:
    if d:
        yr[d // 10000].append((r, e, ev))
years = []
for y in sorted(yr):
    rs = yr[y]
    rr = sorted(x[0] for x in rs)
    lo, hi = rr[int(0.005 * len(rr))], (
        rr[int(0.995 * len(rr)) - 1] if len(rr) > 1 else rr[-1]
    )
    es = collections.Counter(round(x[1], 1) for x in rs)
    years.append(
        dict(
            y=y,
            rmin=lo,
            rmax=hi,
            nruns=len(rs),
            ev=sum(x[2] for x in rs),
            emin=min(x[1] for x in rs),
            emax=max(x[1] for x in rs),
            top=[[e, c] for e, c in es.most_common(4)],
        )
    )
# pairwise tape overlaps (shared runs)
own = {t: set(rs) for t, rs in tr.items()}
inv = collections.defaultdict(list)
for t, s in own.items():
    for r in s:
        inv[r].append(t)
pair = collections.Counter()
for r, ts in inv.items():
    ts.sort()
    for i in range(len(ts)):
        for j in range(i + 1, len(ts)):
            pair[(ts[i], ts[j])] += 1
shared_any = {t: sum(1 for r in s if len(inv[r]) > 1) for t, s in own.items()}
# identical files
dups = [
    list(x)
    for x in db.execute(
        "select group_concat(tape||'/'||file, ' = ') from files where size>0 group by checksum,size having count(*)>1 order by 1"
    )
]
dupt = collections.Counter()
for (g,) in dups:
    for x in g.split(" = "):
        dupt[x.split("/")[0]] += 1
# MC
mc = [
    list(x)
    for x in db.execute(
        "select tape, file, nevents, ecm_min, ecm_max, date_min, date_max from files where kind='simulated' order by tape,file"
    )
]
mce = collections.defaultdict(lambda: collections.Counter())
for t, ev, ecm in db.execute("select tape, events, ecm from runs where run=0"):
    mce[t][round(ecm, 2)] += ev
T = []
for t in sorted(tapes):
    x = tapes[t]
    if x["kind"] in ("collision", "mixed"):
        T.append(
            dict(
                t=t,
                sel=x["sel"],
                med=x["med"],
                ev=x["ev"],
                nr=x["nr"],
                rmin=x["rmin"],
                rmax=x["rmax"],
                y0=x["y0"],
                y1=x["y1"],
                shared=shared_any.get(t, 0),
                dupf=dupt.get(t, 0),
                h=sorted([b, v] for b, v in heat.get(t, {}).items()),
            )
        )
json.dump(
    dict(
        B=B,
        tapes=T,
        years=years,
        pairs=[
            [a, b, n, len(own[a]), len(own[b])]
            for (a, b), n in pair.most_common()
            if n >= 50
        ][:4000],
        dups=[d[0] for d in dups],
        mc=[
            dict(t=t, e=sorted([[k, v] for k, v in c.items()], key=lambda z: -z[1]))
            for t, c in sorted(mce.items())
        ],
        unscanned=[
            list(x)
            for x in db.execute(
                "select tape,file,rc from files where size>0 and (scanned=0 or rc!=0)"
            )
        ],
    ),
    open(out + "/summary.json", "w"),
    separators=(",", ":"),
)
json.dump(runs, open(out + "/runs.json", "w"), separators=(",", ":"))
print(len(T), len(runs), len(years), len(pair), len(dups))
for y in years:
    print(y)
for m in mc:
    pass
print({t: c.most_common(5) for t, c in mce.items()})
