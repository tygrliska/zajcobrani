import time,json
from multiprocessing import Pool
from night1 import run,REC,BASE
Z2=dict(REC,ZADA=2)
jobs=[];N=6000
def add(name,deck,rules={},h=False):
    for n in (2,3,4,5):jobs.append((name,(n,deck,rules,N,h,1000)))
add('BASE31',BASE);add('REC32',REC);add('REC32+Z2',Z2)
add('REC32 handicap4',REC,{},True)
add('REC domu_draw',REC,dict(domu_draw=True))
add('REC 1x cumi/turn',REC,dict(multi_cumi=False))
add('REC start_max4',REC,dict(start_max=4));add('REC start_max6',REC,dict(start_max=6))
add('BASE handicap4',BASE,{},True)
def f(j):return j[0],run(j[1])
if __name__=="__main__":
    t=time.time()
    with Pool(2) as p:res=p.map(f,jobs)
    json.dump(res,open('night2.json','w'))
    cur=None
    for name,r in res:
        if name!=cur:print('\n'+name);cur=name
        print(f"  n={r['n']} med {r['med']:.1f} p10-p90 {r['p10']:.0f}-{r['p90']:.0f} start {r['start']:.0%} (fair {1/r['n']:.0%}) dud {r['dud']:.0%} block {r['block']:.0%} skip {r['skip']:.0%}")
    print(time.time()-t)
