"""배경음악 세 겹을 처음부터 합성함. 같은 박자(80 BPM, 16마디 48초)라 게임이 상황에 따라 섞을 수 있음.
쓰는 법: python3 tools/art/bgm.py a  (numpy, ffmpeg 필요). 가락과 화음은 이 판을 위해 새로 지음."""
import numpy as np,subprocess,sys,os
R=44100;L=48*R;rng=np.random.default_rng(271);out=sys.argv[1] if len(sys.argv)>1 else 'a'
hz=lambda m:440*2**((m-69)/12)
def env(n,a,d,s,r):
    t=np.arange(n)/R;e=np.minimum(1,t/a);e*=s+(1-s)*np.exp(-np.maximum(0,t-a)/d);k=int(r*R);e[-k:]*=np.linspace(1,0,k)**1.5;return e
def put(b,x,t,g=1,pan=0):
    i=int(t*R)%L;idx=(i+np.arange(len(x)))%L
    b[0][idx]+=x*g*np.cos((pan+1)*np.pi/4);b[1][idx]+=x*g*np.sin((pan+1)*np.pi/4)
def lp(x,f):# 돌림 구간용: 주파수에서 깎음
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F/np.sqrt(1+(q/f)**4),len(x))
def verb(b,g=.35,T=2.4):# 돌아가는 울림(끝이 처음으로 이어짐)
    n=int(3.5*R);o=[]
    for c in b:
        h=rng.standard_normal(n)*np.exp(-np.arange(n)/R*6.9/T);h=np.pad(h,(0,L-n));h=lp(h,3200);h/=np.sqrt((h**2).sum())
        o.append(c+g*np.fft.irfft(np.fft.rfft(c)*np.fft.rfft(h),L))
    return np.array(o)
# 마디마다 화음(라 단조 쪽 도리안 느낌)
CH=[(45,[57,60,64,67]),(45,[57,60,64,71]),(43,[55,59,62,69]),(50,[57,62,66,69]),(41,[57,60,65,67]),(43,[55,59,62,67]),(40,[55,59,64,66]),(40,[56,59,62,64])]*2
BAR=3.;B=.75
def pad(f,n,det=.004):
    t=np.arange(n)/R;x=0
    for d in(-det,0,det):
        p=2*np.pi*f*(1+d)*t+rng.uniform(0,6);x=x+sum(np.sin(p*k)/k**1.7 for k in range(1,6))
    return x/3
def theremin(seq):# 이어지는 미끄럼 소리
    n=int(sum(d for _,d in seq)*B*R);f=np.zeros(n);g=np.zeros(n);i=0;last=None
    for m,d in seq:
        k=int(d*B*R)
        if m:
            f[i:i+k]=hz(m);g[i:i+k]=1
        else:f[i:i+k]=last or 440
        last=f[min(i+k-1,n-1)];i+=k
    ker=np.hanning(int(.11*R));ker/=ker.sum();f=np.exp(np.convolve(np.log(np.pad(f,len(ker),'edge')),ker,'same')[len(ker):-len(ker)]);g=np.convolve(g,ker,'same')
    t=np.arange(n)/R;f=f*(1+.011*np.sin(2*np.pi*5.3*t)*np.minimum(1,(t%1.5)/.6));p=2*np.pi*np.cumsum(f)/R
    return (np.sin(p)+.22*np.sin(2*p)+.07*np.sin(3*p))*g
mel=[(76,3),(74,1),(72,2),(71,1),(69,1),(71,3),(67,1),(69,3),(0,1),(72,3),(74,1),(71,3),(67,1),(66,2),(67,1),(71,1),(68,3),(0,1)]
def calm():
    b=np.zeros((2,L))
    for i,(r,c) in enumerate(CH):
        n=int(4.2*R)
        for j,m in enumerate(c):put(b,pad(hz(m),n)*env(n,1.1,9,1,1.4),i*BAR,.055,(j-1.5)*.4)
        put(b,pad(hz(r-12),n,.002)*env(n,.5,9,1,1.2),i*BAR,.075)
        for s in range(8):# 물방울 같은 전자음
            if rng.random()<.62:
                m=c[rng.integers(4)]+12*rng.integers(1,3);k=int(.9*R);t=np.arange(k)/R
                put(b,np.sin(2*np.pi*hz(m)*t+2.2*np.exp(-t/.05)*np.sin(2*np.pi*hz(m)*3.01*t))*np.exp(-t/.22),i*BAR+s*B/2,.05,rng.uniform(-.8,.8))
    th=theremin(mel);put(b,th,24,.085,.1);put(b,th[:int(4*3*R)],0,.05,-.1)
    return verb(b,.55,3.2)
def kick(k=.34,f=48):
    t=np.arange(int(k*R))/R;return np.sin(2*np.pi*(f*t+ (150-f)*.03*(1-np.exp(-t/.03))))*np.exp(-t/.12)
def noise(k,d,lo):
    n=int(k*R);x=rng.standard_normal(n);F=np.fft.rfft(x);q=np.fft.rfftfreq(n,1/R);return np.fft.irfft(F*(q>lo),n)*np.exp(-np.arange(n)/R/d)
def saw(f,n,c):
    t=np.arange(n)/R;return sum(np.sin(2*np.pi*f*k*t)/k/(1+(f*k/c)**2) for k in range(1,24))
def fight():
    b=np.zeros((2,L));S=B/4
    pat=[0,0,12,0,7,0,12,10,0,0,12,0,7,10,12,15]
    for i,(r,c) in enumerate(CH):
        for s in range(16):
            t=i*BAR+s*S;n=int(S*.95*R);put(b,saw(hz(r-12+pat[s] if r>41 else r+pat[s]-12),n,420+260*np.sin(i*.8+s*.4)**2)*env(n,.004,.08,.35,.03),t,.15)
            put(b,noise(.06,.016,7000),t,.05 if s%2 else .03,.35 if s%4==1 else -.3)
            if s%4==2:put(b,noise(.16,.05,6000),t,.045,.2)
        for q in(0,1.5,2,3.5):put(b,kick(),i*BAR+q*B,.42)
        for q in(1,3):put(b,noise(.22,.06,1400)+.5*kick(.22,170),i*BAR+q*B,.15)
        if i%4==3:
            for q in range(6):put(b,kick(.2,110+q*18),i*BAR+(2.5+q*.25)*B,.18,(q-3)*.25)
        for q in(.5,1.25,2.75):
            for m in c[1:]:n=int(.16*R);put(b,saw(hz(m+12),n,1500)*env(n,.004,.06,.2,.04),i*BAR+q*B,.03,.5 if m%2 else -.5)
    return verb(b,.16,1.1)
def boss():
    b=np.zeros((2,L))
    for i,(r,c) in enumerate(CH):
        n=int(3.2*R);t=np.arange(n)/R;w=saw(hz(r-12),n,300)+saw(hz(r-12)*1.008,n,300)+.7*saw(hz(r-5),n,260);put(b,w*env(n,.03,9,1,.25)*(.72+.28*np.sign(np.sin(2*np.pi*t/B*2))*.6),i*BAR,.10)
        for q,g in((0,1),(.75,.6),(1.5,.8),(2,1),(2.75,.6),(3.25,.5),(3.5,.8)):put(b,kick(.5,40),i*BAR+q*B,.42*g);put(b,noise(.1,.02,2500),i*BAR+q*B,.06*g,.3)
        # 경보처럼 오르내리는 소리
        for q in(0,2):
            n=int(2*B*R);t=np.arange(n)/R;f=hz(c[2]+12)*2**(np.sin(2*np.pi*t/(2*B)-np.pi/2)*.12);p=2*np.pi*np.cumsum(f)/R;put(b,np.sin(p+1.6*np.sin(p*1.5))*env(n,.15,9,1,.3),i*BAR+q*B,.055,-.5 if q else .5)
        if i%2:
            for q in range(8):n=int(.2*R);put(b,saw(hz(c[q%4]+12),n,2200)*env(n,.003,.07,.1,.05),i*BAR+(2+q*.25)*B,.05,(q%3-1)*.6)
    return verb(b,.22,1.6)
for k,f,db,br in(('calm',calm,-20.3,'112k'),('fight',fight,-19.6,'64k'),('boss',boss,-19.9,'64k')):
    x=f();x-=x.mean(1,keepdims=True);x*=10**(db/20)/np.sqrt((x**2).mean());x=np.tanh(x*1.05);x=np.concatenate([x,x[:,:int(.64*R)]],1)
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(R),'-ac','2','-i','-','-b:a',br,os.path.join(out,f'bgm_{k}.mp3')],stdin=subprocess.PIPE);p.communicate(x.T.astype('<f4').tobytes())
