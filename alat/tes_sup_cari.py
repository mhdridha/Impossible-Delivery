import tes_sup_lintasan as l, itertools
from concurrent.futures import ProcessPoolExecutor
def f(a):
    LA,LB,LS,deg,tr,L=a
    l.LA,l.LB,l.LURUS,l.LURUS2=LA,LB,6.,10.
    try: rs=[l.sim(loopS=LS,halus=.5,lengkung=deg,turun=tr,L=L,delta=d,dt=4e-4) for d in(-.03,.03)]
    except Exception as e: return None
    r=rs[0]; M=r['M']
    if any('rem' not in x['M'] for x in rs): return None
    return dict(a=a,jt=M['turun'][0],jl=M['loop'][0],jr=M['rem'][0],gg=max(max(x['M'][k][1] for k in x['M']) for x in rs),gr=max(x['M']['rem'][1] for x in rs),ay=max(M[k][2] for k in M),ayr=M['rem'][2],gp=r['g_puncak'],h=r['tinggi']*3.281,v=r['vloop']*2.237,b=r['bibir'],lama=r['lama'],gt=max(x['M']['turun'][1] for x in rs),gl=max(x['M']['loop'][1] for x in rs))
if __name__=='__main__':
    c=list(itertools.product((6,10,14),(6,10,14),(20,24,28,34),(25,35,45),(8.6,12.,16.),(.4,.6)))
    with ProcessPoolExecutor(2) as p: R=[r for r in p.map(f,c,chunksize=8) if r]
    R=[r for r in R if r['gp']>.3]
    R.sort(key=lambda r:max(r['jt'],r['jl'])+r['gg'])
    print(len(c),len(R))
    for r in R[:14]: print(r['a'],f"jepit turun {r['jt']:.1f} loop {r['jl']:.1f} rem {r['jr']:.1f} | gantung turun {r['gt']:.1f} loop {r['gl']:.1f} rem {r['gr']:.1f} ayun {r['ay']:.0f}/{r['ayr']:.0f} | puncak {r['gp']:.2f}g {r['h']:.0f}ft {r['v']:.0f}mph bibir {r['b'][0]:.2f}s@{r['b'][1]:.1f} rem {r['lama']:.1f}s")
