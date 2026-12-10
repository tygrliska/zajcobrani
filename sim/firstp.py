import random, statistics as st
from multiprocessing import Pool
from zajco import Game, SmartAI
REC=dict(PRAVA=4,LEVA=4,DOMU=4,STROM=8,CUMI=8,TAPTAP=3,ZADA=1)
BON=dict(REC, ZADA=2)
class NoAtk(SmartAI):
    def choose(self, g, p):
        if g.t == 0:
            h = g.hand[p]; keep = h[:]
            g.hand[p] = [c for c in h if c not in ("CUMI","ZADA")] or h
            r = SmartAI.choose(self, g, p); g.hand[p] = keep; return r
        return SmartAI.choose(self, g, p)
class G2(Game):
    def turn(self, p, t):
        self.t = t; return Game.turn(self, p, t)
def job(a):
    deck, n, mode = a; N=6000; w=0; T=[]
    for s in range(N):
        rng=random.Random(s+n*99991)
        S=[(NoAtk if mode=="noatk" else SmartAI)(rng) for _ in range(n)]
        g=G2(n,deck,S,rng); f=rng.randrange(n)
        if mode=="4karty": g.discard.append(g.hand[f].pop())
        W,t=g.run(f); w+=(W==f); T.append(t)
    return n, mode, w/N, st.median(T)/n
if __name__=="__main__":
    for name,deck in (("doporučený 32",REC),("s bonusovým ZÁDA 33",BON)):
        jobs=[(deck,n,m) for n in (2,3,4,5) for m in ("žádné","4karty","noatk")]
        with Pool() as p: res=p.map(job,jobs)
        print(name)
        for n,m,w,r in res: print(f"  {n} hráči  {m:7s} 1.hráč vyhrává {w:.1%} (fér {1/n:.0%})  kola {r:.1f}")
