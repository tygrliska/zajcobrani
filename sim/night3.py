import random,json,time
from multiprocessing import Pool
from zajco import Game,SmartAI,RandomAI,BASE,RULES,CARDS
from night1 import REC
def mixed(args):
    n,deck,N,seed0=args;sw=0;rounds=[];fin=0
    for s in range(N):
        rng=random.Random(seed0+s*17+n)
        S=[SmartAI(rng)]+[RandomAI(rng) for _ in range(n-1)]
        # hráč 0 chytrý, začíná náhodný
        g=Game(n,deck,S,rng,RULES);f=rng.randrange(n);w,t=g.run(f)
        if w is None:continue
        fin+=1;sw+=(w==0);rounds.append(t/n)
    rounds.sort();return sw/fin,rounds[len(rounds)//2]
def ev(d):
    n,deck=d
    sk,med=mixed((n,deck,2500,5))
    return deck,sk,med
def rnd(rng):
    while True:
        d=dict(PRAVA=rng.randint(2,6),LEVA=rng.randint(2,6),DOMU=rng.randint(2,6),STROM=rng.randint(4,10),CUMI=rng.randint(4,10),TAPTAP=rng.randint(1,5),ZADA=rng.choice([1,1,2]))
        if 28<=sum(d.values())<=34:return d
if __name__=="__main__":
    rng=random.Random(42);decks=[REC,BASE,dict(REC,ZADA=2)]+[rnd(rng) for _ in range(160)]
    t=time.time()
    with Pool(2) as p:res=p.map(ev,[(3,d) for d in decks])
    print('skill edge (smart vs 2 random, fair 33%):')
    for name,d in (('REC',REC),('BASE',BASE)):
        r=[x for x in res if x[0]==d][0];print(' ',name,f"{r[1]:.0%} med {r[2]:.1f}")
    ok=[x for x in res if 11<=x[2]<=17]
    ok.sort(key=lambda x:-x[1])
    print('top decks with 11-17 rounds:')
    for d,sk,med in ok[:8]:print(' ',f"{sk:.0%} med {med:.1f} total {sum(d.values())}",d)
    json.dump(ok[:8],open('night3.json','w'));print(time.time()-t)
