import itertools, json
from multiprocessing import Pool
from analyze import evaluate
from sweep import score
def decks(zada):
    for cumi, tap, domu, strom in itertools.product(range(4, 11), range(1, 5), range(2, 7), range(3, 9)):
        rest = 32 - (cumi + tap + zada + domu + strom)
        if rest < 4: continue
        yield dict(PRAVA=(rest+1)//2, LEVA=rest//2, DOMU=domu, STROM=strom, CUMI=cumi, TAPTAP=tap, ZADA=zada)
def job(d): return score([evaluate(d, n, 300) for n in (2,3,4)]), d
def job2(d):
    rs=[evaluate(d, n, 2000, seed0=70000) for n in (2,3,4,5)]; return score(rs), d, rs
if __name__ == "__main__":
    out={}
    with Pool() as p:
        for z in (1,2):
            res = sorted(p.map(job, list(decks(z)), chunksize=8), key=lambda x:x[0])[:15]
            ref = sorted(p.map(job2, [d for _,d in res]), key=lambda x:x[0])
            out[z]=ref
            print("ZADA",z)
            for s,d,rs in ref[:8]:
                print(round(s,3)," ".join(f"{k[:2]}{v}" for k,v in d.items()),"| kola",[round(r['rounds_med'],1) for r in rs],"| 1.h",[f"{r['first']:.0%}" for r in rs],"| skill",[f"{r['skill']:.0%}" for r in rs],"| prázd",[f"{r['dud']:.0%}" for r in rs])
    json.dump(out, open("zada.json","w"), ensure_ascii=False)
