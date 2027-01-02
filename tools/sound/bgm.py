"""배경음악 세 겹을 처음부터 만들어요. 120박, 24마디(48초), 끝과 처음이 이어져요.
python3 tools/sound/bgm.py  (numpy, scipy, ffmpeg 필요)"""
import numpy as np,subprocess,os
from scipy.signal import butter,sosfilt,sawtooth,square
SR=44100;L=48*SR;rng=np.random.default_rng(7);hz=lambda m:440*2**((m-69)/12)
def t(d): return np.arange(int(d*SR))/SR
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f): return sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
def put(B,at,x,g=1,pan=0):
    i=(int(at*SR)+np.arange(len(x)))%L; np.add.at(B[0],i,x*g*np.sqrt(.5-.5*pan)); np.add.at(B[1],i,x*g*np.sqrt(.5+.5*pan))
def mar(m,d=1.1): x=t(d);f=hz(m);return (np.sin(2*np.pi*f*x)*np.exp(-x*5.5)+.35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*17)+.1*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*38))*np.minimum(1,x/.002)
def blip(m,d=.16): x=t(d);return lp(square(2*np.pi*hz(m)*x,.3),2600)*np.exp(-x*17)
def pad(m,d): x=t(d);y=sum(sawtooth(2*np.pi*hz(m)*(1+q)*x+k) for k,q in enumerate((-.004,0,.0045)));return lp(y,850)*np.minimum(1,x/.5)*np.minimum(1,(d-x)/.6)/3
def bass(m,d): x=t(d);return lp(sawtooth(2*np.pi*hz(m)*x)+.7*np.sin(2*np.pi*hz(m)*x),620)*np.minimum(1,x/.004)*np.minimum(1,(d-x)/.03)*np.exp(-x*2)
def kick(): x=t(.34);return np.sin(2*np.pi*(46*x+110*.035*(1-np.exp(-x/.035))))*np.exp(-x*11)
def sn(): x=t(.24);return hp(rng.standard_normal(len(x)),900)*np.exp(-x*21)*.5+np.sin(2*np.pi*190*x)*np.exp(-x*26)*.6
def hat(d=.05): x=t(d);return hp(rng.standard_normal(len(x)),7000)*np.exp(-x*75)
def tom(f): x=t(.5);return np.sin(2*np.pi*(f*x+f*.6*.05*(1-np.exp(-x/.05))))*np.exp(-x*8)
def clank(f): x=t(.35);return sum(np.sin(2*np.pi*f*r*x)*np.exp(-x*(12+6*r)) for r in(1,1.52,2.3,3.1))/3
# 여덟 마디 코드 두 벌
A=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)];Bq=[(57,60,64),(50,57,65),(52,59,64),(52,56,62)]
P=[A[i%4] for i in range(8)]+[Bq[i//1%4] for i in range(8)]+[A[i%4] for i in range(8)]
calm,fight,boss=[np.zeros((2,L)) for _ in range(3)]
pat=[0,2,1,2,0,1,2,1];mel={0:[76,None,79,None,81,79,76,None],2:[72,None,76,None,79,None,76,74],4:[84,None,81,79,76,None,79,None],6:[79,76,74,None,72,None,74,None]}
for b,c in enumerate(P):
    T=b*2.;up=b//8
    for n in c: put(calm,T,pad(n,2.3),.10,(n%3-1)*.4)
    put(calm,T,bass(c[0]-12 if c[0]>50 else c[0],.9),.22);put(calm,T+1.25,bass(c[0]-12 if c[0]>50 else c[0],.5),.14)
    for i,k in enumerate(pat):
        if (b+i)%7!=5: put(calm,T+i*.25,mar(c[k]+12),.26+.06*(i%4==0),.35 if i%2 else -.35)
    for i,n in enumerate(mel.get(b%8,[])):
        if n and up!=1: put(calm,T+i*.25,mar(n,1.4),.24,.1)
    if up==1 and b%2: [put(calm,T+.5+i*.125,blip(c[i%3]+24),.05,.6-.3*i) for i in range(5)]
    for i in(1,3): put(calm,T+i*.5,hat(.07),.07,.3)
    # 전투: 북, 전자 베이스, 짧은 아르페지오
    r=c[0]-24 if c[0]>50 else c[0]-12
    for q in range(4): put(fight,T+q*.5,kick(),.62 if q%2==0 else .4)
    for q in(1,3): put(fight,T+q*.5,sn(),.42)
    for i in range(16): put(fight,T+i*.125,hat(),.13 if i%2 else .08,.35);put(fight,T+i*.125,blip(c[(i*2+i//4)%3]+12+12*(i%5==4)),.085,-.45+.06*i)
    for i in range(8): put(fight,T+i*.25,bass(r+(12 if i in(3,6) else 0),.22),.42)
    if b%4==3: [put(fight,T+1.5+i*.125,sn(),.16+.07*i) for i in range(4)]
    # 보스: 저음 톱니, 큰 북, 쇳소리
    for i in(0,.75,1.5): put(boss,T+i,lp(sawtooth(2*np.pi*hz(r)*t(.6))+sawtooth(2*np.pi*hz(r)*1.006*t(.6)),900)*np.exp(-t(.6)*3.5),.4)
    for i,f in((0,70),(.375,92),(.75,70),(1.25,110),(1.5,84),(1.75,70)): put(boss,T+i,tom(f),.5,(f-88)/60)
    put(boss,T+1,clank(310),.16,-.5);put(boss,T+1.75,clank(415),.12,.5)
    if b%2==0: [put(boss,T,lp(square(2*np.pi*hz(n)*t(1.2)),1400)*np.exp(-t(1.2)*2.2),.075,.2) for n in c]
def room(B,g):
    o=B.copy()
    for d,k in((.083,.34),(.137,.26),(.211,.2),(.323,.13),(.47,.08)):
        o+=g*k*np.roll(B[::-1],int(d*SR),axis=1)
    return o
os.makedirs('/tmp/bgm',exist_ok=True);here=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../a')
for n,B,g,br,pk in(('calm',calm,1,'112k',.43),('fight',fight,.45,'64k',.52),('boss',boss,.6,'64k',.46)):
    B=room(B,g);B=np.tanh(B/np.percentile(abs(B),99.8)*.9)*pk;B=np.concatenate([B[:,-int(.2*SR):],B,B[:,:int(.45*SR)]],1)
    (B.T*32767).astype('<i2').tofile('/tmp/bgm/x.raw');subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar','44100','-ac','2','-i','/tmp/bgm/x.raw','-b:a',br]+(['-ac','1'] if n!='calm' else [])+[f'{here}/bgm_{n}.mp3'],check=True);print(n,B.shape[1]/SR,np.sqrt((B**2).mean()))
