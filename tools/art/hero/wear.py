"""입는 장비: 원본 게임의 몸에 맞는 모양에 새 색을 입히고, 고글은 새로 만든 것을 씀 → a/chars.bin"""
import json,struct,zlib,gzip,sys,numpy as np
def load(f):
    b=open(f,'rb').read();l=struct.unpack('<I',b[:4])[0];return json.loads(b[4:4+l]),zlib.decompress(b[4+l:],31)
bj,bb=load(sys.argv[1]);nj,nb=load(sys.argv[2])
COL={'COS_Backpack_DustScout':('#149a8c','#e8edf2'),'COS_Backpack_Moss':('#4f9a5c','#2c3442'),'COS_Backpack_Urban':('#7f8da3','#ec7026'),'COS_Backpack_Rescue':('#e6eaee','#16a08c'),'COS_Vest_Field':('#ec7026','#dfe5ec'),'COS_Vest_Desert':('#dca526','#3a4353'),'COS_Vest_Urban':('#2a3b5f','#dca526'),'COS_Vest_Rescue':('#c03532','#dfe5ec'),'COS_Headgear_UtilityCap':('#178f86','#178f86'),'COS_Headgear_FieldHelmet':('#ec7026','#dfe5ec'),'GEAR_Coat_Weatherproof':('#3f86b8','#dfe5ec'),'GEAR_Coat_LightField':('#d9dee4','#ec7026')}
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.
R=2.7305833;out=bytearray();meta={}
def add(x):
    while len(out)%4: out.append(0)
    o=len(out);out.extend(x);return o
def put(k,m,b,c=None,f=None):
    n,t=m['n'],m['t'];g=lambda o,s:b[o:o+s];c=g(m['c'],n*3) if c is None else c
    meta[k]={'n':n,'t':t,'p':add(g(m['p'],n*6) if f is None else np.clip(np.round(f(np.frombuffer(b,np.int16,n*3,m['p']).reshape(-1,3)/32767*R)/R*32767),-32767,32767).astype('<i2').tobytes()),'N':add(g(m['N'],n*3)),'c':add(c),'b':add(g(m['b'],n*4)),'f':add(g(m['f'],t*6)),'kind':m.get('kind','S')}
for k,(a,b) in COL.items():
    m=bj['meta'][k];c=np.frombuffer(bb,np.uint8,m['n']*3,m['c']).reshape(-1,3)/255.;L=c.mean(1);h=c/np.maximum(c.sum(1,keepdims=True),1e-3)
    q=np.round(np.c_[h*14,L*4]).astype(int);u,i,n=np.unique(q,axis=0,return_inverse=True,return_counts=True);d=u[n.argmax()];i=i.ravel()
    dom=(np.abs(q-d)[:,:3].sum(1)<=1)&(np.abs(q[:,3]-d[3])<=1);o=np.zeros_like(c)
    for M,t in((dom,hx(a)),(~dom,hx(b))):
        if M.any(): r=np.clip(L[M]/np.median(L[M]),.62,1.22)[:,None];o[M]=np.sqrt(np.clip(((t+.055)/1.055)**2.4,0,1))*np.sqrt(r)
    put(k,m,bb,(np.clip(o,0,1)*255).astype(np.uint8).tobytes(),(lambda p:(p-[0,1.7,0])*[1.12,1.14,1.1]+[0,1.712,0]) if 'Headgear' in k else None)
fit=lambda p:np.c_[p[:,0]*.76,1.712+(p[:,1]-1.66)*.62,p[:,2]*np.where(p[:,2]>0,.80,1.1)]
for k,src in(('GEAR_Mask_Dust','GEAR_Mask_Dust'),('GEAR_Mask_Filter','GEAR_Mask_Filter'),('GEAR_Mask_Quarantine','GEAR_Mask_Filter')):
    m=nj['meta'][src];c=np.frombuffer(nb,np.uint8,m['n']*3,m['c']).reshape(-1,3).copy()
    if k.endswith('tine'): t=(c[:,1]>c[:,0]*1.5)&(c[:,1]>=c[:,2]);c[t]=c[t][:,[1,0,1]]*[.7,1,1.05]
    put(k,m,nb,np.clip(c,0,255).astype(np.uint8).tobytes(),fit)
j=json.dumps({'bones':nj['bones'],'head':nj['head'],'meta':meta},separators=(',',':')).encode();open(sys.argv[3],'wb').write(struct.pack('<I',len(j))+j+gzip.compress(bytes(out),9));print(len(meta),len(j)+len(out))
