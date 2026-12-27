import numpy as np
r=np.random.default_rng(8); n=120*24; h=np.arange(n); day=h//24+1; hr=h%24
rain=np.zeros(120,bool); rain[[12,13,31,47,48,63,64,65,79,80,88,97,98,99,110,111]]=1; wet=np.repeat(rain,24)
F=3000+15*r.normal(size=n); g=.07+.002*r.normal(size=n)          # reflection factor
grow=np.clip((day-60)/60,0,1); g=g+grow*.07+wet*(.015+grow*.16)
off=np.zeros(n,bool); off[33*24+2:33*24+7]=1; off[71*24+13:71*24+15]=1; off[98*24+4:98*24+18]=1; off[105*24+9]=1
amb=27+4*np.cos(2*np.pi*(hr-14)/24)+r.normal(size=n)*.4; T=amb+24+np.clip((day-84)/4,0,1)*13+r.normal(size=n)*.5
P=np.where(off,0,F); R=np.where(off,0,F*g*g); T=np.where(off,amb,T)
with open('site_log.csv','w') as f: f.write('hour,day,forward_W,reflected_W,heat_sink_C,rain\n'); f.writelines(f'{i+1},{day[i]},{P[i]:.0f},{R[i]:.1f},{T[i]:.1f},{int(wet[i])}\n' for i in range(n))
G=np.sqrt(np.round(R,1)/np.maximum(np.round(P),1)); V=(1+G)/(1-G); on=~off
print('mean vswr d1-30',V[on&(day<=30)].mean(),'off h',off.sum(),'avail',1-off.mean()); a=np.where(on&(V>1.5))[0]; print('first >1.5 hour',a[0]+1,'day',day[a[0]],'max',V.max(), 'day', day[V.argmax()]); dry=on&~wet; print('dry d115-120',V[dry&(day>114)].mean()); t=[T[(day==d)&on].mean() for d in range(1,121)]; print(np.round(t[78:95],1)); print('T before',np.mean(t[:80]),'after',np.mean(t[90:]))
