import random
from multiprocessing import Pool
from zajco import Game, SmartAI
from firstp import REC
class G3(Game):
    def turn(self, p, t):
        if t>0 and p==self.f and not self.refilled:
            self.refilled=True; self.draw(p)
        return Game.turn(self,p,t)
def job(n):
    N=8000; w=0
    for s in range(N):
        rng=random.Random(s+n*7777); g=G3(n,REC,[SmartAI(rng) for _ in range(n)],rng)
        g.f=f=rng.randrange(n); g.refilled=False; g.discard.append(g.hand[f].pop())
        W,t=g.run(f); w+=(W==f)
    return n,w/N
if __name__=="__main__":
    with Pool() as p:
        for n,w in p.map(job,(2,3,4,5)): print(n,f"{w:.1%}",f"fér {1/n:.0%}")
