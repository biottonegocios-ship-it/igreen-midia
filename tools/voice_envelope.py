import subprocess, numpy as np, sys
f=sys.argv[1]
raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-af","highpass=f=180,lowpass=f=3500","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(float)/32768
hop=1600 # 0.1 s
e=[20*np.log10(np.sqrt(np.mean(x[i:i+hop]**2))+1e-9) for i in range(0,len(x)-hop,hop)]
print(" ".join(f"{v:.0f}" for v in e))
