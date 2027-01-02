import cv2,numpy as np,sys
def poly(sh,*ps,soft=1.2):
    m=np.zeros(sh[:2],np.uint8)
    for p in ps: cv2.fillPoly(m,[np.array(p,np.int32)],255,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),soft).astype(np.float32)/255
def tint(im,m,rgb,mean,gam=.95,mix=.94,hi=1.9):
    """옷 주름(밝기)은 두고 천 색만 바꿈"""
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32);r=np.clip((g/mean)**gam,0,hi)[...,None];c=np.array(rgb[::-1],np.float32)
    o=c*r;o=np.where(o>255,255-(255-np.minimum(o,400))*0,o);o=np.clip(o,0,255)*mix+im*(1-mix);m=m[...,None];return (im*(1-m)+o*m).astype(np.uint8)
def fixup(im,*ps):
    m=np.zeros(im.shape[:2],np.uint8)
    for p in ps: cv2.fillPoly(m,[np.array(p,np.int32)],255)
    return cv2.inpaint(im,m,4,cv2.INPAINT_TELEA)
def clone(im,box,src):
    """찢어진 곳을 가까운 천으로 덮음 (box: x,y,w,h → src: x,y)"""
    x,y,w,h=box;sx,sy=src;p=im[sy:sy+h,sx:sx+w].copy();m=np.zeros((h,w),np.uint8);cv2.ellipse(m,(w//2,h//2),(w//2-3,h//2-3),0,0,360,255,-1);return cv2.seamlessClone(p,im,m,(x+w//2,y+h//2),cv2.NORMAL_CLONE)
