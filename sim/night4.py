import random,time
from multiprocessing import Pool
from zajco import Game,SmartAI,RandomAI,RULES
from night1 import REC
def two(args):
    mode,N=args;sw=0;fin=0;rounds=[]
    for s in range(N):
        rng=random.Random(900+s);g=Game(2,REC,[SmartAI(rng),SmartAI(rng)],rng,RULES);f=rng.randrange(2);o=1-f
        if mode=='second+1':g.draw(o)
        elif mode=='starter-skip-first-draw':g.discard.append(g.hand[f].pop())
        elif mode=='second MAX6':g.maxk[o]=6
        elif mode=='starter MAX4':g.maxk[f]=4
        w,t=g.run(f)
        if w is None:continue
        fin+=1;sw+=(w==f);rounds.append(t/2)
    return mode,sw/fin
def skill(args):
    name,rules,N=args;sw=0;fin=0
    R=dict(RULES);R.update(rules)
    for s in range(N):
        rng=random.Random(77+s);S=[SmartAI(rng),RandomAI(rng),RandomAI(rng)]
        g=Game(3,REC,S,rng,R);w,t=g.run(rng.randrange(3))
        if w is None:continue
        fin+=1;sw+=(w==0)
    return name,sw/fin
if __name__=="__main__":
    with Pool(2) as p:
        for m,w in p.map(two,[(m,12000) for m in ('none','second+1','starter-skip-first-draw','second MAX6','starter MAX4')]):print('2 hráči',m,f"začínající vyhrává {w:.1%}")
        for n,w in p.map(skill,[('REC',{},6000),('REC domu_draw',dict(domu_draw=True),6000),('REC 1 ČUMÍ/tah',dict(multi_cumi=False),6000),('REC MAX6',dict(start_max=6),6000)]):print('3 hráči: chytrý vs 2 náhodní',n,f"{w:.1%}")
