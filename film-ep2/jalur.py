# bikin film-ep2/jalur.json: bentuk rel + gerak dua mangkuk, langsung dari hitungan. Jalanin dari folder utama repo.
import sys,json,math;sys.path.insert(0,'alat');import tes_sup_lintasan as l
K=dict(loopS=34,halus=.5,lengkung=35,turun=12.,L=.7,delta=.02,R=.17,h=.10,dt=2e-4)
r=[];H=l.sim(rekam=r,**K);t0=next(q[0] for q in r if q[9]=='rem');n=int(1/120/2e-4+.5)
W=[[round(q[0],3),round(q[1],3),round(q[5],3),round(q[6],4),round(q[7],4),round(q[8],4)] for q in r[::n]]
J=[];s=-1
for q in r:
    if q[1]-s>=.1:J.append([round(q[1],3),round(q[2],3),round(q[3],3),round(q[4],4)]);s=q[1]
json.dump(dict(rel=J,waktu=W,rem_t=t0,rem_s=next(q[1] for q in r if q[9]=='rem'),ujung_s=J[-1][0],loop_s=[next(q[1] for q in r if q[9]=='loop'),[q[1] for q in r if q[9]=='loop'][-1]],R=K['R'],h=K['h'],L=K['L']),open('film-ep2/jalur.json','w'))
print(H);print('panjang rel',J[-1],'waktu total',r[-1][0],'rem mulai',t0)
xs=[q for q in J];print('loop x',[ (q[1],q[2]) for q in xs if q[2]==max(a[2] for a in xs if a[0]>40)][:1])
for k in(10,20,25,30,40,45,50,60,70,80,90,100,110):
    q=min(J,key=lambda a:abs(a[0]-k));print(k,q[1:],end=' | ')
