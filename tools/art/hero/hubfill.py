import cv2,numpy as np
im=cv2.cvtColor(cv2.imread('/tmp/hub.png'),cv2.COLOR_BGRA2BGR) if cv2.imread('/tmp/hub.png',-1).shape[2]==4 else cv2.imread('/tmp/hub.png')
H,W=im.shape[:2];k=1600/900;x0=987
P=lambda q:np.array([[int((x-x0)*k),int(y*k)] for x,y in q],np.int32)
body=P([(1160,180),(1200,160),(1245,170),(1262,200),(1262,245),(1300,265),(1335,345),(1300,398),(1290,440),(1305,560),(1318,640),(1335,712),(1115,712),(1135,620),(1140,540),(1160,440),(1150,400),(1122,350),(1150,290),(1180,265),(1160,230)])
m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[body],255);m=cv2.dilate(m,np.ones((9,9)))
r=im.copy();r0=im;X=np.array([[xs[0],xs[-1]] if len(xs:=np.where(m[y]>0)[0])>4 else [-1,-1] for y in range(H)])
a0=int((1122-x0)*k)-4;b0=int((1342-x0)*k)+4
for y in range(H):
    if X[y,0]<0: continue
    a,b=a0,b0;c=int(W*.52) if y<455*k else b+1
    if 455*k<=y<520*k: b=int((1322-x0)*k);c=b+1
    L=np.abs(2*a-np.arange(a,c));Rr=np.clip(2*b-np.arange(c,b+1),0,W-1)
    row=r0[y].copy();row[a:c]=r0[y,L%W];row[c:b+1]=r0[y,Rr];q=m[y]>0;r[y,q]=row[q]
a=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.;o=cv2.GaussianBlur(r,(0,0),1.1);r[m>0]=o[m>0];cv2.imwrite('/tmp/hubn.png',r)
