import numpy as np
r=np.random.default_rng(6)
# OTDR
d=np.arange(0,24.0005,.02); ev=[(4.2,.08,.08,0),(9.8,.45,.45,1),(13.6,1.1,.12,0)]; end=18.7
def trace(a,k):
    y=28-a*d
    for e in ev: y-=e[k]*(d>=e[0])
    y=np.where(d<end,y,2+r.normal(size=len(d))*.8); y+=r.normal(size=len(d))*.004*(d<end)
    y[(d>=9.8-1e-9)&(d<9.86)]+=9; y[(d>=end)&(d<end+.06)]=36; y[d<.06]=40; return y
A,B=trace(.33,2),trace(.19,1)
with open('otdr.csv','w') as f:
    f.write('km,dB_1310nm,dB_1550nm\n'); f.writelines(f'{x:.2f},{a:.3f},{b:.3f}\n' for x,a,b in zip(d,A,B))
# calls of one day
w=np.array([.2,.1,.1,.1,.2,.6,1.8,4,7,9.5,10.8,10,7.5,8.2,9.6,9,8,6.5,5,4,3,2,1.2,.6]); n=(w/w.sum()*3600).astype(int); L=[]
for h,k in enumerate(n): L+= [(h*3600+int(s),max(5,int(x))) for s,x in zip(r.uniform(0,3600,k),r.exponential(165,k))]
L.sort()
with open('calls.csv','w') as f: f.write('start_s,length_s\n'); f.writelines(f'{a},{b}\n' for a,b in L)
import collections
E=collections.Counter(); N=collections.Counter()
for a,b in L: E[a//3600]+=b/3600; N[a//3600]+=1
bh=max(E,key=E.get); A=E[bh]
def B(A,n):
    b=1
    for i in range(1,n+1): b=A*b/(i+A*b)
    return b
print(len(L),'calls; busy hour',bh,'E',round(A,2),'calls',N[bh],'mean',round(A*3600/N[bh],1)); t=next(n for n in range(1,99) if B(A,n)<=.01); print('trunks 1%',t,B(A,t),B(A,t-1),'E1 30 blocks',B(A,30)); g=1.4*A; print('growth',next(n for n in range(1,99) if B(g,n)<=.01), max(N,key=N.get))
x=lambda a,b,y:np.polyfit(d[(d>a)&(d<b)],y[(d>a)&(d<b)],1)
for nm,y in(('1310',A if 0 else trace),):pass
