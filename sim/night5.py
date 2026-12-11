import random
from multiprocessing import Pool
from zajco import Game,SmartAI,RULES
from night1 import REC
def job(a):
    n,mode,N=a;sw=0;fin=0
    for s in range(N):
        rng=random.Random(31+s*5+n);g=Game(n,REC,[SmartAI(rng) for _ in range(n)],rng,RULES);f=rng.randrange(n)
        if mode=='MAX4':g.maxk[f]=4
        elif mode=='hand4':g.discard.append(g.hand[f].pop())
        w,t=g.run(f)
        if w is None:continue
        fin+=1;sw+=(w==f)
    return n,mode,sw/fin
if __name__=="__main__":
    with Pool(2) as p:
        for n,m,w in p.map(job,[(n,m,10000) for n in (3,4,5) for m in ('none','hand4','MAX4')]):print(n,m,f"{w:.1%} (fér {1/n:.1%})")
