import json, math
from multiprocessing import Pool
from analyze import evaluate
from sweep import score
from zajco import BASE
top = json.load(open("top.json"))[:20]
cands = [BASE] + [d for _, d, _ in top]
def job(d):
    rs = [evaluate(d, n, 2000, seed0=50000) for n in (2,3,4,5)]
    return score(rs), d, rs
if __name__ == "__main__":
    with Pool() as p: res = p.map(job, cands)
    json.dump(res, open("refined.json","w"), ensure_ascii=False, indent=1)
    res.sort(key=lambda x:x[0])
    for s,d,rs in res:
        print(round(s,3), " ".join(f"{k[:2]}{v}" for k,v in d.items()), "| kola", [round(r['rounds_med'],1) for r in rs], "| 1.hráč", [f"{r['first']:.0%}" for r in rs], "| skill", [f"{r['skill']:.0%}" for r in rs], "| 1.vyř", [f"{r['firstelim']:.0%}" for r in rs[1:]], "| prázdné", [f"{r['dud']:.0%}" for r in rs])
