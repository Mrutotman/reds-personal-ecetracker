"""Invented year of weather for a coast at 14.5 N, 121 E, in the SAM CSV format; wind mast; river; load."""
import numpy as np
r=np.random.default_rng(452); n=8760; h=np.arange(n); doy=h//24+1; hr=h%24
lat,lon,tz=14.5,121.0,8; B=np.radians(360*(doy-81)/364); eot=9.87*np.sin(2*B)-7.53*np.cos(B)-1.5*np.sin(B); dec=np.radians(23.45*np.sin(np.radians(360*(284+doy)/365)))
sol=hr+.5+(4*(lon-15*tz)+eot)/60; ha=np.radians(15*(sol-12)); L=np.radians(lat); cz=np.sin(L)*np.sin(dec)+np.cos(L)*np.cos(dec)*np.cos(ha); cz=np.clip(cz,0,1)
E0=1367*(1+.033*np.cos(2*np.pi*doy/365)); clear=np.where(cz>0,1098*cz*np.exp(-.057/np.maximum(cz,.02)),0)
season=.5+.5*np.cos(2*np.pi*(doy-95)/365)        # 1 = dry season (April), 0 = rainy season
day=np.empty(365); c=0
for d in range(365): c=.55*c+r.normal()*.8; day[d]=c
s=season[::24]; kd=np.clip(.62+.24*s+.16*day*(1.15-.5*s),.12,1.0)
kh=np.clip(np.repeat(kd,24)+r.normal(size=n)*.09,.06,1.0); ghi=np.round(clear*kh); kt=np.where(cz>.02,ghi/np.maximum(E0*cz,1),0)
fd=np.where(kt<=.22,1-.09*kt,np.where(kt<=.8,.9511-.1604*kt+4.388*kt**2-16.638*kt**3+12.336*kt**4,.165)); dhi=np.round(ghi*fd); dni=np.round(np.where(cz>.06,np.minimum((ghi-dhi)/np.maximum(cz,.06),1000),0)); 
T=np.round(27.3+1.9*np.sin(2*np.pi*(doy-60)/365)+3.2*np.cos(2*np.pi*(hr-14)/24)+(np.repeat(kd,24)-.7)*2.4+r.normal(size=n)*.3,1)
z=np.empty(n); q=0
for i in range(n): q=.93*q+r.normal()*np.sqrt(1-.93**2); z[i]=q
from math import erf
u=np.array([.5*(1+erf(x/2**.5)) for x in z]); k=2.0; m=5.9+1.5*np.cos(2*np.pi*(doy-20)/365)+.55*np.cos(2*np.pi*(hr-15)/24); ws=np.round(m/.8862*(-np.log(1-np.clip(u,0,.99999)))**(1/k),1)
mon=np.repeat(np.repeat(np.arange(1,13),[31,28,31,30,31,30,31,31,30,31,30,31]),24); dom=np.concatenate([np.repeat(np.arange(1,x+1),24) for x in [31,28,31,30,31,30,31,31,30,31,30,31]])
with open('coast.csv','w') as f:
    f.write('Source,Location ID,City,State,Country,Latitude,Longitude,Time Zone,Elevation\nECE Personal Tracker (invented data),1,Coast,-,PH,14.5,121.0,8,10\nYear,Month,Day,Hour,Minute,GHI,DNI,DHI,Tdry,Wspd,Pres,Albedo\n')
    f.writelines(f'2025,{mon[i]},{dom[i]},{hr[i]},30,{ghi[i]:.0f},{dni[i]:.0f},{dhi[i]:.0f},{T[i]:.1f},{ws[i]:.1f},1010,0.2\n' for i in range(n))
# river: 3 years of daily flow in litres per second
d=np.arange(1095); base=95+75*np.sin(2*np.pi*(d-170)/365); q=np.zeros(1095); st=0
for i in d: st=st*.86+(r.exponential(75) if r.random()<.16+.22*(np.sin(2*np.pi*(i-170)/365)>0) else 0); q[i]=st
q=np.round(np.maximum(base+q+r.normal(size=1095)*4,12)); np.savetxt('river.csv',np.c_[d+1,q],fmt='%d',delimiter=',',header='day,litres_per_s',comments='')
# village load in kW
L=(np.interp(hr,[0,5,6,8,12,17,19,21,23,24],[7,7,11,9,12,11,26,22,11,7])*(1+.06*r.normal(size=n))); np.savetxt('village.csv',np.c_[h+1,np.round(L,1)],fmt=['%d','%.1f'],delimiter=',',header='hour,load_kW',comments='')
mo=[ghi[mon==i].sum()/1000/np.bincount(mon)[i]*24 for i in range(1,13)]; print('GHI kWh/m2/day',np.round(mo,2),'year',ghi.sum()/1000,ghi.sum()/365000); v=ws; print('wind',v.mean(),v.std(),(v**3).mean(),(.5*1.18*v**3).mean(),'k',(v.std()/v.mean())**-1.086,'Tmean',T.mean(),T.max()); Q=np.sort(q)[::-1]; print('river mean',q.mean(),'Q90',Q[int(.9*1095)],'Q50',Q[547],'Q30',Q[328],'min',q.min(), 'load/day',L.sum()/365,L.max())
