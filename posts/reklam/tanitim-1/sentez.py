import numpy as np, wave
SR=44100; BPM=124; B=60/BPM; DUR=15.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(7)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig)); s=sig[:j-i]*g
    L[i:j]+=s*(1-max(0,pan)); R[i:j]+=s*(1+min(0,pan))
def env(n,a=0.002,d=0.2):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/d); return e
def kick():
    n=int(.45*SR); t=np.arange(n)/SR; f=48+130*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return np.tanh(2.2*np.sin(ph)*np.exp(-t*7.5))
def clap():
    n=int(.25*SR); t=np.arange(n)/SR; x=rng.standard_normal(n)
    x=np.convolve(x,np.ones(6)/6,'same')-np.convolve(x,np.ones(40)/40,'same')
    e=sum(np.exp(-(t-o)*60)*(t>=o) for o in (0,.011,.022))*0.6+np.exp(-t*14)*(t>=.022)
    return x*e*0.9
def hat(o=False):
    n=int((.18 if o else .05)*SR); x=rng.standard_normal(n); x=x-np.convolve(x,np.ones(4)/4,'same')
    return x*np.exp(-np.arange(n)/SR*(18 if o else 70))*0.35
def saw(f,n,det=(0,)):
    t=np.arange(n)/SR; return sum(2*((t*f*(1+d))%1)-1 for d in det)/len(det)
def lp(x,a):  # tek kutuplu alçak geçiren (üstel çekirdekle evrişim); a dizi ise parça parça
    if np.ndim(a):
        y=np.zeros_like(x); seg=2048
        for i in range(0,len(x),seg): y[i:i+seg]=lp(x[max(0,i-512):i+seg],float(a[i]))[(i-max(0,i-512)):]
        return y
    k=a*(1-a)**np.arange(int(6/a)+1); return np.convolve(x,k)[:len(x)]
def nf(m): return 440*2**((m-69)/12)
# Akorlar (A minör: Am - F - C - G), her biri 2 ölçü değil 1 ölçü
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; bass=[33,29,36,31]
bar=4*B; start=bar*1  # ilk ölçü giriş (riser)
# riser + impact
n=int(bar*SR); t=np.arange(n)/SR; x=rng.standard_normal(n); x=lp(x,0.02+0.25*(t/bar)**2)*(t/bar)**1.5
add(x*1.2,0,0,0.5)
for k in range(4): add(kick()*0.4,start-B+k*B/4,0,0.15+0.1*k)
imp=kick()*1.4; add(imp,start,0,1.0)
nb=int((DUR-start)/bar)+1
for b in range(nb):
    t0=start+b*bar; ch=prog[b%4]
    for k in range(4):
        tk=t0+k*B
        if tk<DUR-0.3: add(kick(),tk,0,0.95)
        if k in (1,3) and tk<DUR-0.3: add(clap(),tk,0,0.55)
        for h in range(2):
            th=tk+h*B/2+B/4
            if th<DUR-0.2: add(hat(h==1),th,0.3 if h else -0.3,0.6)
        # bas: sekizlik, sidechain hissi
        for e8 in range(2):
            tb=tk+e8*B/2+B/4; nn=int(B/2*SR*0.9)
            s=lp(saw(nf(bass[b%4]),nn,(0,.004)),0.08)*env(nn,0.005,0.18)
            if tb<DUR-0.3: add(s,tb,0,0.55)
    # akor vuruşları (stab) + pad
    for k,ln in ((0,.35),(1.5,.25),(2.5,.25),(3.5,.25)):
        ts=t0+k*B; nn=int(ln*SR)
        s=sum(saw(nf(m+12),nn,(-.006,0,.006)) for m in ch)/3
        s=lp(s,0.18)*env(nn,0.004,0.16)
        if ts<DUR-0.3: add(s,ts,-0.25 if k%2 else 0.25,0.32)
    nn=int(bar*SR); pad=sum(saw(nf(m),nn,(-.01,.01)) for m in ch)/3
    pad=lp(pad,0.03)*np.minimum(1,np.arange(nn)/SR/0.3)*0.5
    # sidechain
    tt=np.arange(nn)/SR; sc=1-0.7*np.exp(-((tt%B))*9); add(pad*sc,t0,0,0.35)
    # lead (son 2 ölçüde basit motif)
    if b>=2:
        mot=[ch[2]+12,ch[1]+12,ch[0]+12,ch[1]+12]
        for i,m in enumerate(mot):
            ts=t0+i*B; nn=int(B*0.8*SR)
            s=np.sign(np.sin(2*np.pi*nf(m+12)*np.arange(nn)/SR))*0.5+saw(nf(m+12),nn,(0,.003))*0.5
            s=lp(s,0.12)*env(nn,0.01,0.25)
            if ts<DUR-0.6: add(s,ts,0.15,0.18)
# son: crash + fade
fade=np.ones(N); fs=int((DUR-1.2)*SR); fade[fs:]=np.linspace(1,0,N-fs)
L*=fade; R*=fade
m=max(np.abs(L).max(),np.abs(R).max()); L=np.tanh(1.3*L/m)*0.89; R=np.tanh(1.3*R/m)*0.89
out=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open('/tmp/claude-0/s/614407896098/scratchpad/muzik/forkas-tema.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close()
print('ok')
