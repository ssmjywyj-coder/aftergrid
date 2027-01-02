"""가로·세로 크기를 바탕 모형과 맞춤(사람이 지나갈 수 있는 길의 넓이를 그대로 두려고). world.js 로 world.bin 을 만든 뒤 한 번 실행.
쓰는 법: python3 tools/art/fit.py a/world.bin"""
import sys,struct,json,gzip
import numpy as np
# 이름: 가로, 세로(미터)
WH={'PRP_PublicBench_01':(1.70,.47),'PRP_TrashBags_01':(1.30,1.22),'PRP_TrashBags_02':(1.25,.86),'PRP_TrashBags_03':(1.34,1.15),'PRP_RubblePile_01':(1.97,2.14),'PRP_RubblePile_02':(2.39,2.34),'PRP_RubblePile_03':(2.62,2.52),'PRP_RubblePile_04':(2.65,2.83),'PRP_RubblePile_05':(2.68,2.75),'PRP_SandbagWall_01':(2.66,.48),'PRP_SandbagWall_02':(2.66,.48)}
f=sys.argv[1];b=open(f,'rb').read();n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);raw=bytearray(gzip.decompress(b[4+n:]));M=h.get('meta',h)
for k,(w,l) in WH.items():
    m=M[k];lo,hi=m['bb'];q=np.frombuffer(raw,'<i2',m['n']*3,m['p']).reshape(-1,3)*(m['s']/32767)
    e=[max(q[:,i].max()-q[:,i].min(),1e-6) for i in(0,2)];q=q*np.array([w/(hi[0]-lo[0]),1,l/(hi[2]-lo[2])]);s=float(abs(q).max());raw[m['p']:m['p']+m['n']*6]=np.round(q/s*32767).astype('<i2').tobytes()
    m['s']=s;m['bb']=[[round(float(v),3) for v in q.min(0)],[round(float(v),3) for v in q.max(0)]];print(k,m['bb'])
j=json.dumps(h,ensure_ascii=False,separators=(',',':')).encode();open(f,'wb').write(struct.pack('<I',len(j))+j+gzip.compress(bytes(raw),9,mtime=0))
