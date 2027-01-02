"""바닥·벽 재질판, 빛 효과판, 자동차 색판을 계산으로 만듦. 실행: python3 tools/art/tex.py"""
import numpy as np,os
from PIL import Image
A=os.path.join(os.path.dirname(__file__),'../../a/')
rg=np.random.default_rng(7)
def noise(n,f,oct=4,seed=0,ax=(1,1)):
    """이어 붙는 잡음(0~1)"""
    r=np.random.default_rng(seed);o=np.zeros((n,n));amp=1;tot=0
    for k in range(oct):
        fx=max(1,int(f*ax[0]*2**k));fy=max(1,int(f*ax[1]*2**k))
        if fx>n//2 or fy>n//2:break
        g=r.random((fy,fx));x=np.arange(n)/n*fx;y=np.arange(n)/n*fy;xi=x.astype(int);yi=y.astype(int);u=x-xi;v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v)
        a=g[yi%fy][:,xi%fx];b=g[yi%fy][:,(xi+1)%fx];c=g[(yi+1)%fy][:,xi%fx];d=g[(yi+1)%fy][:,(xi+1)%fx]
        o+=amp*((a*(1-u)+b*u)*(1-v[:,None])+(c*(1-u)+d*u)*v[:,None]);tot+=amp;amp*=.55
    return o/tot
S=512;yy,xx=np.mgrid[0:S,0:S]
def tile(w,h,gap=.05,off=.5,seed=0,bev=.12):
    """벽돌·타일: 높이, 칸별 무작위 밝기, 줄눈"""
    nx,ny=S//w,S//h;r=np.random.default_rng(seed).random((ny,nx));row=yy//h;X=(xx+(row%2)*int(w*off))%S;cx=(X//w)%nx;fx=(X%w)/w;fy=(yy%h)/h;ex=np.minimum(fx,1-fx)*w;ey=np.minimum(fy,1-fy)*h;e=np.minimum(ex,ey);g=gap*min(w,h);return np.clip((e-g)/(bev*min(w,h)),0,1),r[row%ny,cx],e<g
L=[];n1=lambda f,o=4,s=0,**k:noise(S,f,o,s,**k)
def put(h,v,tint=(1,1,1)):L.append((h,np.clip(v,0,1),tint))
# 0 아스팔트: 고운 알갱이
g=rg.random((S,S));g=(g+np.roll(g,1,0)+np.roll(g,1,1)+np.roll(g,(1,1),(0,1)))/4;put(g*.5+n1(8,4,1)*.3,.62+(g-.5)*.34+(n1(6,4,1)-.5)*.16)
h,c,m=tile(64,32,.06,.5,2);put(h,np.where(m,.55,.60+c*.16+(n1(32,3,3)-.5)*.08))                                  # 1 벽돌
w=(np.sin(xx*np.pi/4)*np.sin(yy*np.pi/4)+1)/2;put(w*.4,.60+w*.10+(n1(6,3,4)-.5)*.08)                            # 2 천
q=n1(5,5,5);put(n1(24,4,6)*.3,.65+(q-.5)*.18+(n1(40,2,7)-.5)*.07)                                              # 3 매끈한 콘크리트
q=n1(48,3,8);put(q*.6,.66+(q-.5)*.12+(n1(4,4,9)-.5)*.08)                                                       # 4 회벽
h=np.clip(np.minimum((xx%256),256-(xx%256))/3,0,1)*np.clip(np.minimum((yy%256),256-(yy%256))/3,0,1);put(h*.8,np.where(h<.6,.52,.66)+(n1(3,3,10)-.5)*.08)   # 5 판금
b=n1(20,3,11,ax=(2,.5));put(b*.9,.55+b*.26+(n1(9,3,12)-.5)*.14)                                                # 6 풀
h,c,m=tile(128,64,.03,.5,13,.2);put(h*.8,np.where(m,.5,.61+c*.12)+(n1(20,3,14)-.5)*.05)                         # 7 지붕
q=n1(3,5,15);put(n1(30,3,16)*.3,.63+(q-.5)*.22)                                                               # 8 얼룩 금속
h,c,m=tile(128,128,.035,0,17,.1);r=np.hypot((xx%128)-64,(yy%128)-64);put(h,np.where(m,.5,.62+c*.10)+(n1(36,2,18)-.5)*.06-(np.abs(r-34)<2)*.07)      # 9 보도블록(동그라미 무늬)
q=n1(4,6,19);put(n1(16,5,20)*.7,.63+(q-.5)*.40)                                                               # 10 흙·큰 얼룩
g=n1(3,5,21,ax=(14,1));pl=(xx//128);h=np.clip(np.minimum(xx%128,128-xx%128)/3,0,1);put(h*.8+g*.2,np.where(h<.6,.48,.60+np.random.default_rng(22).random(4)[pl%4]*.10+(g-.5)*.22))  # 11 나무
D=np.zeros((1536,2048,3));N=np.zeros((1536,2048,3))
for i,(h,v,t) in enumerate(L):
    y,x=i//4*512,i%4*512;v=v*(.648/np.sqrt((v*v).mean()));D[y:y+512,x:x+512]=np.clip(v[...,None]*np.array(t),0,1)
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.2;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*2.2;l=np.sqrt(gx*gx+gy*gy+1);N[y:y+512,x:x+512]=np.stack([-gx/l,gy/l,1/l],-1)*.5+.5
sv=lambda a,f,q=82,**k:(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).save(A+f,quality=q,method=6,**k),print(f,a.shape,os.path.getsize(A+f)))
sv(D,'detail.webp',74);sv(N,'normal.webp',80)
# ── 자동차 색판 4×2: 차체 유리 검정 앞등 / 뒷등 은색 짙은차체 빈칸
V=np.zeros((256,512,3));C=['#f4f4f6','#28406e','#1a1e30','#fff6d8','#ff5f6c','#c3cbe0','#8a90a8','#ffffff']
for i,c in enumerate(C):V[i//4*128:i//4*128+128,i%4*128:i%4*128+128]=[int(c[k:k+2],16)/255 for k in(1,3,5)]
sv(V,'veh.webp',92)
# ── 셔터: 가로 마디와 빛 띠
y,x=np.mgrid[0:450,0:512];r=(y%30)/30;v=.55+.35*np.sin(r*np.pi)-(r<.08)*.3;s=np.stack([v*.62,v*.68,v*.92],-1);b=(np.abs(y-225)<9);s[b]=[.37,.96,.86];st=((x+y)//26%2==0)&(y>405);s[st]=[1,.78,.34];s[(y>405)&~st]=[.22,.26,.42];sv(s,'shutter.webp',85)
# ── 효과판 vfx8: 256칸 4×4, R=밝기·열기, A=모양
n=256;v,u=np.mgrid[0:n,0:n];X=(u+.5)/n*2-1;Y=(v+.5)/n*2-1;R=np.hypot(X,Y);T=np.arctan2(Y,X)
O=np.zeros((1024,1024,4))
def cell(i,r,a,g=None,b=None):
    y0,x0=i//4*n,i%4*n;r=np.clip(r,0,1);O[y0:y0+n,x0:x0+n]=np.stack([r,r if g is None else g,r if b is None else b,np.clip(a,0,1)],-1)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
for i in range(4):
    q=noise(n,5,5,30+i);e=ss(.95,.25,R+(q-.5)*.9);cell(i,.45+.5*noise(n,4,4,40+i)*(1-Y*.3),e*(.55+.45*q))
for i in(4,5):
    q=noise(n,5,5,50+i);cell(i,np.clip(1.25-R*1.25+(q-.5)*.9,0,1),ss(.95,.3,R+(q-.5)*.7))
def specks(seed,cnt,fx,size=.05):
    r=np.random.default_rng(seed);a=np.zeros((n,n))
    for _ in range(cnt):
        px,py,s=fx(r);d=np.abs(X-px)+np.abs(Y-py);a=np.maximum(a,ss(s,s*.15,d)*r.uniform(.5,1))
    return a
for i in(6,7):a=specks(i,46,lambda r:(lambda t:(t*1.8-.9,r.normal(0,.10+.28*t),r.uniform(.02,.09)))(r.random()));cell(i,.5+a*.5,a)
beam=np.exp(-(Y/(.07+.16*ss(-1,-.2,X)*ss(1,-.1,X)))**2)*ss(-1,-.85,X)*ss(1,.1,X);cell(8,beam,beam)
star=np.maximum(np.exp(-(R/.16)**2),np.maximum(np.exp(-np.abs(Y)*26)*ss(1,.05,np.abs(X)),np.exp(-np.abs(X)*26)*ss(1,.05,np.abs(Y))));star=np.maximum(star,np.exp(-np.abs(R-.55)*30)*.35);cell(9,star,star)
d=np.maximum(np.abs(X*1.2+Y*.25),np.abs(Y*.8-X*.35));cell(10,np.where(X+Y*.6>0,.95,.55),ss(.74,.70,d))
gl=np.exp(-(R/.36)**2)*ss(1,.7,R);cell(11,gl,gl)
q=noise(n,6,5,60);a=ss(.98,.2,R+(q-.5)*.6);rays=.5+.5*np.sin(T*9+q*6);cell(12,.35+.5*q,a*(.55+.45*rays*ss(.9,.3,R)))
for i in(13,14,15):a=specks(i,70,lambda r:(lambda t,s:(np.cos(t)*s,np.sin(t)*s,r.uniform(.02,.075)))(r.uniform(0,6.28),r.random()**.7*.88));a=np.maximum(a,np.exp(-(R/.5)**2)*.22);cell(i,.35+a*.65,a)
Image.fromarray((O*255).astype(np.uint8),'RGBA').save(A+'vfx8.webp',quality=88,method=6);print('vfx8',os.path.getsize(A+'vfx8.webp'))
# ── vfx: 30종 × 16장면(96px)
n=96;v,u=np.mgrid[0:n,0:n];X=(u+.5)/n*2-1;Y=(v+.5)/n*2-1;R=np.hypot(X,Y);T=np.arctan2(Y,X)
names="Boss_Stomp Explosion_Dust Explosion_Flash Explosion_Smoke Fire_Embers FootstepDust GPS_Pulse Grenade_Trail GroundDust Heal_Glow Heavy_Impact Impact_Concrete Impact_Glass Impact_Metal Impact_Wood Loot_Glint Melee_Swipe MuzzleFlash_Rapid MuzzleFlash_Small MuzzleFlash_Warm Poison_Mist SmokeCloud_Dark SmokeCloud_White Spore_Puff Stamina_Glow ThrowArc_Hint Upgrade_Spark Warning_Pulse Water_Splash Zombie_Roar".split()
mint=np.array([.45,1,.9]);pink=np.array([1,.5,.75]);gold=np.array([1,.82,.45]);vio=np.array([.7,.6,1]);wh=np.array([1,1,1])
Z=np.zeros((1920,2304,4))
def fr(nm,k):
    t=(k+.5)/16;f=1-t
    if nm in('GPS_Pulse','Warning_Pulse','Boss_Stomp','Zombie_Roar','Heavy_Impact'):
        c={'GPS_Pulse':mint,'Warning_Pulse':pink}.get(nm,vio);r=.12+.8*t**.7;hexa=R*(1+.04*np.cos(T*6));return c,np.exp(-((hexa-r)/.045)**2)*f**.6+np.exp(-((hexa-r*.7)/.03)**2)*f*.5
    if nm in('Heal_Glow','Stamina_Glow','Loot_Glint','Upgrade_Spark','Fire_Embers'):
        c={'Heal_Glow':mint,'Stamina_Glow':gold,'Loot_Glint':gold,'Upgrade_Spark':mint,'Fire_Embers':pink}[nm];r=np.random.default_rng(3);a=np.exp(-(R/.5)**2)*.25*np.sin(np.pi*t)
        for i in range(9):
            px,py=r.uniform(-.6,.6),r.uniform(-.1,.7)-t*1.1;s=.09*np.sin(np.pi*min(1,t*1.2+.1));d=np.abs(X-px);e=np.abs(Y-py);a=np.maximum(a,(np.exp(-(d*e)/(s*s*.06+1e-5))*ss(s*2+.01,0,np.maximum(d,e))))
        return c,a
    if nm.startswith('Impact') or nm=='Water_Splash' or nm=='ThrowArc_Hint':
        r=np.random.default_rng(5);a=np.exp(-(R/.3)**2)*f*.6
        for i in range(11):
            th=r.uniform(0,6.28);q=.9*t**.6*r.uniform(.4,1);d=np.abs(X-np.cos(th)*q)+np.abs(Y-np.sin(th)*q);a=np.maximum(a,ss(.10*f+.01,0,d))
        return (mint if 'Glass' in nm else wh),a
    if nm.startswith('Muzzle') or nm=='Explosion_Flash':return mint,np.exp(-(R/(.5*f+.02))**2)*f
    if nm=='Melee_Swipe':return mint,np.exp(-((R-.72)/.06)**2)*ss(-.2-t*3,1.5-t*3,T)*ss(2.6-t*3,1-t*3,T)*f**.3
    q=Q0;return (np.array([.75,.95,.45]) if nm in('Poison_Mist','Spore_Puff') else vio*.9),ss(.95,.2,R+(q-.5)*.8)*np.sin(np.pi*min(1,t+.12))*.7
Q0=noise(96,4,4,70)
for i,nm in enumerate(names):
    for k in range(16):
        c,a=fr(nm,k);y0=i//6*384+k//4*96;x0=i%6*384+k%4*96;a=np.clip(a,0,1)*ss(1,.9,np.maximum(np.abs(X),np.abs(Y)));Z[y0:y0+96,x0:x0+96,:3]=c;Z[y0:y0+96,x0:x0+96,3]=a
Image.fromarray((np.clip(Z,0,1)*255).astype(np.uint8),'RGBA').save(A+'vfx.webp',quality=80,method=6);print('vfx',os.path.getsize(A+'vfx.webp'))
# ── vfx5: 3줄 × 8칸(256)
F=np.zeros((768,2048,4));n=256;v,u=np.mgrid[0:n,0:n];X=(u+.5)/n;Y=(v+.5)/n*2-1;R=np.hypot(X*2-1,Y)
for k in range(8):
    t=(k+.5)/8;q=noise(n,5,4,80+k)
    a=ss(.9,.1,np.abs(Y)/(.12+.5*X)+(q-.5))*ss(1,.6,X+(q-.5)*.4)*ss(0,.06,X)*(1-t*.6);F[:256,k*256:k*256+256]=np.dstack([np.broadcast_to(mint,(n,n,3)),a])
    a=ss(.9*t+.2,.1*t,R+(q-.5)*.5)*(1-t)**.5;F[256:512,k*256:k*256+256]=np.dstack([np.broadcast_to(pink*(1-t)+vio*t,(n,n,3)),a])
    a=np.exp(-(R/(.4+.3*t))**2)*(1-t);F[512:,k*256:k*256+256]=np.dstack([np.broadcast_to(gold,(n,n,3)),a])
Image.fromarray((np.clip(F,0,1)*255).astype(np.uint8),'RGBA').save(A+'vfx5.webp',quality=80,method=6);print('vfx5',os.path.getsize(A+'vfx5.webp'))
