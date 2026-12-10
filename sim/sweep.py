import itertools, json, math
from multiprocessing import Pool
from analyze import evaluate

SIZE = 32


def decks():
    for cumi, tap, zada, domu, strom in itertools.product(range(3, 11), range(1, 5), range(1, 4), range(2, 7), range(3, 8)):
        rest = SIZE - (cumi + tap + zada + domu + strom)
        if rest < 4:
            continue
        yield dict(PRAVA=(rest + 1) // 2, LEVA=rest // 2, DOMU=domu, STROM=strom, CUMI=cumi, TAPTAP=tap, ZADA=zada)


def score(rs):
    s = 0
    for r in rs:
        n = r["n"]
        s += 2 * abs(math.log(r["rounds_med"] / 15))
        s += 2 * r["dud"]
        s += 3 * abs(r["first"] - 1 / n)
        s += 2 * max(0, 0.45 - r["firstelim"]) if n > 2 else 0
        s -= 1 * (r["skill"] - 1 / n)  # dovednost má trochu rozhodovat
        s += 5 * r["stale"]
    return s / len(rs)


def job(d):
    rs = [evaluate(d, n, 300) for n in (2, 3, 4)]
    return score(rs), d, rs


if __name__ == "__main__":
    ds = list(decks())
    print(len(ds), "decks")
    with Pool() as p:
        res = p.map(job, ds, chunksize=8)
    res.sort(key=lambda x: x[0])
    json.dump(res[:40], open("top.json", "w"), ensure_ascii=False, indent=1)
    for s, d, rs in res[:15]:
        print(round(s, 3), d, [round(r["rounds_med"], 1) for r in rs], [f"{r['dud']:.0%}" for r in rs])
