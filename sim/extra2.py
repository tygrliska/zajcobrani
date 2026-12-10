from multiprocessing import Pool
from analyze import evaluate
REC=dict(PRAVA=4,LEVA=4,DOMU=4,STROM=8,CUMI=8,TAPTAP=3,ZADA=1)
BASE=dict(PRAVA=7,LEVA=7,DOMU=5,STROM=6,CUMI=3,TAPTAP=2,ZADA=1)
def add(d,**k): e=dict(d); [e.__setitem__(a,e[a]+b) for a,b in k.items()]; return e
C={"base":BASE,"rec":REC,"bonus":add(REC,ZADA=1),"c6":add(REC,CUMI=-2,PRAVA=1,LEVA=1),"c10":add(REC,CUMI=2,PRAVA=-1,LEVA=-1),"f40":add(REC,PRAVA=4,LEVA=4),"x2":{k:v*2 for k,v in REC.items()}}
def job(it):
    k,d=it; return k,sum(d.values()),[evaluate(d,n,2000,seed0=123000) for n in (2,3,4)]
if __name__=="__main__":
    with Pool() as p:
        for k,s,rs in p.map(job,C.items()):
            print(k,s,[round(r['rounds_med']) for r in rs],"/".join(f"{r['first']*100:.0f}" for r in rs),f"{rs[1]['dud']:.0%}")
