"""voice.flac: a computer voice (espeak-ng) with hum, noise, clicks and a low level; news.txt; speech times for the captions"""
import numpy as np, subprocess, wave, json, os
r=np.random.default_rng(363); fs=48000
S=["Good evening. This is the news from the campus.","The new broadcast studio opened today, after two years of work.","Students built the control room, and every cable has a number.","The first program goes on air on Monday, at seven in the evening.","The weather: rain in the afternoon, and strong wind near the coast.","That was the news. Thank you for watching, and good night."]
out=[];t=.6;T=[]; x=np.zeros(int(fs*32))
for s in S:
    subprocess.run(["espeak-ng","-v","en-us","-s","150","-w","/tmp/v.wav",s],check=True); w=wave.open("/tmp/v.wav"); a=np.frombuffer(w.readframes(w.getnframes()),"<i2")/32768; f=w.getframerate(); a=a[np.abs(a)>-1]; nz=np.where(abs(a)>.01)[0]; a=a[nz[0]:nz[-1]]; n=int(len(a)*fs/f); a=np.interp(np.arange(n)*f/fs,np.arange(len(a)),a); i=int(t*fs); x[i:i+n]+=a; T.append([round(t,2),round(t+n/fs,2)]); t+=n/fs+.7
N=int((t+.3)*fs); x=x[:N]; tt=np.arange(N)/fs; x=x/np.abs(x).max()*.10; np.save('/tmp/voice_clean.npy',x)
y=x+.012*np.sin(2*np.pi*60*tt)+.004*np.sin(2*np.pi*180*tt)+r.normal(size=N)*.0009
for c in (.25,T[1][1]+.35,T[3][1]+.3): i=int(c*fs); y[i:i+40]+=.5*np.exp(-np.arange(40)/8)*np.sign(r.normal())
y=np.clip(y,-1,1); w=wave.open('/tmp/voice.wav','wb'); w.setparams((1,2,fs,0,'NONE','')); w.writeframes((y*32767).astype('<i2').tobytes()); w.close(); subprocess.run("ffmpeg -y -loglevel error -i /tmp/voice.wav voice.flac",shell=True,check=True); print(T,N/fs, os.path.getsize('voice.flac'))
open('news.txt','w').write("\n".join(S)+"\n"); json.dump(T,open('/tmp/speech.json','w'))
