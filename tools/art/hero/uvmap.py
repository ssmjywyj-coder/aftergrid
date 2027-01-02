import json,struct,zlib,numpy as np,cv2,os
S=os.environ['S']
b=open(S+'/base/a/hero.bin','rb').read();l=struct.unpack('<I',b[:4])[0];j=json.loads(b[4:4+l]);d=zlib.decompress(b[4+l:],31)
W,H=1100,1024;R=2.7305833;out={}
for k in('Hero','HeroPack'):
    m=j['meta'][k];p=np.frombuffer(d,np.int16,m['n']*3,m['p']).reshape(-1,3)/32767*R;u=np.frombuffer(d,np.uint16,m['n']*2,m['u']).reshape(-1,2)/65535;f=np.frombuffer(d,np.uint16,m['t']*3,m['f']).reshape(-1,3);bn=np.frombuffer(d,np.uint8,m['n']*4,m['b']).reshape(-1,4)
    P=np.zeros((H,W,4),np.float32);uv=np.c_[u[:,0]*W,(1-u[:,1])*H]
    if k=='Hero': print('v', uv.min(0),uv.max(0), 'sample head',uv[p[:,1].argmax()],'foot',uv[p[:,1].argmin()])
    for t in f:
        q=uv[t];c=p[t].mean(0);cv2.fillConvexPoly(P,np.round(q).astype(np.int32),(float(c[0]),float(c[1]),float(c[2]),1+float(bn[t[0]][0])),cv2.LINE_8)
        
    np.save('/tmp/uv_%s.npy'%k,P);print(k,(P[...,3]>0).mean())
v=np.load('/tmp/uv_Hero.npy');im=cv2.imread('/tmp/tex.png');im[v[...,3]==0]=(0,0,0);q=np.load('/tmp/uv_HeroPack.npy');im2=cv2.imread('/tmp/tex.png');im2[q[...,3]==0]=0
cv2.imwrite('/tmp/uv.png',np.hstack([im,im2]))
