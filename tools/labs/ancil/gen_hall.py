import numpy as np, wave
r=np.random.default_rng(462); fs=44100; n=fs*8; t=np.arange(n)/fs; x=r.normal(size=n)*.0004
def ir(t0,a,rt): u=np.clip(t-t0,0,None); return (t>=t0)*a*r.normal(size=n)*10**(-3*u/rt)
x+=ir(.5,.16,1.9)*(t<4); k=(t>=.5)&(t<.504); x[k]+=.75*np.sin(2*np.pi*900*(t[k]-.5)); k=(t>=.64)&(t<.644); x[k]+=.55*np.sin(2*np.pi*900*(t[k]-.64))
k=t>=4.5; g=np.minimum(.6,.002*10**((t-4.5)*2)); x+=k*g*np.sin(2*np.pi*1250*t)*(t<7.5)
x=np.clip(x,-1,1); w=wave.open('hall.wav','wb'); w.setparams((1,2,fs,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes())
y=x; m=fs//50; L=20*np.log10(np.sqrt(np.mean(y[:n//m*m].reshape(-1,m)**2,axis=1))); T=np.arange(len(L))/50; q=(T>.7)&(T<1.9); p=np.polyfit(T[q],L[q],1); print('RT',-60/p[0],'level at .7',L[36],'at 1.5',L[76], 'at 1.7', L[86],'noise',L[190:200].mean())
s=abs(np.fft.rfft(y[int(6*fs):int(7*fs)])); print('howl',s.argmax())
