import math
g=9.81
def sim(a_g,naik,L=None,R=.09,h=.055,delta=0.,zs=.03,lama=1.2,dt=2e-4,T=8):
    # delta: titik berat goyangan kuah meleset dari panjang ayunan (m). Ini yang bikin kuah gantung tetap beriak
    k=1.841/R; Ls=1/(k*math.tanh(k*h)); th=om=ph=pv=mak=mth=0.
    for i in range(int(T/dt)):
        t=i*dt; u=t-.5
        f=0 if u<0 else (1-math.cos(math.pi*u/naik))/2 if u<naik else 1 if u<naik+lama else (1+math.cos(math.pi*(u-naik-lama)/naik))/2 if u<2*naik+lama else 0
        fx=a_g*g*f; fn=g; a=0.
        if L:
            a=(fx*math.cos(th)-fn*math.sin(th))/L-.12*math.sqrt(g/L)*om
            om+=a*dt; th+=om*dt
            Gt=fx*math.cos(th)-fn*math.sin(th)-(L+delta)*a; Gn=fx*math.sin(th)+fn*math.cos(th)+(L+delta)*om*om
        else: Gt,Gn=fx,fn
        pa=(Gt*math.cos(ph)-Gn*math.sin(ph))/Ls-2*zs*math.sqrt(max(Gn,.1)/Ls)*pv
        pv+=pa*dt; ph+=pv*dt; mak=max(mak,abs(ph)); mth=max(mth,abs(th))
    return 100*R*math.tan(min(mak,1.4)), math.degrees(mth)
print('naik kuah (cm), batas bibir 2.0 cm. ayunan dalam derajat')
for a in(.3,.4,.5,.6):
  for naik in(.15,.3,.5):
    j=sim(a,naik)[0]; out=[]
    for L in(.4,.6,.8):
        w=max(((sim(a,naik,L,delta=d,R=r),d,r) for d in(-.06,-.03,.03,.06) for r in(.07,.09)),key=lambda x:x[0][0])
        out.append(f'tali {L}: {w[0][0]:.1f} ({w[0][1]:.0f}der)')
    print(f'rem {a}g masuk {naik}s | jepit {j:5.1f} | terburuk gantung: '+' | '.join(out))
v,Rl=13,3; vt=math.sqrt(v*v-4*g*Rl)
print('laju mph',round(v*2.237,1),'tinggi lingkaran kaki',round(2*Rl*3.281),'dorongan di puncak (g)',round(vt*vt/Rl/g-1,2),'turun dari (kaki)',round(v*v/2/g*3.281))
