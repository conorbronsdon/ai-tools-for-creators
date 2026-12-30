"""Draws the cover and link preview: spells out "Creators" in colored pencils.

    pip install numpy pillow scipy
    python docs/cover/cover.py docs/social-preview.png

glyphs.txt holds letter shapes from Inter (https://github.com/rsms/inter), under the
SIL Open Font License in INTER-LICENSE.txt. GitHub doesn't read the preview from the
repository: after a change, upload it under Settings, Social preview.
"""
import os,sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
W,H,K=1280,640,1280/1920   # positions below are for a picture 1920 wide
rng=np.random.default_rng(11)
HERE=os.path.dirname(os.path.abspath(__file__))
GLYPHS='glyphs.txt'
GL={}
for line in open(os.path.join(HERE,GLYPHS)):
    v=list(map(int,line.split())); at=4; cs=[]
    for _ in range(v[3]):
        n=v[at]; cs.append(np.array(v[at+1:at+1+2*n],float).reshape(-1,2)/1e4); at+=1+2*n
    GL[v[0],v[1]]=(v[2]/1e4,cs)
def rgb(h): return (np.array([int(h[i:i+2],16) for i in (1,3,5)])/255)**2.2
def width(font,s,size,track=0): return sum((GL[font,ord(c)][0]+track)*size for c in s)
def text_mask(font,s,x,y,size,track,w=W,h=H,scale=K,ss=4):
    tot=np.zeros((h*ss,w*ss),np.int8)
    for ch in s:
        adv,cs=GL[font,ord(ch)]
        for c in cs:
            p=np.c_[x+c[:,0]*size,y-c[:,1]*size]*scale*ss
            area=np.sum(c[:,0]*np.roll(c[:,1],-1)-np.roll(c[:,0],-1)*c[:,1])
            im=Image.new('1',(w*ss,h*ss)); ImageDraw.Draw(im).polygon([tuple(q) for q in p],fill=1)
            tot+=np.array(im).astype(np.int8)*(1 if area>0 else -1)
        x+=(adv+track)*size
    return (tot!=0).reshape(h,ss,w,ss).mean((1,3))
def write(img,font,s,x,y,size,col,track=-.014):
    img+=(col-img)*text_mask(font,s,x,y,size,track)[...,None]
unit=lambda a:np.array(a,float)/np.linalg.norm(a)
def ramp(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
KEY,WIN,STR=unit([-.55,.75,.65]),unit([-.5,.72,.55]),unit([.75,-.35,.45])
def shade(N,base,gloss,metal=False):
    L=.20+.95*np.clip((N@KEY+.35)/1.35,0,1)+.22*(.5+.5*N[:,1])
    R=np.stack([2*N[:,2]*N[:,0],2*N[:,2]*N[:,1],2*N[:,2]**2-1],-1)
    win,strip=ramp(.80,.93,R@WIN),ramp(.93,.985,R@STR); rim=(1-np.clip(N[:,2],0,1))**4
    if metal:
        sky=.50+.62*ramp(-.7,.9,R[:,1]-.45*R[:,0])+.9*win+.35*strip
        return base*sky[:,None]*(.55+.55*L[:,None])+(win*.40+rim*.10)[:,None]*np.array([1,.93,.72])
    return base*L[:,None]+((win+.35*strip+.45*rim)*gloss)[:,None]*np.array([1,.97,.94])
def put(img,cx,cy,rx,ry,rot,fn,ss=3,shadow=.35,metal=False,drop=(5,8),soft=5):
    """Draws one object. fn takes points in the object's own space (y up) and gives mask, normal, colour, gloss."""
    c,s=np.cos(rot),np.sin(rot); ex=abs(rx*c)+abs(ry*s)+3; ey=abs(rx*s)+abs(ry*c)+3
    pad=soft*3+max(drop) if shadow else 0
    x0,x1=max(0,int((cx-ex-pad)*K)),min(W,int((cx+ex+pad)*K)+2); y0,y1=max(0,int((cy-ey-pad)*K)),min(H,int((cy+ey+pad)*K)+2)
    if x1<=x0 or y1<=y0: return
    X,Y=np.meshgrid((np.arange((x1-x0)*ss)+.5)/ss+x0,(np.arange((y1-y0)*ss)+.5)/ss+y0)
    dx,dy=X/K-cx,cy-Y/K; u,v=c*dx+s*dy,-s*dx+c*dy
    near=(abs(u)<=rx+2)&(abs(v)<=ry+2); m=np.zeros(u.shape,bool); col=np.zeros(u.shape+(3,))
    mm,N,alb,gl=fn(u[near],v[near]); m[near]=mm; N=N[mm]; N=N/(np.linalg.norm(N,axis=-1,keepdims=True)+1e-9)
    N=np.stack([c*N[:,0]-s*N[:,1],s*N[:,0]+c*N[:,1],N[:,2]],-1)
    col[m]=shade(N,alb[mm],gl[mm] if np.ndim(gl) else gl,metal)
    f=lambda a:a.reshape(y1-y0,ss,x1-x0,ss,-1).sum((1,3)); n=f(m.astype(float)); a=n/ss**2
    p=img[y0:y1,x0:x1]
    if shadow:
        sh=gaussian_filter(np.pad(a[...,0],20),soft*K); sh=np.roll(sh,(round(drop[1]*K),round(drop[0]*K)),(0,1))[20:-20,20:-20,None]
        p+=(p*.25-p)*sh*shadow
    p+=(f(col)/np.maximum(n,1)-p)*a
def backdrop(c,fx=.5,fy=.4,fall=.30):
    X,Y=np.meshgrid(np.arange(W)/W,np.arange(H)/H)
    return (1-fall*np.clip(((X-fx)*1.5)**2+((Y-fy)**2)*1.2,0,1))[...,None]*rgb(c)
def cast(img,m,amount=.4,dx=7,dy=11,soft=9):
    """A soft shadow behind a whole word; m is a full-size mask."""
    s=np.roll(gaussian_filter(m,soft*K),(round(dy*K),round(dx*K)),(0,1))[...,None]; img-=img*.8*s*amount
def save(img,path):
    o=np.clip(img,0,1)**.4545*255+rng.uniform(-.5,.5,(H,W,1)); Image.fromarray(o.clip(0,255).round().astype('uint8')).save(path,optimize=True)
# ---- Pencils
PAINT=[rgb(c) for c in ('#e4312b','#f26a1b','#f9a51a','#ffd02e','#8cc63f','#1fa866','#16a5a5','#2a86d8','#5a55d6','#a044c4','#e23c8e')]
WOOD,LEAD=rgb('#f0c890'),.9
def pencil(length,w,paint,eraser=True):
    """Lies along y, point up, centred on the middle."""
    r=w/2; tip=min(w*1.55,length*.8); top=length/2
    def fn(u,v):
        q=u/r; d=top-v; half=np.where(d<tip,np.clip(d/tip,0,1),1.); m=(abs(q)<=half)&(v>=-top)&(d>=w*.06)
        face=np.where(abs(q)<.40,0,np.sign(q)); e=ramp(.34,.46,abs(q))*np.sign(q)
        N=np.stack([e*.80+q*.10,np.zeros_like(q),np.sqrt(np.clip(1-(e*.80)**2,.05,1))],-1)
        cone=d<tip*(.80+.13*np.cos(q*np.pi*2.5)); qq=np.clip(q/np.maximum(half,.05),-1,1)
        N[cone]=np.stack([qq*.85,np.full_like(q,.28),np.sqrt(np.clip(1-(qq*.85)**2,.05,1))],-1)[cone]
        alb=np.repeat(paint[None],len(u),0); gl=np.full(len(u),.75)
        alb[cone]=WOOD*(1+.05*np.sin(u[cone]*2.1+v[cone]*.15))[:,None]; gl[cone]=.10
        lead=d<tip*.36; alb[lead]=paint*LEAD; gl[lead]=.35
        if eraser and length>w*5:
            b=v+top; er=b<w*.75; fe=(b>=w*.75)&(b<w*1.5); rd=np.stack([q*.9,np.zeros_like(q),np.sqrt(np.clip(1-(q*.9)**2,.05,1))],-1)
            N[er|fe]=rd[er|fe]; alb[er]=rgb('#f08c98'); gl[er]=.1; alb[fe]=(rgb('#c9ccd2')*(.75+.25*np.sign(np.sin(b*1.3)))[:,None])[fe]; gl[fe]=.9
        return m,N,alb,gl
    return fn
def card(ss=3):
    img=backdrop('#123c46',.55,.35,.45); cream=rgb('#fff3dc')
    write(img,0,'AI Tools for',88,262,218,cream,-.012)
    size=1744/width(0,'Creators',1,-.004); base=738; x0=84
    m=text_mask(0,'Creators',x0,base,size,-.004,1920,960,1,2); cast(img,text_mask(0,'Creators',x0,base,size,-.004),.75)
    w=21.6; n=int(1760/w)
    for i in range(n+1):
        a=x0+i*w; col=m[:,int(a):int(a+w)].mean(1)>.5
        e=np.flatnonzero(np.diff(np.r_[0,col.astype(int),0])); paint=PAINT[int(i/(n+1)*len(PAINT))]*rng.uniform(.86,1.08)
        for t,b in zip(e[::2],e[1::2]):
            if b-t<w*.8: continue
            t=t-rng.uniform(0,7); put(img,a+w/2,(t+b)/2,w/2,(b-t)/2,0,pencil(b-t,w*.97,paint,False),ss,0)
    # Loose pencils on their way in.
    for x,y,l,r,c in [(1400,140,240,-.50,0),(1500,275,190,.55,3),(1590,92,220,-1.10,7),(1712,215,260,.26,9),(1830,130,215,-.34,5),(1330,335,130,1.05,2),(1610,345,130,-.75,10)]:
        put(img,x,y,17,l/2,r,pencil(l,32,PAINT[c]),ss,.75,drop=(9,15),soft=8)
    s='Skills, MCP servers and apps. Anyone can add one.'; write(img,1,s,94,888,min(68,1735/width(1,s,1,-.014)),cream)
    return img
if __name__=='__main__': save(card(),sys.argv[1])
