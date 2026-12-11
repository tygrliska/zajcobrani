import random,json,sys,statistics as st
from multiprocessing import Pool
from zajco import Game,SmartAI,BASE,RULES
REC={"PRAVA":4,"LEVA":4,"DOMU":4,"STROM":8,"CUMI":8,"TAPTAP":3,"ZADA":1}
def run(args):
    n,deck,rules,N,hand4,seed0=args
    R=dict(RULES);R.update(rules);rounds=[];sw=0;dud=0;turns=0;blocked=hits=0;skip=0;fin=0
    for s in range(N):
        rng=random.Random(seed0+s*13+n);g=Game(n,deck,[SmartAI(rng) for _ in range(n)],rng,R)
        f=rng.randrange(n)
        if hand4:g.discard.append(g.hand[f].pop())
        w,t=g.run(f)
        if w is None:continue
        fin+=1;rounds.append(t/n);sw+=(w==f);dud+=g.stats['dud'];turns+=t;blocked+=g.stats['blocked'];hits+=g.stats['hits'];skip+=g.stats['skipped']
    rounds.sort()
    return dict(n=n,games=fin,med=rounds[len(rounds)//2],p10=rounds[len(rounds)//10],p90=rounds[9*len(rounds)//10],start=sw/fin,dud=dud/turns,block=blocked/max(1,blocked+hits),skip=skip/turns)
if __name__=="__main__":
    import time;t=time.time();print(run((3,REC,{},300,False,0)),time.time()-t)
