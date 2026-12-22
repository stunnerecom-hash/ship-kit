import sys, json
from PIL import Image
import numpy as np
from scipy import ndimage
K="/tmp/claude-0/s/884255064508/scratchpad/kit/"
BG=242.0
def load(f): return np.asarray(Image.open(K+f).convert("RGB")).astype(float)
def bgfield(a):
    d=np.abs(a-BG).max(axis=2)
    objm=ndimage.binary_dilation(d>4,iterations=30)
    w=(~objm).astype(float)
    num=np.stack([ndimage.gaussian_filter(a[...,i]*w,60) for i in range(3)],-1)
    den=ndimage.gaussian_filter(w,60)[...,None]+1e-6
    return num/den
SRC={}
for f in ["ref_snow_leaf.jpg","ref_y40p_snow_leaf.jpg","lmp_trim_official.jpg"]:
    a=load(f); SRC[f]=(a,bgfield(a))
OB={
 "core40":("ref_snow_leaf.jpg",(40,270,610,720),None),
 "snow":("ref_snow_leaf.jpg",(570,410,1010,1120),None),
 "leaf":("ref_snow_leaf.jpg",(200,740,540,1120),None),
 "core40p":("ref_y40p_snow_leaf.jpg",(90,250,600,705),("cut",565,600)),  # drop region x>=565 & y>=600 (snow handle)
 "trim":("lmp_trim_official.jpg",(505,335,875,595),None),
 "brace_s":("lmp_trim_official.jpg",(745,575,900,725),None),
 "brace_l":("lmp_trim_official.jpg",(850,650,1075,870),None),
}
def obj(name):
    f,(x0,y0,x1,y1),cut=OB[name]; a,b=SRC[f]
    c=a[y0:y1,x0:x1]; bb=b[y0:y1,x0:x1]
    delta=c-bb
    d=np.abs(delta).max(axis=2)
    m=ndimage.binary_dilation(d>4,iterations=3)
    if cut:
        _,cx,cy=cut; m[cy-y0:,cx-x0:]=False
    lab,n=ndimage.label(m)
    if n>1:
        sizes=ndimage.sum(m,lab,range(1,n+1)); m=(lab==np.argmax(sizes)+1)
    soft=ndimage.gaussian_filter(ndimage.binary_dilation(m,iterations=12).astype(float),6)
    h,w=d.shape; yy,xx=np.mgrid[0:h,0:w]
    edge=np.minimum.reduce([xx,yy,w-1-xx,h-1-yy]).astype(float)
    k=np.clip(soft,0,1)*np.clip(edge/20.0,0,1)
    return delta*k[...,None]
def compose(placements,out):
    can=np.full((1394,1120,3),BG)
    for name,(x,y) in placements:
        dl=obj(name); h,w,_=dl.shape
        can[y:y+h,x:x+w]+=dl[:1394-y,:1120-x]
    Image.fromarray(can.clip(0,255).astype("uint8")).save(K+out,quality=92)
if __name__=="__main__":
    spec=json.load(open(sys.argv[1]))
    for out,pl in spec.items(): compose([(n,tuple(p)) for n,p in pl],out)
