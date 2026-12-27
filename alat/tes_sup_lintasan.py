# Satu lintasan utuh: turunan dari dapur, lingkaran, lurus, rem sampai berhenti. Dua mangkuk, kereta sama.
import math,sys
g=9.81
LA=14.;LB=14.;LURUS=6.;LURUS2=10.
def bikin(turun,lengkung,loopS,halus):
    # potongan kelengkungan: (panjang, perubahan sudut, porsi landai di ujung)
    m=math.radians(lengkung)
    return [(1.,0,0),(LA,-m,.5),(None,0,0),(LB,m,.5),(LURUS,0,0),(loopS,2*math.pi,halus),(LURUS2,0,0),(200.,0,0)],turun
def kapp(x,S,ang,h):   # trapesium halus: naik kosinus di porsi h tiap ujung
    if ang==0: return 0.,0.
    top=ang/(S*(1-h)); a=h*S
    if x<a: return top*(1-math.cos(math.pi*x/a))/2, top*math.pi/a*math.sin(math.pi*x/a)/2
    if x>S-a: y=S-x; return top*(1-math.cos(math.pi*y/a))/2, -top*math.pi/a*math.sin(math.pi*y/a)/2
    return top,0.
def sim(loopS=22.,halus=.5,ar=.5,masuk=.3,keluar=.3,L=.6,delta=.03,R=.09,h=.055,turun=8.6,lengkung=50,dt=2e-4,zs=.03,zp=.06,rekam=None):
    seg,_=bikin(turun,lengkung,loopS,halus); seg=[list(s) for s in seg]
    # panjang miring biar total turun = turun: hitung turun di dua lengkung
    def dy(S,a0,ang,hh):
        n=400; b=a0; y=0
        for i in range(n): b+=kapp((i+.5)*S/n,S,ang,hh)[0]*S/n; y+=math.sin(b)*S/n
        return y
    m=math.radians(lengkung); sisa=turun+dy(LA,0,-m,.5)+dy(LB,-m,m,.5); seg[2][0]=max(sisa/math.sin(m),.1)
    k=1.841/R; Ls=1/(k*math.tanh(k*h)); Hs=.4
    Hj=Hs+Ls-.02; Hk=Hs+L
    s0=0; i=0; x=0.; v=.8; b=0.; y=0.; t=0.; w=0.
    al=0.; alp=0.; ch=0.; chp=0.; cj=0.; cjp=0.
    M={}; tr=None; tstop=None; bibir=None; ymin=0; puncak=0; gpunc=None
    fase='turun'
    while t<40:
        S,ang,hh=seg[i]
        kp,kps=kapp(x,S,ang,hh)
        if i==7 and tr is None: tr=t; vrem=v; fase='rem'
        A=-g*math.sin(b); 
        if tr is not None:
            u=t-tr; r=ar*g*((1-math.cos(math.pi*u/masuk))/2 if u<masuk else 1)
            if keluar and v<ar*g*keluar/2*1.0: r=min(r,ar*g*max(math.sqrt(max(v,0)/(ar*g*keluar/2)),.05))
            if tstop is None: A-=r
            if v<=0.003 and tstop is None: tstop=t; v=0.
            if tstop is not None: A=0.; v=0.
        bpp=A*kp+v*v*kps; bp=v*kp
        def geff(H):
            at=A*(1-H*kp)-v*v*kps*H; an=v*v*kp*(1-H*kp)
            return -g*math.sin(b)-at, g*math.cos(b)+an
        # jepit
        gx,gn=geff(Hj); ph=cj-b; php=cjp-bp
        cjpp=(gx*math.cos(ph)-gn*math.sin(ph))/Ls-2*zs*math.sqrt(max(abs(gn),.5)/Ls)*php
        # gantung
        gx,gn=geff(Hk); th=al-b; thp=alp-bp
        alpp=(gx*math.cos(th)-gn*math.sin(th))/L-2*zp*math.sqrt(g/L)*thp
        D=L+delta-Ls; f=ch-al; fp=chp-alp; Gn=gx*math.sin(th)+gn*math.cos(th)+L*alp*alp
        chpp=(gx*math.cos(th+f)-gn*math.sin(th+f)-D*(alpp*math.cos(f)+alp*alp*math.sin(f)))/Ls-2*zs*math.sqrt(max(Gn,.5)/Ls)*fp
        nj=100*R*math.tan(min(abs(ph),1.4)); ng=100*R*math.tan(min(abs(f),1.4))
        q=M.setdefault(fase,[0,0,0,9.]); q[0]=max(q[0],nj); q[1]=max(q[1],ng); q[2]=max(q[2],abs(math.degrees(th))); q[3]=min(q[3],Gn/g)
        if tr is not None and bibir is None and nj>2: bibir=(t-tr,v)
        cjp+=cjpp*dt; cj+=cjp*dt; alp+=alpp*dt; al+=alp*dt; chp+=chpp*dt; ch+=chp*dt
        b+=bp*dt; y+=v*math.sin(b)*dt; XX=(XX+v*math.cos(b)*dt) if t>0 else 0.; SS=(SS+v*dt) if t>0 else 0.
        if rekam is not None: rekam.append((t,SS,XX,y,b,v,th,f,ph,fase))
        v=max(v+A*dt,0 if tr is None else 0); x+=v*dt; t+=dt
        if fase=='loop':
            if y>puncak: puncak=y; vp=v; gpunc=gn/g
        if x>=S and i<7:
            x-=S; i+=1
            if i==4: ymin=y; 
            if i==5: fase='loop'; puncak=-99; vm=v
            if i==6: tinggi=puncak-ymin
        if tstop and t>tstop+3: break
    return dict(M=M,vloop=vm,tinggi=tinggi,g_puncak=gpunc,vrem=vrem,lama=tstop-tr,bibir=bibir)
def cetak(nama,**k):
    r=sim(**k); print(f"\n{nama}: masuk loop {r['vloop']*2.237:.0f} mph, tinggi {r['tinggi']*3.281:.0f} kaki, puncak {r['g_puncak']:.2f} g | rem {r['lama']:.2f}s | jepit lewat bibir {r['bibir'][0]:.2f}s setelah rem, kereta masih {r['bibir'][1]:.1f} m/s")
    for f,q in r['M'].items(): print(f"   {f:6} jepit {q[0]:5.1f} cm | gantung {q[1]:4.1f} cm, ayun {q[2]:3.0f} der, tali min {q[3]:.2f} g")
if __name__=='__main__':
    for d in(-.06,-.03,0,.03,.06):   # seberapa meleset titik goyang kuah dari panjang ayunan
        cetak(f'rel episode 2, meleset {d*100:.0f} cm',loopS=34,halus=.5,lengkung=35,turun=12.,L=.6,delta=d)
