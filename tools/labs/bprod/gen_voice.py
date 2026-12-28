"""voice.flac: a real voice (LibriSpeech, speaker 5142, "Viking Tales" by Jennie Hall, CC BY 4.0) with added hum, noise, clicks and a low level; news.txt; speech times"""
import numpy as np, subprocess, json, os, sys
D=sys.argv[1]; r=np.random.default_rng(363); fs=48000
S=[("0007","At the prow I carved the head, with open mouth and forked tongue thrust out."),("0008","I painted the eyes red for anger."),("0010","In the stern I curved the tail up almost as high as the head."),("0011","There she sat on the rollers, as fair a ship as I ever saw."),("0015","As our boat flashed down the rollers into the water, I made this song and sang it."),("0020","A house smells of smoke, a ship smells of frolic.")]
t=.6;T=[]; x=np.zeros(int(fs*40)); mid=lambda i:(T[i][1]+T[i+1][0])/2
for n,s in S:
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{D}/5142-33396-{n}.wav","-ar",str(fs),"-ac","1","-f","f32le","-"],capture_output=True).stdout,np.float32); e=np.convolve(a**2,np.ones(960)/960,"same")**.5; nz=np.where(e>.012*e.max()/.12)[0]; nz=np.where(e>.05*e.max())[0]; a=a[max(0,nz[0]-960):nz[-1]+1440].copy(); f=np.linspace(0,1,480); a[:480]*=f; a[-480:]*=f[::-1]
    i=int(round(t*fs)); x[i:i+len(a)]+=a; T.append([round(t+.02,2),round(t+len(a)/fs-.03,2)]); t+=len(a)/fs+1.0
N=int((t-1.0+.6)*fs); x=x[:N]; tt=np.arange(N)/fs; x=x/np.abs(x).max()*.10; np.save('/tmp/voice_clean.npy',x)
y=x+.012*np.sin(2*np.pi*60*tt)+.004*np.sin(2*np.pi*180*tt)+r.normal(size=N)*.0009; C=(.25,round(mid(1),2),round(mid(3),2))
for c in C: i=int(c*fs); y[i:i+40]+=.5*np.exp(-np.arange(40)/8)*np.sign(r.normal())
np.clip(y,-1,1).astype('<f4').tofile('/tmp/voice.f32'); subprocess.run(f"ffmpeg -y -loglevel error -f f32le -ar {fs} -ac 1 -i /tmp/voice.f32 -sample_fmt s16 voice.flac",shell=True,check=True); x.astype('<f4').tofile('/tmp/clean.f32'); subprocess.run(f"ffmpeg -y -loglevel error -f f32le -ar {fs} -ac 1 -i /tmp/clean.f32 -af volume=14dB /tmp/clean.wav",shell=True,check=True)
print("SPEECH",T,"SPIKE",C,"len",N/fs,os.path.getsize('voice.flac')); open('news.txt','w').write("\n".join(s for _,s in S)+"\n"); json.dump(dict(T=T,S=[s for _,s in S]),open('/tmp/speech.json','w'))
